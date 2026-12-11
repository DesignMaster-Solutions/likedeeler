#!/usr/bin/env python3
"""Animate every cold-open still with FLUX 3.1 Video (image to video, the still pinned as start_frame).
Usage: BFL_API_KEY=... python3 video.py [shot ...]   (no args = all) -> video/<shot>.mp4, video/log.json.
Shots already on disk are skipped; delete the file to re-roll."""
import base64, concurrent.futures as cf, json, os, pathlib, sys, time, urllib.request

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "video"
API = "https://api.bfl.ai/v1/flux-3.1-video"
KEY = os.environ["BFL_API_KEY"]
LOOK = ("Cinematic live-action period drama, 1401, natural film grain, the camera and the people move slowly and "
        "deliberately, faces and costumes stay exactly as in the opening frame. Ambient sound only, no music, no speech.")
# shot -> (seconds generated, motion prompt)
SHOTS = {
    "shot01-blade": (5, "Extreme close-up: a single drop of water slides down the steel sword blade and falls off the edge; breath vapour drifts past in cold blue dawn light. Very slow push-in."),
    "plate-grasbrook": (5, "High wide shot over the Grasbrook shore at dawn: the crowd shifts and murmurs around the wooden scaffold, mist drifts over the Elbe, the anchored cogs rock gently, pennants flutter. Slow aerial drift forward."),
    "shot03-kneel": (5, "The red-bearded captain kneels in chains on the scaffold, lifts his head and smiles up toward the balcony; his breath steams in the cold, the chains shift on his knees. Slow push-in on his face."),
    "shot04-simon": (5, "The councillor in the scarlet fur-trimmed robe stands still on the balcony, looks down and gives a thin, cold, satisfied smile; the gold chain catches the light. Static camera, tiny push-in."),
    "shot05-line": (5, "A long line of kneeling men in chains on the shore, heads bowed, the young woman with short black hair last in line stays kneeling the whole time and only raises her eyes; wind moves cloaks and hair. Slow lateral tracking shot along the line; nobody stands up."),
    "shot06-deal": (7, "Close-up of the red-bearded captain speaking calmly and confidently toward the balcony, a faint smile, eyes steady; breath vapour in the cold air. Very slow push-in."),
    "shot07-laugh": (5, "The councillor in scarlet throws his head back and laughs, then points down at the scaffold; behind him onlookers laugh too. Static camera."),
    "plate-northsea": (5, "A black-hulled ship with a patched sail bearing a painted silver cup tears out of thick fog on the North Sea, bow cutting through grey waves, spray flying. Low camera skimming the water toward it."),
    "shot09-boarding": (6, "Hand-held boarding action: the red-bearded captain swings across onto the merchant cog on a rope and lands on deck with drawn sword, his crew pouring over the rail behind him, smoke and spray. Fast hand-held camera following him."),
    "shot10-chest": (5, "Below deck in lantern light, the young woman with short black hair heaves open the lid of a chest; silver coins glint, the crew lean in and stare, the lantern sways. Slow push-in over her shoulder."),
    "shot11-shares": (6, "Close-up on a table below deck: the captain's hands slide silver coins into equal stacks of the same height, one stack after another, lantern light flickering. Slow overhead drift."),
    "shot12-sword": (5, "The hooded headsman slowly raises the two-handed sword high against the dawn sky; the crowd below freezes, faces tense. Low angle, locked-off camera; the foreground stays clear, nobody walks in front of the camera. Nothing is struck."),
    "shot13-shadow": (8, "Low angle on the wooden boards of the scaffold: a long shadow rises and stands up; boots take one slow step, then a second; in the background the kneeling men lift their heads. Slow dolly back."),
    "shot14-count": (7, "Close-up of the young woman with short black hair kneeling last in line, her lips moving as she counts under her breath, eyes wide and wet, breath steaming. Static camera, very slow push-in."),
    "shot15-simon-pale": (5, "The councillor in scarlet stares down, the colour draining from his face, his smile gone, his hand tightening on the balcony rail. Very slow push-in."),
}


def b64(p):
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()


def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"x-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def run(name):
    out = OUT / f"{name}.mp4"
    if out.exists():
        return name, "skip", None
    secs, motion = SHOTS[name]
    body = {"prompt": f"{motion} {LOOK}", "start_frame": b64(ROOT / "frames" / f"{name}.png"), "mode": "quality",
            "aspect_ratio": "16:9", "duration": secs, "resolution": "hd", "safety_tolerance": 4}
    task = call(API, body)
    t0 = time.time()
    while True:
        time.sleep(5)
        res = call(task["polling_url"])
        if res.get("status") not in ("Pending", "Generating", "Queued", "Processing"):
            break
        if time.time() - t0 > 1500:
            return name, "timeout", task
    if res.get("status") != "Ready":
        return name, res.get("status"), task
    urllib.request.urlretrieve(res["result"]["sample"], out)
    return name, "ok", {"id": task["id"], "cost": task.get("cost"), "seconds": secs, "prompt": body["prompt"]}


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    names = sys.argv[1:] or list(SHOTS)
    logf = OUT / "log.json"
    log = json.loads(logf.read_text()) if logf.exists() else {}
    with cf.ThreadPoolExecutor(6) as ex:
        for name, status, info in ex.map(run, names):
            print(name, status, info and info.get("cost"), flush=True)
            if status == "ok":
                log[name] = info
                logf.write_text(json.dumps(log, indent=1))
