"""Download pinned Chart.js and the fonts already used by the frontend; run explicitly."""

from pathlib import Path
import re
import urllib.request

root = Path(__file__).resolve().parents[1] / "src" / "vendor"
root.mkdir(exist_ok=True)


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


(root / "chart.umd.min.js").write_bytes(fetch("https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"))
(root / "Chart-LICENSE.md").write_bytes(fetch("https://cdn.jsdelivr.net/npm/chart.js@4.4.1/LICENSE.md"))
url = "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap"
css = fetch(url).decode()
for index, font_url in enumerate(dict.fromkeys(re.findall(r"url\((https://[^)]+)\)", css))):
    name = f"font-{index}" + Path(font_url).suffix
    (root / name).write_bytes(fetch(font_url))
    css = css.replace(font_url, name)
(root / "fonts.css").write_text(css, encoding="utf-8")
(root / "PlusJakartaSans-OFL.txt").write_bytes(
    fetch("https://raw.githubusercontent.com/google/fonts/main/ofl/plusjakartasans/OFL.txt")
)
(root / "JetBrainsMono-OFL.txt").write_bytes(
    fetch("https://raw.githubusercontent.com/google/fonts/main/ofl/jetbrainsmono/OFL.txt")
)
print("Pinned Chart.js and font assets downloaded with license notices.")

swagger = Path(__file__).resolve().parents[1] / "backend/app/static"
swagger.mkdir(exist_ok=True)
for name in ["swagger-ui-bundle.js", "swagger-ui.css", "favicon-32x32.png", "LICENSE"]:
    (swagger / name).write_bytes(fetch("https://cdn.jsdelivr.net/npm/swagger-ui-dist@5.17.14/" + name))
print("Pinned Swagger UI 5.17.14 downloaded with its license.")
