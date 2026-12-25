#!/usr/bin/env python3
"""Built-in Reel renderer CLI.

  reel.py doctor
  reel.py voice lines.txt voice.mp3
  reel.py time voice.mp3 lines.txt timing.json
  reel.py lint|sheet PLAN.json
  reel.py stills PLAN.json 0.5,4,8
  reel.py render PLAN.json OUTPUT.mp4
  reel.py check PLAN.json OUTPUT.mp4
  reel.py archive PLAN.json [options]
  reel.py history [options]
  reel.py series [options]
"""
import json
import os
import subprocess
import sys

D = os.path.dirname(os.path.abspath(__file__))
ENGINE = {"mythology": "katha.py", "horror": "reel2d.py"}

def run(script, *args):
    return subprocess.run([sys.executable, os.path.join(D, script), *args]).returncode

def main(args):
    if not args:
        sys.exit(__doc__)
    cmd, rest = args[0], args[1:]
    routes = {"doctor": ("zaroori.py",), "voice": ("tts.py",),
              "time": ("awaaz.py",), "archive": ("archive.py", "save"),
              "history": ("archive.py", "list"), "series": ("series.py",)}
    if cmd in routes:
        return run(*routes[cmd], *rest)
    if cmd not in ("lint", "sheet", "stills", "render", "check") or not rest:
        sys.exit(__doc__)
    if "--backend" in rest:
        i = rest.index("--backend")
        if i + 1 >= len(rest) or rest[i+1] not in ("auto", "legacy"):
            sys.exit("Lite supports only the built-in renderer (auto or legacy).")
        del rest[i:i+2]
    legacy = "--legacy" in rest
    rest = [x for x in rest if x != "--legacy"]
    if not rest or (cmd in ("stills", "render", "check") and len(rest) < 2):
        sys.exit(__doc__)
    spec = rest[0]
    with open(spec, encoding="utf-8") as f:
        data = json.load(f)
    world = data.get("world")
    if world not in ENGINE:
        sys.exit('Plan needs "world": "mythology" or "horror".')
    backend = data.get("render_backend", "auto")
    if backend not in ("auto", "legacy", None):
        sys.exit("Lite supports only the built-in renderer. Remove render_backend or set it to legacy.")
    if cmd in ("lint", "render"):
        status = run("reel_lint_v3.py", spec, *([] if legacy else ["--strict"]))
        if status:
            return status
    if cmd == "lint":
        return run("qa.py", spec, *([] if legacy else ["--require-style-lock"]))
    if cmd == "check":
        return run("qa.py", spec, rest[1])
    if cmd == "sheet":
        return run(ENGINE[world], spec, "--sheet")
    if cmd == "stills":
        return run(ENGINE[world], spec, "--dekho", rest[1])
    status = run("qa.py", spec, *([] if legacy else ["--require-style-lock"]))
    if status:
        return status
    status = run(ENGINE[world], spec, rest[1])
    if status:
        return status
    status = run("qa.py", spec, rest[1])
    if status:
        return status
    from art_manifest import write_manifest
    write_manifest(data, rest[1])
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
