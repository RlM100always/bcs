#!/usr/bin/env python3
"""Download licensed, credited teaching photographs for the General Science book."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from PIL import Image, ImageOps
import hashlib, json, time, io, sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "image_sources.json"
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

for item in manifest:
    target = ROOT / item["file"]
    target.parent.mkdir(parents=True, exist_ok=True)
    url = item["download_url"]
    last_error = None
    for attempt in range(4):
        try:
            request = Request(url, headers={
                "User-Agent": "BCS-General-Science-Book/1.0 (educational PDF; image attribution retained)",
                "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"
            })
            with urlopen(request, timeout=90) as response:
                raw = response.read()
                content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                raise ValueError(f"Expected image, received {content_type} for {url}")
            image = Image.open(io.BytesIO(raw))
            image.load()
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
            image.save(target, "JPEG", quality=84, optimize=True, progressive=True, subsampling=1)
            item["downloaded_bytes"] = target.stat().st_size
            item["sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
            item["dimensions"] = list(image.size)
            item["modified_for_book"] = "Resized and JPEG-compressed for page layout; original content retained."
            print(f"OK {item['file']} {image.width}x{image.height} {target.stat().st_size:,} bytes")
            break
        except (URLError, HTTPError, TimeoutError, OSError, ValueError) as exc:
            last_error = exc
            print(f"Attempt {attempt+1}/4 failed for {url}: {exc}", file=sys.stderr)
            time.sleep(2 ** attempt)
    else:
        raise RuntimeError(f"Could not download {item['file']}: {last_error}")

MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Downloaded and verified {len(manifest)} photographs.")
