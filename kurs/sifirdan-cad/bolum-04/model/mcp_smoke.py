#!/usr/bin/env python3
"""SolidCraft MCP smoke test (standard library only).

Starts `solidcraft-cli mcp --headless` over stdio, does the MCP handshake, lists the tools,
builds a 40 x 30 x 10 mm block with a D8 through hole in one `batch`, then checks the result
with `measure` and `body_topology` against numbers computed here.

Usage:
    python mcp_smoke.py                      # solidcraft-cli from PATH
    python mcp_smoke.py --cli "<full path to solidcraft-cli.exe>"

Exit code 0 = PASS, 1 = FAIL. Writes no files and changes no configuration.
Tried on SolidCraft 0.53.0, Windows 11, 2026-12-08.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys

CORE_TOOLS = {"find_commands", "call_command", "batch", "inspect_design", "measure",
              "body_topology", "pending", "skill_reference"}
L, W, T, D = 40.0, 30.0, 10.0, 8.0
EXPECTED_VOLUME = L * W * T - math.pi * (D / 2) ** 2 * T  # 11497.3 mm3
REL_TOL = 1e-4  # 0.01 %

COMMANDS = [
    {"command": "parameters.add", "params": {"name": "L", "expression": f"{L:g} mm"}},
    {"command": "parameters.add", "params": {"name": "W", "expression": f"{W:g} mm"}},
    {"command": "parameters.add", "params": {"name": "T", "expression": f"{T:g} mm"}},
    {"command": "parameters.add", "params": {"name": "D", "expression": f"{D:g} mm"}},
    {"command": "solid.box", "params": {"length": "L", "width": "W", "height": "T",
                                        "center": [0, 0, "T/2"], "operation": "new",
                                        "name": "Block", "body_name": "Block"}},
    {"command": "solid.hole", "params": {"position": [0, 0, "T"], "diameter": "D", "name": "Hole"}},
]


class Server:
    def __init__(self, cli: str):
        self.p = subprocess.Popen([cli, "mcp", "--headless"], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True, encoding="utf-8")
        self.n = 0

    def request(self, method: str, params: dict | None = None) -> dict:
        self.n += 1
        self._send({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params or {}})
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("server closed: " + self.p.stderr.read()[-500:])
            msg = json.loads(line)
            if msg.get("id") == self.n:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg["result"]

    def notify(self, method: str) -> None:
        self._send({"jsonrpc": "2.0", "method": method})

    def tool(self, name: str, args: dict) -> tuple[bool, str]:
        r = self.request("tools/call", {"name": name, "arguments": args})
        return bool(r.get("isError")), r["content"][0]["text"]

    def _send(self, msg: dict) -> None:
        self.p.stdin.write(json.dumps(msg) + "\n")
        self.p.stdin.flush()

    def close(self) -> None:
        try:
            self.p.stdin.close()
            self.p.wait(timeout=20)
        except Exception:
            self.p.kill()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cli", default="solidcraft-cli", help="solidcraft-cli command or full path")
    a = ap.parse_args()
    fails: list[str] = []
    try:
        s = Server(a.cli)
    except FileNotFoundError:
        print(f"FAIL: '{a.cli}' not found. Install SolidCraft or pass --cli with the full path.")
        return 1
    try:
        init = s.request("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                        "clientInfo": {"name": "turkisi-smoke", "version": "1"}})
        info = init.get("serverInfo", {})
        print(f"server: {info.get('name')} {info.get('version')}, protocol {init.get('protocolVersion')}")
        s.notify("notifications/initialized")
        names = {t["name"] for t in s.request("tools/list")["tools"]}
        print("tools:", ", ".join(sorted(names)))
        if not CORE_TOOLS <= names:
            fails.append(f"missing tools: {sorted(CORE_TOOLS - names)}")

        err, text = s.tool("batch", {"commands": COMMANDS, "verbose": False})
        if err:
            fails.append("batch failed: " + text[:300])
        else:
            err, text = s.tool("measure", {"summary": True})
            body = json.loads(text)["bodies"][0]
            vol = body["volume_mm3"]
            bb = body["bbox"]
            size = [round(bb["max"][i] - bb["min"][i], 4) for i in range(3)]
            dev = abs(vol - EXPECTED_VOLUME) / EXPECTED_VOLUME
            print(f"volume: measured {vol:.1f} mm3, expected {EXPECTED_VOLUME:.1f} mm3, diff {dev * 100:.4f} %")
            print(f"bbox size: {size} mm, faces: {body['faces']}")
            if dev > REL_TOL:
                fails.append("volume off")
            if size != [L, W, T]:
                fails.append("bbox off")
            err, text = s.tool("body_topology", {"body": "Block", "faces": "cylinders"})
            cyl = json.loads(text)["cylinders"]
            if len(cyl) != 1:
                fails.append(f"expected 1 cylinder, got {len(cyl)}")
            else:
                c = cyl[0]
                print(f"hole: radius {c['radius']:.3f} mm, axis {c['axis']}, at x={c['origin'][0]:.3f} y={c['origin'][1]:.3f}")
                if abs(c["radius"] - D / 2) > 1e-6 or abs(c["origin"][0]) > 1e-6 or abs(c["origin"][1]) > 1e-6:
                    fails.append("hole radius or position off")
    except Exception as e:  # noqa: BLE001
        fails.append(str(e))
    finally:
        s.close()
    if fails:
        print("FAIL:", "; ".join(fails))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
