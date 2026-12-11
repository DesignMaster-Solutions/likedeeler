#!/usr/bin/env python3
"""Silent animatic of the cold open: slow push-in over each FLUX still, dialogue as burned-in captions.
Usage: python3 animatic.py  -> animatic/likedeeler-animatic.mp4 (1344x768, 24 fps)."""
import pathlib, subprocess
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "animatic"
FONT = "/System/Library/Fonts/Supplemental/Georgia.ttf"
W, H, FPS = 1344, 768, 24
# (still or None for black title, seconds, caption)
SHOTS = [
    ("shot01-blade", 4, "Hamburg, 1401"),
    ("plate-grasbrook", 5, ""),
    ("shot03-kneel", 5, "“You came early, Councillor.”"),
    ("shot04-simon", 4, "“I came for the end of you.”"),
    ("shot05-line", 5, ""),
    ("shot06-deal", 7, "“A deal. When it's done, every man I walk past lives.”"),
    ("shot07-laugh", 5, "“Walk past them? Without a head?”"),
    ("plate-northsea", 5, "One year earlier"),
    ("shot09-boarding", 6, ""),
    ("shot10-chest", 5, ""),
    ("shot11-shares", 6, "“Equal shares. Always.”"),
    ("shot12-sword", 5, ""),
    ("shot13-shadow", 8, ""),
    ("shot14-count", 7, "“Four. Five. Six…”"),
    ("shot15-simon-pale", 5, ""),
    (None, 5, "LIKEDEELER"),
    (None, 5, "Everything shared. Nothing forgiven."),
]

def sh(*cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def card(i, still, cap):
    png = OUT / f"c{i:02d}.png"
    if still is None:
        size = 96 if cap.isupper() else 44
        sh("magick", "-size", f"{W}x{H}", "xc:black", "-font", FONT, "-fill", "#e8e2d4", "-pointsize", str(size),
           "-gravity", "center", "-annotate", "+0+0", cap, str(png))
    else:
        cmd = ["magick", str(ROOT / "frames" / f"{still}.png"), "-resize", f"{W}x{H}^", "-gravity", "center", "-extent", f"{W}x{H}"]
        if cap:
            cmd += ["(", "-size", f"{W}x110", "gradient:none-rgba(0,0,0,0.75)", ")", "-gravity", "south", "-composite",
                    "-font", FONT, "-fill", "white", "-pointsize", "34", "-gravity", "south", "-annotate", "+0+36", cap]
        sh(*cmd, str(png))
    return png

def clip(i, png, secs, still):
    mp4 = OUT / f"c{i:02d}.mp4"
    n = secs * FPS
    zoom = f"zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}" if still else f"fps={FPS}"
    sh("ffmpeg", "-y", "-loop", "1", "-t", str(secs), "-i", str(png), "-vf", f"scale={W*2}:{H*2},{zoom},format=yuv420p" if still
       else f"{zoom},format=yuv420p", "-t", str(secs), "-c:v", "libx264", "-crf", "18", str(mp4))
    return mp4

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    clips = [clip(i, card(i, s, c), t, s) for i, (s, t, c) in enumerate(SHOTS, 1)]
    (OUT / "list.txt").write_text("".join(f"file '{c.name}'\n" for c in clips))
    final = OUT / "likedeeler-animatic.mp4"
    sh("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(OUT / "list.txt"), "-c", "copy", str(final))
    print(final, sum(t for _, t, _ in SHOTS), "s")
