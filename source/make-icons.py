"""Draws the Lightline app icon (a glowing light wall turning a corner on a dark grid)
and writes site/icon-192.png and site/icon-512.png. Pure Python: no image library needed."""
import math, struct, zlib, os

BG = (5, 6, 12)
GRID = (22, 28, 62)
TRAIL = (255, 63, 164)

# the light wall's path, in 0..1 units; kept inside the middle 80% so a round/maskable crop never cuts it
pts = [(0.16, 0.74), (0.50, 0.74)]
cx, cy, rad = 0.50, 0.50, 0.24          # quarter-circle turn up and to the right
for i in range(1, 21):
    a = math.pi / 2 - (math.pi / 2) * i / 20
    pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
pts.append((0.74, 0.22))
HEAD = pts[-1]

def seg_dist(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)

def render(size):
    rows = []
    for y in range(size):
        row = bytearray([0])                     # PNG filter byte
        v = (y + .5) / size
        for x in range(size):
            u = (x + .5) / size
            r, g, b = BG
            # faint grid
            gx, gy = (u * 8) % 1, (v * 8) % 1
            if min(gx, 1 - gx) < .012 * 8 / 8 * (512 / size) ** 0 * .9 or min(gy, 1 - gy) < .011:
                r, g, b = GRID
            # vignette toward the edges
            vig = 1 - .35 * min(1, math.hypot(u - .5, v - .5) / .75)
            r, g, b = r * vig, g * vig, b * vig
            # glow + core of the light wall
            d = min(seg_dist(u, v, *pts[i], *pts[i + 1]) for i in range(len(pts) - 1))
            glow = math.exp(-(d / .06) ** 2) * .75
            core = 1.0 if d < .028 else max(0.0, 1 - (d - .028) / .01)
            hot = 1.0 if d < .011 else max(0.0, 1 - (d - .011) / .006)
            r = r + (TRAIL[0] - r) * glow; g = g + (TRAIL[1] - g) * glow; b = b + (TRAIL[2] - b) * glow
            r = r + (TRAIL[0] - r) * core; g = g + (TRAIL[1] - g) * core; b = b + (TRAIL[2] - b) * core
            r = r + (255 - r) * hot * .8; g = g + (255 - g) * hot * .8; b = b + (255 - b) * hot * .8
            # the bike: a bright head with a halo at the end of the wall
            hd = math.hypot(u - HEAD[0], v - HEAD[1])
            halo = math.exp(-(hd / .07) ** 2)
            r = r + (255 - r) * halo; g = g + (220 - g) * halo * .9; b = b + (240 - b) * halo
            row += bytes((min(255, int(r)), min(255, int(g)), min(255, int(b))))
        rows.append(bytes(row))
    raw = b''.join(rows)
    def chunk(t, data):
        c = struct.pack('>I', len(data)) + t + data
        return c + struct.pack('>I', zlib.crc32(t + data) & 0xffffffff)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))

here = os.path.dirname(os.path.abspath(__file__))
for size in (192, 512):
    path = os.path.join(here, '..', f'icon-{size}.png')
    with open(path, 'wb') as f:
        f.write(render(size))
    print('wrote', path, os.path.getsize(path), 'bytes')
