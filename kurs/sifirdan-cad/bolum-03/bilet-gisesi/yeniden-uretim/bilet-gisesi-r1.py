"""Bilet gişesi r1 • Tek gişeyi SolidCraft CLI ile bağımsız bir klasörde yeniden kur.

Python 3.11+ ve solidcraft-cli 0.59.0 kullanıldı. nominals.json bu dosyayla aynı
klasörde olmalıdır. Kaynak modeli düzenlemek için .sc içindeki kullanıcı
parametrelerini değiştirin. Betik, R1 nominalini her seferinde ayrı üretir.

    python bilet-gisesi-r1.py
    python bilet-gisesi-r1.py --snapshots
"""

import argparse
from datetime import datetime
from itertools import combinations
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
STEM = "bilet-gisesi-r1"
NOMINALS = ROOT / "nominals.json"
# Her bölüm, numarası verilen son parça dahil o ana kadarki modeli kapsar.
STAGES = {
    2: "Taban",
    6: "Ön bitişler ve yanlar",
    10: "Ön ve arka kaplamalar",
    16: "Raf ve banko",
    20: "Servis penceresi",
    25: "Arka dikmeler",
    29: "Arka alt kayıtlar",
    33: "Arka orta kayıtlar",
    37: "Arka üst kayıtlar",
    43: "Tavan ve alınlık",
    47: "Alt çevre kuşağı",
    51: "Üst çevre kuşağı",
    53: "Enine kayıtlar",
}
NOTES = {
    "width": "Ön genişlik",
    "depth": "Gövde derinliği, arka panel iç yüzüne kadar",
    "height": "Toplam yükseklik",
    "crown_depth": "Alınlık dış derinliği",
    "desk_top": "Banko üst yüzü",
    "window_h": "Servis penceresi net yüksekliği",
    "window_w": "Servis penceresi net genişliği",
    "post_w": "Ön dikme genişliği",
    "wing": "Giriş tarafı dolu bölüm, önden ölçülür",
    "projection": "Banko ön çıkması",
    "rear_depth": "Arka panel ve takviyelerin toplam derinliği",
    "panel": "Düz panel nominal kalınlığı",
    "entry_right": "Giriş yönü, önden bakışta 0 sol veya 1 sağ",
    "shelf_recess": "Alt rafın banko arka kenarından geri çekilmesi",
    "shelf_gap": "Rafın üzerinde kalan net yükseklik",
    "return_depth": "Dikme arkasında kalan dönüşün derinliği",
    "lip_h": "Banko ön kaydı yüksekliği",
    "rear_stud": "Arka dikme genişliği",
    "rail_h": "Arka yatay kayıt yüksekliği",
    "rail_step": "Arka ara kayıtlar için düşey eksen aralığı",
    "trim_h": "Alınlık çevre kuşaklarının yüksekliği",
    "cross_h": "Üst enine kayıt yüksekliği",
    "finish": "Kalan ön genişliğin her iki bitişe eşit payı",
    "head": "Alınlık alt kotu",
    "overhang": "Alınlıkta ön ve arka taşma",
    "rear_end": "Taban arka ucu",
    "half_w": "Orta birleşim ekseni",
    "shelf_end": "Alt raf arka ucu",
    "shelf_top": "Alt raf üst yüzü",
    "rear_pitch": "Arka dikme eksen aralığı, dört göz",
    "entry_x": "Giriş tarafındaki panelin en küçük X değeri",
    "closed_x": "Kapalı yan panelin en küçük X değeri",
}

# Yalnız görünüm. Yoğunluk veya fiziksel malzeme ataması yapılmaz.
PALETTE = {
    "Petrol yeşili": ("#176562", {7, 8, 40, 41, 42, 43}),
    "Kırık beyaz": ("#F3EAD6", set(range(44, 52))),
    "Koyu ceviz": ("#92603F", {1, 2, 14, 15, 16}),
    "Bal meşe": ("#CB9059", {3, 4, 17, 18, 19, 20, *range(21, 38), 52, 53}),
    "Açık huş": ("#E1BC89", {5, 6, 9, 10, 11, 12, 13, 38, 39}),
}


def command(action, **params):
    return {"command": action, "params": params}


def parameters(data):
    for name, value in (data["params"] | data["formulas"]).items():
        unit = "" if name == "entry_right" else "mm"
        expression = value if isinstance(value, str) else f"{value} {unit}".strip()
        yield command("parameters.add", name=name, expression=expression, unit=unit,
                      favorite=name in {"entry_right", "width", "depth", "height"},
                      comment=NOTES[name])


def box(part):
    # X, Y, Z yönlerinde başlangıç ve boylar daima kullanıcı ifadelerini izler.
    limits = [part["expr"][axis] for axis in "xyz"]
    sizes = [f"({hi})-({lo})" if lo != "0" else hi for lo, hi in limits]
    return command("solid.box", operation="new", name=part["name"],
                   body_name=part["name"], corner=[lo for lo, _ in limits],
                   length=sizes[0], width=sizes[1], height=sizes[2])


