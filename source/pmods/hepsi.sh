# modulleri kurar, uygulamaya koyar, resimlerini ceker:  bash hepsi.sh [ad ...]
# (resimler icin uygulamanin gelistirme sunucusu acik olmali: DEV_URL=http://127.0.0.1:5173)
set -e; cd "$(dirname "$0")"; E=../../..
python3 moduller.py; node ren2.cjs "$@"; python3 yap_hepsi.py "$@" 2>&1 | grep -E "Error|line " && exit 1
python3 tablo.py $E/src/components/Board/pmodTable.ts
A=${@:-$(ls cikti/*.glb | xargs -n1 basename | sed 's/.glb//')}
for f in $A; do cp cikti/$f.glb $E/public/models/pmods/; done
cd $E; for f in $A; do node scripts/dev/compress-glb.mjs public/models/pmods/$f.glb; done
node scripts/dev/pmod-views/render.cjs "$@"
