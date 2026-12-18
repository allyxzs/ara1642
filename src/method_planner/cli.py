
import json, sys
from .core import analyze, DEMO_INPUT, grafico_svg
from .server import make_server, PORT
def show(r):
    print(f"ARA 1642 Scientific Method Planner — score {r['score']}/100 ({r['verdictKey']})")
    for m in r["metrics"]: print(f"  {m['key']}: {m['value']}")
    for d in r["details"]: print(f"  {d}")
def main(argv=None):
    args = [x for x in (argv or sys.argv[1:]) if not x.startswith("--lang")]
    cmd = args[0] if args else "demo"
    if cmd in ("--version","version"): print("ara1642 1.0.0")
    elif cmd == "demo": show(analyze(DEMO_INPUT))
    elif cmd == "plan":
        if len(args) < 2: print("usage: ara1642 plan <file.json>", file=sys.stderr); return 2
        with open(args[1], encoding="utf-8") as f: show(analyze(json.load(f)))
    elif cmd == "grafico":
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as f: f.write(grafico_svg())
        else: sys.stdout.write(grafico_svg())
    elif cmd == "serve":
        print(f"ARA 1642 at http://127.0.0.1:{PORT}"); make_server().serve_forever()
    else: print("Usage: ara1642 demo | plan <file.json> | grafico [out.svg] | serve | --version  [--lang en|pt|es]")
    return 0