def make_group(data, start, end):
    parts = data["parts"][start:end]
    if start == 0:
        yield from parameters(data)
    for part in parts:
        yield box(part)
    title = f"P{start+1:02d}–P{end:02d} · {STAGES[end]}"
    yield command("timeline.group", name=title, features=[p["name"] for p in parts])
    for label, (color, codes) in PALETTE.items():
        bodies = [p["name"] for p in parts if int(p["id"][1:]) in codes]
        if bodies:
            yield command("appearance.assign", name=label, color=color, bodies=bodies)


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def cli(*args):
    proc = subprocess.run(["solidcraft-cli", *args], capture_output=True,
                          text=True, encoding="utf-8", cwd=ROOT)
    if proc.returncode:
        raise RuntimeError(proc.stderr or proc.stdout)
    if proc.stderr.strip():
        print(proc.stderr)
    return proc.stdout


def check(value, message):
    if not value:
        raise ValueError(message)


def measure(path, data, count, *, right=False):
    """Kayıtlı SC dosyasını yeniden aç, her gövdeyi nominal aralığıyla karşılaştır."""
    report = json.loads(cli("eval", path, "--validation", "each_feature"))
    parts = data["parts"][:count]
    bodies = {b["name"]: b for b in report["bodies"]}
    check(set(bodies) == {p["name"] for p in parts} and
          len(bodies) == report["body_count"] == count, "Ad veya gövde sayısı")
    total = report["total"]
    check(not total["open_bodies_skipped"] and total["faces"] == 6 * count, "Yüz sayısı")
    boxes = {}
    for p in parts:
        b = bodies[p["name"]]
        check(b["measured_by"] == "smlib" and b["closed"] and b["kernel"]["shells"] == 1
              and b["face_types"] == {"plane": 6} and b["faces"] == 6
              and b["vertices"] == 8 and b["edges"] == 12, p["name"] + " topoloji")
        check(abs(b["volume_mm3"] - p["volume"]) <= p["volume"] * 1e-8, p["name"] + " hacim")
        bounds = list(zip(b["bbox"]["min"], b["bbox"]["max"]))
        for i, axis in enumerate("xyz"):
            lo, hi = p[axis]
            if right and axis == "x" and p["id"] in {"P05", "P06"}:
                w = data["params"]["width"]
                lo, hi = w - hi, w - lo
            a, z = bounds[i]
            check(max(abs(a - lo), abs(z - hi), abs(z - a - (hi - lo))) <= 1e-6,
                  f'{p["name"]} {axis} [{a}, {z}]')
        boxes[p["id"]] = bounds
    limits = [[min(b[i][0] for b in boxes.values()), max(b[i][1] for b in boxes.values())]
              for i in range(3)]
    expected = math.fsum(p["volume"] for p in parts)
    measured = math.fsum(b["volume_mm3"] for b in bodies.values())
    check(max(abs(measured - expected), abs(measured - total["volume_mm3"])) <= expected * 1e-8,
          "Toplam hacim")
    check(all(abs(lo - min(p[axis][0] for p in parts)) <= 1e-6 and
              abs(hi - max(p[axis][1] for p in parts)) <= 1e-6
              for axis, (lo, hi) in zip("xyz", limits)), "Sınır kutusu")
    summary = dict(count=count, faces=total["faces"], volume_mm3=measured,
                   expected_mm3=expected, limits=limits, boxes=boxes)
    if count == len(data["parts"]):
        summary.update(check_clearance(boxes, data, right))
    write_json(path.with_suffix(".measure.json"), summary)
    print(f"{path.name} | {count} | {total['faces']} | {measured:.2f} mm³", flush=True)
    return summary


def check_clearance(boxes, data, right):
    """Sadece bu tasarımdaki eksenel kutular için pozitif örtüşme ve temas."""
    # CAD hesap artığına uygulanan eşik, ders toleransından çok küçüktür.
    def overlap(a, b):
        return [min(h, H) - max(l, L) for (l, h), (L, H) in zip(a, b)]

    contacts = []
    for a, b in combinations(boxes, 2):
        size = overlap(boxes[a], boxes[b])
        check(min(size) <= 1e-7, f"{a} ve {b} çakıştı")
        if min(size) >= -1e-7 and sum(v > 1e-7 for v in size) == 2:
            contacts.append((a, b))
    reached = {"P01"}
    while True:
        new = {c for pair in contacts if reached.intersection(pair) for c in pair}
        if new <= reached:
            break
        reached.update(new)
    check(len(reached) == len(boxes), "Kopuk parça grubu")
    for key, original in data["voids"].items():
        void = list(original)
        if right and key == "entry":
            w = data["params"]["width"]
            void[0] = (w - void[0][1], w - void[0][0])
        for part, box in boxes.items():
            check(min(overlap(void, box)) <= 1e-7, f"{part} / {key}")
    return dict(contacts=len(contacts), connected=len(reached))


