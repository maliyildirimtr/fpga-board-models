set -e; cd "$(dirname "$0")"; [ -n "$2" ] || { python3 $1/kart.py; node ren.cjs $1; python3 -c "
from PIL import Image
for f,q in (('top',89),('bot',84),('atlas',92)): Image.open('$1/'+f+'.png').convert('RGB').save('$1/'+f+'.jpg',quality=q)"; }
python3 yap.py $1 2>&1 | grep -E "^KART|Error|error|line " ; ls -la $1/raw.glb $1/*.jpg | awk '{print $5,$9}'
