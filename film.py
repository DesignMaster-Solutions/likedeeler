#!/usr/bin/env python3
"""v4 cut: the FLUX 3.1 Video clips from video.py on the animatic timeline, captions on top, the v3 sound mix under it.
Usage: python3 video.py && python3 film.py  -> video/likedeeler-v4.mp4 (1280x720, 24 fps, 92 s)."""
import pathlib, subprocess
from animatic import SHOTS, FONT  # same timeline and captions as v3

ROOT = pathlib.Path(__file__).parent
V = ROOT / "video"
W, H, FPS = 1280, 720, 24


def sh(*cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def caption(i, cap):
    png = V / f"cap{i:02d}.png"
    sh("magick", "-size", f"{W}x{H}", "xc:none", "(", "-size", f"{W}x110", "gradient:none-rgba(0,0,0,0.75)", ")",
       "-gravity", "south", "-composite", "-font", FONT, "-fill", "white", "-pointsize", "32", "-gravity", "south",
       "-annotate", "+0+34", cap, str(png))
    return png


def piece(i, still, secs, cap):
    out = V / f"p{i:02d}.mp4"
    if still is None:  # title cards from the animatic
        src = ROOT / "animatic" / f"c{i:02d}.mp4"
        sh("ffmpeg", "-y", "-i", str(src), "-vf", f"scale={W}:{H},fps={FPS},format=yuv420p", "-t", str(secs), "-an",
           "-c:v", "libx264", "-crf", "18", str(out))
        return out
    base = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},trim=duration={secs},setpts=PTS-STARTPTS"
    cmd = ["ffmpeg", "-y", "-i", str(V / f"{still}.mp4")]
    if cap:
        cmd += ["-i", str(caption(i, cap)), "-filter_complex", f"{base}[b];[b][1:v]overlay=0:0,format=yuv420p[v]"]
    else:
        cmd += ["-filter_complex", f"{base},format=yuv420p[v]"]
    sh(*cmd, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "18", str(out))
    return out


if __name__ == "__main__":
    parts = [piece(i, s, t, c) for i, (s, t, c) in enumerate(SHOTS, 1)]
    (V / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    final = V / "likedeeler-v4.mp4"
    sh("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(V / "list.txt"), "-i", str(ROOT / "sound" / "mix.wav"),
       "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "21", "-preset", "slow", "-c:a", "aac", "-b:a", "192k",
       "-shortest", "-movflags", "+faststart", str(final))
    print(final)
