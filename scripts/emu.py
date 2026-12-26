"""Headless mGBA driver for FireRed automation.

Rules enforced by design: only button inputs + memory READS.
No memory-write helper is exposed here.
"""
import os, sys, struct, time
BASE = os.environ.get('FIRERED_BASE', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_build = 'tools/mgba-build-noffmpeg' if os.path.exists(os.path.join(BASE,'tools/mgba-build-noffmpeg/python/lib.linux-x86_64-cpython-312/mgba/_pylib.abi3.so')) else 'tools/mgba-build'
sys.path.insert(0, os.path.join(BASE, _build, 'python/lib.linux-x86_64-cpython-312'))
import mgba.core, mgba.image, mgba.vfs, mgba.log
mgba.log.silence()
from mgba.gba import GBA

KEYS = {'A': GBA.KEY_A, 'B': GBA.KEY_B, 'SELECT': GBA.KEY_SELECT, 'START': GBA.KEY_START,
        'RIGHT': GBA.KEY_RIGHT, 'LEFT': GBA.KEY_LEFT, 'UP': GBA.KEY_UP, 'DOWN': GBA.KEY_DOWN,
        'R': GBA.KEY_R, 'L': GBA.KEY_L}
SB1_PTR = 0x03005008
SB2_PTR = 0x0300500C

class Emu:
    def __init__(self, rom=None, save=None):
        self.rom = rom or os.path.join(BASE, 'work/firered.gba')
        self.save = save or os.path.join(BASE, 'work/firered.sav')
        self.core = mgba.core.load_path(self.rom)
        if not self.core:
            raise RuntimeError('failed to load ROM')
        w, h = self.core.desired_video_dimensions()
        self.image = mgba.image.Image(w, h)
        self.core.set_video_buffer(self.image)
        vf = mgba.vfs.open_path(self.save, 'r+')
        if vf is None or not self.core.load_save(vf):
            raise RuntimeError('failed to load save')
        self.core.reset()
        self.frames = 0
    # --- inputs only ---
    def run(self, frames, keys=()):
        raw = 0
        for k in keys:
            raw |= 1 << KEYS[k]
        self.core.set_keys(raw=raw)
        for _ in range(frames):
            self.core.run_frame(); self.frames += 1
        self.core.set_keys(raw=0)
    def press(self, key, hold=4, after=8):
        self.run(hold, [key]); self.run(after)
    def hold(self, key, frames):
        self.run(frames, [key])
    # --- observation only ---
    def screenshot(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img = self.image.to_pil().convert('RGB').crop((0,0,240,160))
        img = img.resize((img.width*3, img.height*3), 0)  # nearest
        img.save(path)
        return path
    def read(self, addr, size):
        return bytes(self.core.memory.u8[addr:addr+size])
    def u8(self, a): return self.core.memory.u8[a]
    def u16(self, a): return self.core.memory.u16[a]
    def u32(self, a): return self.core.memory.u32[a]
    def s16(self, a):
        v = self.u16(a); return v-65536 if v >= 32768 else v
    def sb1(self): return self.u32(SB1_PTR)
    def sb2(self): return self.u32(SB2_PTR)
    def flag(self, fid):
        return bool(self.u8(self.sb1()+0x0EE0+fid//8) >> (fid & 7) & 1)
    def state(self):
        sb1, sb2 = self.sb1(), self.sb2()
        st = {'frame': self.frames, 'sb1': hex(sb1), 'sb2': hex(sb2)}
        if 0x02000000 <= sb1 < 0x02040000:
            st.update(x=self.s16(sb1), y=self.s16(sb1+2),
                      map_group=self.u8(sb1+4), map_num=self.u8(sb1+5),
                      party_count=self.u32(sb1+0x34),
                      badges=[self.flag(0x820+i) for i in range(8)],
                      pokedex_flag=self.flag(0x829), pokemon_flag=self.flag(0x828))
            st['party'] = [parse_mon(self.read(sb1+0x38+i*100, 100))
                           for i in range(min(st['party_count'], 6))]
        if 0x02000000 <= sb2 < 0x02040000:
            st['trainer'] = decode(self.read(sb2, 7))
            st['playtime'] = [self.u16(sb2+14), self.u8(sb2+16), self.u8(sb2+17)]
        return st

CHARSET = {}
for i in range(26):
    CHARSET[0xBB+i] = chr(65+i); CHARSET[0xD5+i] = chr(97+i)
for i in range(10): CHARSET[0xA1+i] = str(i)
CHARSET[0x00] = ' '
def decode(b):
    out = ''
    for c in b:
        if c == 0xFF: break
        out += CHARSET.get(c, '?')
    return out
ORDERS = ['GAEM','GAME','GEAM','GEMA','GMAE','GMEA','AGEM','AGME','AEGM','AEMG','AMGE','AMEG',
          'EGAM','EGMA','EAGM','EAMG','EMGA','EMAG','MGAE','MGEA','MAGE','MAEG','MEGA','MEAG']
def parse_mon(mon):
    pid, otid = struct.unpack('<II', mon[:8])
    enc, key = mon[32:80], pid ^ otid
    dec = b''.join(struct.pack('<I', struct.unpack('<I', enc[i:i+4])[0] ^ key) for i in range(0, 48, 4))
    subs = {ch: dec[j*12:(j+1)*12] for j, ch in enumerate(ORDERS[pid % 24])}
    species, held, exp = struct.unpack('<HHI', subs['G'][:8])
    ivw = struct.unpack('<I', subs['M'][4:8])[0]  # IVs after pokerus/met/origins
    return {'species': species, 'nickname': decode(mon[8:18]), 'level': mon[84],
            'hp': struct.unpack('<H', mon[86:88])[0], 'max_hp': struct.unpack('<H', mon[88:90])[0],
            'exp': exp, 'moves': list(struct.unpack('<HHHH', subs['A'][:8])), 'pp': list(subs['A'][8:12]),
            'ivs': [(ivw >> (5*i)) & 31 for i in range(6)],
            'shiny': ((pid >> 16) ^ (pid & 0xFFFF) ^ (otid >> 16) ^ (otid & 0xFFFF)) < 8,
            'nature': pid % 25, 'status': struct.unpack('<I', mon[80:84])[0]}

def boot_to_game(e):
    """Deterministic boot: intro -> title (A) -> CONTINUE (A) -> in game.
    Frame counts measured on mGBA 0.10.5 headless, no BIOS file."""
    e.run(1500)                      # title screen
    for _ in range(6):               # A: title -> CONTINUE -> quest-log pages -> in game
        e.press('A', hold=6, after=150)
    e.run(120)
    return e

def enemy_party(e):
    # gEnemyParty (FRLG US) observation only
    base = 0x0202402C
    out = []
    for i in range(6):
        mon = e.read(base + i*100, 100)
        if struct.unpack('<I', mon[:4])[0] == 0:
            continue
        try:
            out.append(parse_mon(mon))
        except Exception:
            pass
    return out

def move(e, direction, tiles=1):
    """Walk tile by tile (16 frames/tile on foot), return positions."""
    pos = []
    for _ in range(tiles):
        e.hold(direction, 16); e.run(2)
        st = e.state(); pos.append((st['x'], st['y'], st['map_group'], st['map_num']))
    return pos

def battle_party(e):
    base = 0x02024284  # gPlayerParty FRLG US, observation only
    out = []
    for i in range(6):
        mon = e.read(base + i*100, 100)
        if struct.unpack('<I', mon[:4])[0]:
            try: out.append(parse_mon(mon))
            except Exception: pass
    return out
