#!/usr/bin/env python3
"""Sound for the cold open: dialogue (ElevenLabs), free-licence SFX (sound/CREDITS.md) and a synthesised score/ambience,
laid on the animatic timeline and muxed into animatic/likedeeler-animatic.mp4. Usage: python3 animatic.py && python3 sound.py"""
import json, pathlib, subprocess
ROOT = pathlib.Path(__file__).parent
S = ROOT / "sound"
DUR = 92
# Synthesised layers (lavfi): (expr, start, dur, gain)
BELL = "aevalsrc='(sin(2*PI*196*t)+0.6*sin(2*PI*392*t)+0.5*sin(2*PI*466.2*t)+0.35*sin(2*PI*587.3*t)+0.25*sin(2*PI*789*t))*exp(-0.9*t)':s=48000:d=6"
SYN = [
    ("anoisesrc=color=brown:a=0.5:d=35:r=48000,lowpass=f=500", 0, 35, 0.10),            # wind on the Elbe shore
    ("anoisesrc=color=brown:a=0.5:d=25:r=48000,lowpass=f=500", 57, 25, 0.09),
    ("anoisesrc=color=pink:a=0.5:d=22:r=48000,lowpass=f=900,tremolo=f=0.18:d=0.8", 35, 22, 0.10),  # sea swell
    ("aevalsrc='0.5*sin(2*PI*55*t)+0.35*sin(2*PI*82.4*t)+0.2*sin(2*PI*110*t)':s=48000:d=35,afade=t=in:d=6,afade=t=out:st=31:d=4", 0, 35, 0.07),  # drone
    ("aevalsrc='(0.5*sin(2*PI*55*t)+0.35*sin(2*PI*77.8*t)+0.25*sin(2*PI*116.5*t))*(0.4+t/50)':s=48000:d=25,afade=t=in:d=3", 57, 25, 0.08),  # drone rising to the title
    (BELL, 4.3, 6, 0.30), (BELL, 57.2, 6, 0.40), (BELL, 82.0, 6, 0.30),
]
# Files: (path, start, gain, trim_start, trim_dur, extra filter)
VO = "highpass=f=80,aecho=0.8:0.5:60:0.12"
FILES = [
    ("src/crowd.wav", 4, 0.35, 0, 31, "afade=t=in:d=2,afade=t=out:st=29:d=2"),
    ("src/crowd.wav", 57, 0.30, 10, 25, "afade=t=in:d=1"),
    ("src/crowd2.flac", 40, 0.9, 0, 6, "afade=t=out:st=4:d=2"),                # boarding shouts
    ("src/crowd2.flac", 62, 0.60, 20, 8, "afade=t=in:d=0.5,afade=t=out:st=6:d=2"),  # crowd screams at the shadow
    ("src/whoosh-cinematic.mp3", 33.6, 0.7, 0, 0, ""),
    ("src/impact-bass-1.mp3", 35.0, 0.6, 0, 0, ""),
    ("src/cannon.ogg", 35.1, 0.6, 0.3, 2.5, ""),
    ("src/cannon.ogg", 37.4, 0.6, 0.3, 2.5, ""),
    ("src/strings.caf", 35.5, 0.8, 0, 0, "aloop=loop=1:size=460800,afade=t=out:st=17:d=4"),
    ("src/sword.mp3", 40.6, 0.8, 0, 0, ""), ("src/sword.mp3", 42.1, 0.7, 0, 0, ""), ("src/sword.mp3", 43.0, 0.6, 0, 0, ""),
    ("src/coins.ogg", 51.2, 0.8, 0, 0, ""),
    ("src/riser.mp3", 53.0, 0.5, 0, 4.2, "afade=t=out:st=3.8:d=0.4"),
    ("src/whoosh-cinematic.mp3", 60.4, 0.6, 0, 1.6, ""),                     # the sword falls; the frame cuts on the swish
    ("src/gasp.wav", 61.4, 0.7, 0, 0, ""),
    ("src/heart.wav", 69.5, 0.8, 0, 12.5, "afade=t=out:st=11:d=1.5"),
    ("src/impact-bass-2.mp3", 82.0, 0.35, 0, 0, ""),
    ("vo/l1.mp3", 9.6, 1.0, 0, 0, VO), ("vo/l2.mp3", 14.3, 1.0, 0, 0, VO),
    ("vo/l3.mp3", 23.4, 1.0, 0, 0, VO + ",atempo=1.06"), ("vo/l4.mp3", 30.3, 1.0, 0, 0, VO),
    ("vo/l5.mp3", 51.9, 1.0, 0, 0, "highpass=f=80,aecho=0.8:0.4:25:0.15"),
    ("vo/l6.mp3", 71.0, 1.1, 0, 0, "highpass=f=80"),
    ("vo/l7.mp3", 87.6, 1.0, 0, 0, "highpass=f=60"),
]

def main():
    args, chains = ["ffmpeg", "-y", "-v", "error"], []
    for i, (expr, start, dur, gain) in enumerate(SYN):
        args += ["-f", "lavfi", "-i", expr]
        chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{dur},volume={gain},adelay={int(start*1000)}:all=1[s{i}]")
    n = len(SYN)
    for j, (path, start, gain, ts, td, extra) in enumerate(FILES):
        args += ["-i", str(S / path)]
        trim = f"atrim={ts}:{ts+td},asetpts=PTS-STARTPTS," if td else ""
        chains.append(f"[{n+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,{trim}{extra + ',' if extra else ''}volume={gain},adelay={int(start*1000)}:all=1[f{j}]")
    labels = "".join(f"[s{i}]" for i in range(n)) + "".join(f"[f{j}]" for j in range(len(FILES)))
    chains.append(f"{labels}amix=inputs={n+len(FILES)}:normalize=0,apad,atrim=0:{DUR},afade=t=out:st={DUR-2}:d=2,"
                  "alimiter=limit=0.9[out]")
    raw, mix = S / "raw.wav", S / "mix.wav"
    subprocess.run(args + ["-filter_complex", ";".join(chains), "-map", "[out]", "-ar", "48000", str(raw)], check=True)
    # two-pass loudnorm: single-pass starts with a gain ramp that blows up the first seconds
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", ln, "-ar", "48000", str(mix)], check=True)
    raw.unlink()
    film = ROOT / "animatic" / "likedeeler-animatic.mp4"
    tmp = film.with_name("likedeeler-sound.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(film), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(tmp)], check=True)
    tmp.replace(film)
    print(film)

if __name__ == "__main__":
    main()
