"""Compare the built NT GALKYR.DLL with the original, section by section.  Exit 0 only if byte-identical."""
import struct, sys
from hashlib import sha256
from config import HERE

a, b = (HERE / 'ref/GALKYR.DLL').read_bytes(), (HERE / 'GALKYR.DLL').read_bytes()


def sections(x):
    pe = struct.unpack_from('<I', x, 60)[0]
    count, opt = struct.unpack_from('<H', x, pe + 6)[0], struct.unpack_from('<H', x, pe + 20)[0]
    out = {}
    for i in range(count):
        name, vsize, rva, size, off = struct.unpack_from('<8s4I', x, pe + 24 + opt + 40 * i)
        out[name.rstrip(b'\0').decode()] = (rva, vsize, x[off:off + size], off)
    return out


A, B = sections(a), sections(b)
for name, x in (('target', a), ('candidate', b)): print(f'{name:9} {len(x):7} bytes  sha256 {sha256(x).hexdigest()}')
head = min(v[3] for v in A.values())
print(f'header: {sum(x != y for x, y in zip(a[:head], b[:head]))} of {head} bytes differ')
for n in A:
    if n not in B: print(n, 'missing'); continue
    (ra, va, da, _), (rb, vb, db, _) = A[n], B[n]
    diff = [i for i in range(max(len(da), len(db))) if da[i:i + 1] != db[i:i + 1]]
    first = f'  first at RVA {ra + diff[0]:#x}' if diff else ''
    print(f'{n:7} rva {ra:#x}/{rb:#x}  size {len(da)}/{len(db)}  differing {len(diff)}{first}')
print('identical:', a == b)
sys.exit(a != b)
