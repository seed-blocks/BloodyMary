"""cut.py IN OUT [floor]: takes the flat magenta out of a painted set, its shine off the edges, and turns its reflection in a wet floor into warm light. Prints the opening."""
import sys, numpy as np
from PIL import Image, ImageFilter
im = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
pure = (r > 215) & (b > 215) & (g < 60)
# keep only the large areas: a row or column of magenta counts from 12 pixels on
mask = Image.fromarray((pure * 255).astype("uint8")).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(9))
hole = np.asarray(mask) > 0
ys, xs = np.where(hole)
print(sys.argv[1].split("/")[-1], im.shape[1], im.shape[0], "opening", xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
soft = np.asarray(Image.fromarray((hole * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.8))).astype(float) / 255
# what is left of magenta: more red and blue than green, both at once
spill = np.clip(np.minimum(r, b) - g, 0, None)
near = np.asarray(Image.fromarray((hole * 255).astype("uint8")).filter(ImageFilter.MaxFilter(15))) > 0
out = im.copy()
where = near.copy()
if "floor" in sys.argv:
    where[ys.max() - 4:, :] = True
    y0 = ys.max() - 4
    k = np.clip(spill[y0:] / 160, 0, 1)[..., None]
    light = np.stack([g[y0:] + spill[y0:] * .95, g[y0:] + spill[y0:] * .62, g[y0:] + spill[y0:] * .25], -1)
    out[y0:] = out[y0:] * (1 - k) + light * k
    where[y0:] = False
fix = where & (spill > 6)
out[..., 2] = np.where(fix, np.minimum(b, g + 10), out[..., 2])
out[..., 0] = np.where(fix, np.minimum(r, g + 90), out[..., 0])
a = np.clip(1 - soft, 0, 1) * 255
a[hole] = 0
Image.fromarray(np.dstack([np.clip(out, 0, 255), a]).astype("uint8"), "RGBA").save(sys.argv[2])
