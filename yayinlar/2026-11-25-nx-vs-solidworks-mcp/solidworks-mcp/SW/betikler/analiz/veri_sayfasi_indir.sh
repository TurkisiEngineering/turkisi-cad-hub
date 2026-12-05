#!/bin/sh
# Araştırmada kullanılan veri sayfalarını geçici klasöre indirir ve metne çevirir (pdftotext, Git ucrt64).
# Kullanım: sh veri_sayfasi_indir.sh <hedef_klasor>
D="${1:?hedef klasor ver}"; mkdir -p "$D"; cd "$D" || exit 1
curl -sL -m 60 -A "Mozilla/5.0" -o d2f.pdf "https://www.tti.com/content/dam/ttiinc/manufacturers/omron/doc/Omron-d2f-automotive-switches-datasheet-and-specifications.pdf"
curl -sL -m 60 -A "Mozilla/5.0" -o paw3395.pdf "https://atta.szlcsc.com/upload/public/pdf/source/20251201/5A54B75DA77586FABF8CEFBD8F21947D.pdf"
curl -sL -m 60 -A "Mozilla/5.0" -o pmw3330.pdf "https://www.epsglobal.com/Media-Library/EPSGlobal/Products/files/pixart/PMW3330DM-TZQU.pdf?ext=.pdf"
for f in d2f paw3395 pmw3330; do pdftotext -layout "$f.pdf" "$f.txt"; done
grep -n -i -E "Operating Position|Pretravel|Overtravel|Operating Force" d2f.txt
grep -n -E "Distance from Lens Reference" paw3395.txt pmw3330.txt
