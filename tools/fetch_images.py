import io, sys, urllib.request
from PIL import Image
try:
    import pillow_avif  # noqa: F401
except ImportError:
    pass
saved, failed = 0, []
for line in open("tools/image-sources.txt"):
    line = line.strip()
    if not line:
        continue
    code, url = line.split(" ", 1)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read()))
        im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
        if im.width > 800:
            im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
        im.save(f"images/{code}.webp", "WEBP", quality=82)
        saved += 1
    except Exception as e:
        failed.append(code)
        print("FAILED", code, e, file=sys.stderr)
print("saved", saved, "failed", failed)
