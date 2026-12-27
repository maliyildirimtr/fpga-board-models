# pmodTable.json -> pmodTable.ts.  python3 tablo.py <cikti .ts>
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));a_=sys.argv;sys.argv=['x']
import moduller
sys.argv=a_
t=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cikti/pmodTable.json')))
r=lambda v:round(v,2) if isinstance(v,float) else [r(x) for x in v] if isinstance(v,(list,tuple)) else v
N={'leds':'leds','btn':'buttons','keys':'keys','keysize':'keySize','screen':'screen','touch':'touch','knob':'knob','lever':'lever','stick':'stick','switch':'toggle','card':'card','probes':'probes','probez':'probeZ','ledsw':'stateLed','ledpins':'pinLeds','servo':'servo','led1':'pressLed'}
o='''/** Written by design/boards/pmods/yap_hepsi.py + tablo.py; do not edit by hand. Units and axes: see pmodFlat.ts. */
type P = readonly [number, number];
export interface PmodGeometry {
  name: string;
  /** PCB size, header centre and rows, and how the module is turned so that its writing is upright (see pmodView) */
  l: number; w: number; hy: number; rows: number; rot: number;
  /** male headers J1, J2 when they are not a single 6-pin wide one: centre along y, rows, pins in a row (6) */
  hdrs?: ReadonlyArray<readonly [number, number, number?]>;
  /** x0, x1, y0, y1, z0, z1 of the whole model */
  box: readonly [number, number, number, number, number, number];
  /** eight LEDs, pin order; meshes LED_0 … */
  leds?: readonly P[];
  /** push buttons; meshes BTN_0 … */
  buttons?: readonly P[];
  /** keypad keys: x, y, value; meshes KEY_0 … KEY_F */
  keys?: ReadonlyArray<readonly [number, number, number]>;
  /** key width and the height of its face */
  keySize?: P;
  /** display glass: centre x, y, size along x and y, height */
  screen?: readonly [number, number, number, number, number];
  touch?: boolean;
  /** encoder knob (mesh KNOB): x, y, radius, top */
  knob?: readonly [number, number, number, number];
  /** slide switch (mesh LEVER): x, y, width, length, top, travel */
  lever?: readonly [number, number, number, number, number, number];
  /** joystick (mesh STICK): x, y, radius, top, pivot height */
  stick?: readonly [number, number, number, number, number];
  /** a part that flips the module's state when clicked: x, y, width, length, top */
  toggle?: readonly [number, number, number, number, number];
  /** memory card (mesh CARD): click to put in or take out */
  card?: readonly [number, number, number, number, number];
  /** test pins 1-4, 7-10 that can be driven by hand, and their top */
  probes?: readonly P[];
  probeZ?: number;
  /** LED showing the module's on/off state (mesh LED_0) */
  stateLed?: P;
  /** LEDs following a pin: x, y, index of the pin (0-7) */
  pinLeds?: ReadonlyArray<readonly [number, number, number]>;
  pressLed?: P;
  /** servo header on the CON3 */
  servo?: P;
}

export const PMOD_TABLE: Record<string, PmodGeometry> = {
'''
def H(f):
    m=moduller.MODS[f];h=m.hdr
    return 'hdrs: '+json.dumps([[r(a),b]+([4] if m.n==4 else []) for a,b in h])+', ' if len(h)>1 or m.n==4 else ''
for f,v in sorted(t.items()):
    c={N[a]:r(b) for a,b in v['ctl'].items() if a in N}
    o+=f"  {f}: {{ name: {json.dumps(v['name'])}, l: {r(v['l'])}, w: {r(v['w'])}, hy: {v['hy']}, rows: {v['rows']}, rot: {v['rot']}, {H(f)}box: {json.dumps([x+0 or 0 for x in v['box']])}"+''.join(f", {a}: {json.dumps(b)}" for a,b in c.items())+" },\n"
open(sys.argv[1],'w').write(o+'};\n')
