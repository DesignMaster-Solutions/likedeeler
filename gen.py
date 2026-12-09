#!/usr/bin/env python3
"""Regenerate every Likedeeler frame with FLUX.2 [klein] 4B (Apache 2.0) on Apple Silicon via mflux.
Usage: python3 gen.py [name ...]   (no args = all). Writes frames/<name>.png and prompts.md."""
import json, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).parent
SPEC = json.loads((ROOT / "frames.json").read_text())
STYLE = SPEC["style"]
def run(f):
    out = ROOT / "frames" / f"{f['name']}.png"
    refs = [str(ROOT / "frames" / f"{r}.png") for r in f.get("refs", [])]
    cmd = ["mflux-generate-flux2-edit" if refs else "mflux-generate-flux2", "--model", "flux2-klein-4b",
           "--steps", "4", "--seed", str(f["seed"]), "--width", str(f.get("w", 1344)), "--height", str(f.get("h", 768)),
           "--prompt", f["prompt"] + ". " + STYLE, "--output", str(out)]
    if refs:
        cmd += ["--image-paths", *refs]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("ok", out.name)
names = sys.argv[1:]
for f in SPEC["frames"]:
    if not names or f["name"] in names:
        run(f)
lines = ["# Prompts and seeds", "", "Model: FLUX.2 [klein] 4B (black-forest-labs/FLUX.2-klein-4B, Apache 2.0), 4 steps, run locally with mflux "
         "0.24 on an Apple M5 Max (`python3 gen.py` regenerates everything). Style suffix on every prompt:", "", f"> {STYLE}", ""]
for f in SPEC["frames"]:
    lines += [f"## {f['name']}", "", f"- seed {f['seed']}, {f.get('w',1344)}x{f.get('h',768)}" +
              (f", references: {', '.join(f['refs'])}" if f.get("refs") else ""), f"- prompt: {f['prompt']}", ""]
(ROOT / "prompts.md").write_text("\n".join(lines))