def build(folder, data):
    previous, start = None, 0
    for end, title in STAGES.items():
        recipe = folder / f"p{end:02d}.json"
        write_json(recipe, {"commands": list(make_group(data, start, end))})
        model = folder / (f"{STEM}.sc" if end == 53 else f"p{end:02d}.sc")
        base = ["--in", previous] if previous else []
        cli("run", recipe, *base, "--validation", "each_feature", "--param-check",
            "strict", "--save", model, "--quiet")
        print(title, end=" • ")
        measure(model, data, end)
        previous, start = model, end
    return previous


def inspect_model(model, data):
    # Yeniden hesapla. Kayıtlı parametre, zaman çizelgesi ve görünümü de oku.
    recipe = model.with_suffix(".inspect.json")
    write_json(recipe, {"commands": [
        command("timeline.compute_all"),
        command("parameters.list", filter="user"),
        command("diagnostics.validation"),
    ]})
    output = json.loads(cli("run", recipe, "--in", model, "--results",
                            "--validation", "each_feature", "--param-check", "strict"))
    timeline, parameters_read, validation = output
    write_json(model.with_suffix(".parameters.json"), output)
    check(timeline["errors"] == 0 and timeline["features"] == len(data["parts"])
          and validation["mode"] == "each_feature", "Zaman çizelgesi")
    params = {p["name"]: p for p in parameters_read["parameters"]}
    check(not parameters_read["cycles"] and params.keys() == NOTES.keys() and
          all(not p["error"] for p in params.values()), "Kullanıcı parametreleri")
    for name, value in data["params"].items():
        check(params[name]["unit"] == ("" if name == "entry_right" else "mm")
              and params[name]["value"] == value, name)
    for name, formula in data["formulas"].items():
        check(params[name]["expression"] == formula, name)
    txt = cli("textconv", model)
    doc, _ = json.JSONDecoder().raw_decode(txt.split("# document.json", 1)[1].lstrip())
    check(doc["units"] == "mm" and len(doc["timeline_groups"]) == len(STAGES),
          "Birim veya özellik klasörleri")
    for i, (feature, part) in enumerate(zip(doc["features"], data["parts"], strict=True), 1):
        name = part["name"]
        check(feature["name"] == name and feature["body_names"] == [name] and
              feature["operation"] == "new_body" and feature["type"] == "box"
              and not feature["suppressed"], name)
        appearance = doc["appearances"]["bodies"][name]
        color, numbers = PALETTE[appearance["name"]]
        check(i in numbers and appearance["color"] == list(bytes.fromhex(color[1:])), name)


def test_direction(model, data):
    # İkinci değişiklik birinci deneme kopyasından başlar. Asıl model sabit kalır.
    initial = measure(model, data, 53)
    previous = model
    for value, tag in ((1, "sag"), (0, "sol")):
        trial = model.with_name(f"giris-{tag}.sc")
        cli("run", "--in", previous, "--param", f"entry_right={value}",
            "--validation", "each_feature", "--save", trial, "--quiet")
        result = measure(trial, data, 53, right=bool(value))
        if value == 0:
            check(result == initial, "Geri dönüşte ölçü farkı")
        previous = trial


def snapshots(model):
    for source, name, view in ((model.with_name("p20.sc"), "p20-izo", "iso"),
                               (model, "p53-izo", "iso"), (model, "p53-ust", "top")):
        cli("snapshot", source, "--view", view, "--no-grid", "--no-axes",
            "--out", model.with_name(name + ".png"), "--width", "1080", "--height", "900")


def main():
    # Windows'ta dosyaya yönlendirilen konsol çıktısında da Türkçe korunur.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshots", action="store_true", help="İzometrik ve üst önizleme ekle.")
    parser.add_argument("--source", action="store_true",
                        help="İlk kurulumda .sc dosyasını betiğin yanına da koy. Mevcut dosya korunur.")
    options = parser.parse_args()
    target = ROOT / (STEM + ".sc")
    if options.source and target.exists():
        parser.error("Kaynak zaten var. Ayrı kopya için --source kullanmadan çalıştırın.")
    print(cli("--version").strip())
    data = json.loads(NOMINALS.read_text(encoding="utf-8"))
    check(data["unit"] == "mm" and len(data["parts"]) == 53 and
          data["params"]["entry_right"] == 0, "R1 başlangıç koşulları")
    folder = ROOT / "tmp" / "model" / datetime.now().strftime("r1-%Y%m%d-%H%M%S-%f")
    folder.mkdir(parents=True, exist_ok=False)
    model = build(folder, data)
    inspect_model(model, data)
    test_direction(model, data)
    if options.snapshots:
        snapshots(model)
    print(model.relative_to(ROOT))
    if options.source:
        with model.open("rb") as src, target.open("xb") as dst:
            shutil.copyfileobj(src, dst)
        print(target.name)


if __name__ == "__main__":
    main()
