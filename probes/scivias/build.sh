#!/bin/zsh
# Binds images/ into scivias.pdf (originals, lossless) and scivias_small.pdf (reduced).
set -e
cd "${0:A:h}"

FONT=/System/Library/Fonts/Supplemental/Baskerville.ttc
PARCHMENT='#f2e9d3'
INK='#3a2a1a'
RUBRIC='#9b2d1f'
PAGE=1129x1600
SMALL_HEIGHT=900
SMALL_QUALITY=55

mkdir -p build build/small

magick images/fol001.JPG -crop 470x660+75+120 +repage -resize 560x build/cover_crop.jpg

magick -size $PAGE xc:"$PARCHMENT" \
  build/cover_crop.jpg -gravity north -geometry +0+330 -composite \
  -stroke "$RUBRIC" -strokewidth 3 -fill none -draw "rectangle 40,40 1089,1560" -stroke none \
  -font $FONT -fill "$RUBRIC" -gravity north -pointsize 120 -annotate +0+90 'Scivias' \
  -fill "$INK" -pointsize 38 -annotate +0+235 'Hildegard von Bingen — Codex digital' \
  -pointsize 26 -annotate +0+1170 'Eibingen, Klosterbibliothek Abtei St. Hildegard, Cod. 1,' \
  -annotate +0+1206 'Pergamentfaksimile von Wiesbaden, Hessische Landesbibliothek, Hs. 1' \
  -fill "$RUBRIC" -annotate +0+1260 'hildegard-akademie.de/projekte/scivias-codex-digital.html' \
  -fill "$INK" -pointsize 22 \
  -annotate +0+1350 'Free for non-commercial use with the above credit line.' \
  -annotate +0+1382 'Commercial use requires prior written consent: zentrum@hildegard-akademie.de' \
  -annotate +0+1450 'Downloaded 2026-10-31 — 479 images, 1129×1600 — blank flyleaves A–F at the end' \
  -quality 92 build/cover.jpg

# the server mixes .JPG and .jpg; zsh sorts glob results, flyleaves A–F go last
pages=(build/cover.jpg images/fol[0-9]*.(JPG|jpg) images/fol[A-Z]*.(JPG|jpg))
(( ${#pages} == $(ls images | wc -l) + 1 )) || { echo "page count mismatch: ${#pages}" >&2; exit 1 }

img2pdf --title 'Scivias – Codex digital' --pagesize A4 --fit into -o scivias.pdf $pages

for page in $pages; do
  small=build/small/${page:t}
  [ -s $small ] || magick $page -resize x$SMALL_HEIGHT -quality $SMALL_QUALITY $small
done
img2pdf --title 'Scivias – Codex digital (small)' --pagesize A4 --fit into -o scivias_small.pdf build/small/cover.jpg ${pages[2,-1]/images/build/small}

ls -lh scivias.pdf scivias_small.pdf
