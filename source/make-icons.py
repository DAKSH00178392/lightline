"""Makes the app icons for the website from the logo (logo.jpg next to this script). Needs Pillow.

icon-192.png / icon-512.png                    the logo's rounded square with see-through corners
icon-maskable-192.png / icon-maskable-512.png  the logo shrunk onto a dark square, so phones that crop
                                               icons to a circle or squircle keep the whole logo
apple-touch-icon.png                           the iPhone / iPad home-screen icon (square; iOS rounds it)
favicon-32.png                                 the browser tab icon
"""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(here, '..')
BG = (5, 6, 12)

logo = Image.open(os.path.join(here, 'logo.jpg')).convert('RGB')

# crop to the glowing rounded square: the area that is clearly brighter than the black margin
gray = logo.convert('L').point(lambda v: 255 if v > 40 else 0)
box = gray.getbbox() or (0, 0, logo.width, logo.height)
l, t, r, b = box
side = max(r - l, b - t)
cx, cy = (l + r) // 2, (t + b) // 2
pad = int(side * .01)
half = side // 2 + pad
square = logo.crop((cx - half, cy - half, cx + half, cy + half))


def rounded(img, size):
    im = img.resize((size, size), Image.LANCZOS).convert('RGBA')
    mask = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius=int(size * 4 * .2), fill=255)
    im.putalpha(mask.resize((size, size), Image.LANCZOS))
    return im


def maskable(img, size):
    im = Image.new('RGB', (size, size), BG)
    inner = int(size * .8)                        # the centre 80% is the safe zone every crop keeps
    im.paste(img.resize((inner, inner), Image.LANCZOS), ((size - inner) // 2, (size - inner) // 2))
    return im


for s in (192, 512):
    rounded(square, s).save(os.path.join(OUT, f'icon-{s}.png'), optimize=True)
    maskable(square, s).save(os.path.join(OUT, f'icon-maskable-{s}.png'), optimize=True)
square.resize((180, 180), Image.LANCZOS).save(os.path.join(OUT, 'apple-touch-icon.png'), optimize=True)   # iPhones round it themselves
rounded(square, 32).save(os.path.join(OUT, 'favicon-32.png'), optimize=True)
print('icons written to', OUT, 'from crop', box)
