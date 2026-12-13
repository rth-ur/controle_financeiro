"""Render checked-in Mermaid sources using a locally installed Mermaid CLI."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(root / ".cache/browsers"))
with sync_playwright() as p:
    executable = p.chromium.executable_path
config = root / ".cache/mermaid-browser.json"
config.write_text(json.dumps({"executablePath": executable, "args": ["--no-sandbox"]}))
cli = root / ".cache/diagrams/node_modules/@mermaid-js/mermaid-cli/src/cli.js"
folder = root / "docs/projeto-final/diagramas"


def render(source):
    for suffix in ["svg", "png"]:
        command = [
            "node",
            str(cli),
            "-i",
            str(source),
            "-o",
            str(source.with_suffix("." + suffix)),
            "-p",
            str(config),
            "-t",
            "neutral",
            "-b",
            "white",
            "-w",
            "1800",
            "-s",
            "2",
        ]
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(source.name + ": " + result.stderr)
    return source.name


with ThreadPoolExecutor(max_workers=3) as pool:
    for name in pool.map(render, sorted(folder.glob("*.mmd"))):
        print(name, "SVG/PNG exported", flush=True)
