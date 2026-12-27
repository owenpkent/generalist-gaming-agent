"""How long does a local vision model take to answer one game screenshot? Local use only, never part of a submission.

    python scripts/time_model.py MODEL FRAMES_DIR "CONTROLS TEXT" [--side 640] [--n 20] [--words 16]

Asks an Ollama server for one decision per saved frame (FRAMES=1 in run_local.sh saves them) and prints the time each
took. The first answer loads the model and is left out. It measures speed only: nothing here says the answers are good.
"""
import argparse
import base64
import io
import json
import statistics
import time
import urllib.request
from pathlib import Path

from PIL import Image

RULES = ("You are playing a browser game from screenshots. Answer with one line and nothing else: the keys to hold "
         "for the next 200 ms, for example 'ArrowLeft Space', or 'CLICK x y', or 'NONE'.")


def ask(host, body):
    req = urllib.request.Request(host + "/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    began = time.perf_counter()
    with urllib.request.urlopen(req, timeout=300) as r:
        reply = json.load(r)
    return time.perf_counter() - began, reply


def main():
    p = argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("frames")
    p.add_argument("controls")
    p.add_argument("--side", type=int, default=0, help="shrink the longer side to this many pixels (0: as saved)")
    p.add_argument("--n", type=int, default=20, help="timed decisions, after one that loads the model")
    p.add_argument("--words", type=int, default=16, help="most tokens in an answer")
    p.add_argument("--host", default="http://127.0.0.1:11434")
    a = p.parse_args()

    files = sorted(f for f in Path(a.frames).glob("*.jpg") if "strip" not in f.name)
    files = [files[len(files) * i // (a.n + 1)] for i in range(a.n + 1)]
    walls, inside, looks, writes, seen, said, size = [], [], [], [], [], [], (0, 0)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB")
        if a.side:
            im.thumbnail((a.side, a.side))
        size, buf = im.size, io.BytesIO()
        im.save(buf, "JPEG", quality=85)
        body = {"model": a.model, "stream": False, "think": False,
                "options": {"temperature": 0, "num_predict": a.words},
                "messages": [{"role": "system", "content": RULES},
                             {"role": "user", "content": "Controls: " + a.controls,
                              "images": [base64.b64encode(buf.getvalue()).decode()]}]}
        wall, r = ask(a.host, body)
        if i:                                                   # the first one loaded the model
            walls.append(wall)
            inside.append(r.get("total_duration", 0) / 1e9)
            looks.append(r.get("prompt_eval_duration", 0) / 1e9)
            writes.append(r.get("eval_duration", 0) / 1e9)
            seen.append(r.get("prompt_eval_count", 0))
            said.append(r.get("eval_count", 0))
        if i in (1, 2, 3):
            print(f"  {f.name}: {r['message']['content'].strip()[:70]!r}")
    ask(a.host, {"model": a.model, "messages": [], "keep_alive": 0})          # give the card back
    walls.sort()
    print(f"{a.model}, image {size[0]} x {size[1]}, {len(walls)} decisions")
    print(f"  whole answer   median {statistics.median(walls) * 1000:.0f} ms, slowest but one "
          f"{walls[-2] * 1000:.0f} ms, fastest {walls[0] * 1000:.0f} ms")
    print(f"  inside Ollama  median {statistics.median(inside) * 1000:.0f} ms")
    print(f"  reading        median {statistics.median(looks) * 1000:.0f} ms for {statistics.median(seen):.0f} tokens in")
    print(f"  writing        median {statistics.median(writes) * 1000:.0f} ms for {statistics.median(said):.0f} tokens out")


if __name__ == "__main__":
    main()
