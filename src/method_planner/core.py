
"""Experiment-design planner core (standard library only)."""
DEMO_INPUT = {'question': 'Does light intensity change seedling growth?', 'hypothesis': 'Seedlings under stronger light grow taller in 14 days.', 'independent': 'light intensity (lux)', 'dependent': 'height after 14 days (cm)', 'controlled': ['water volume', 'soil type', 'temperature', 'seed batch'], 'levels': [200, 600, 1200], 'replicates': 8, 'controlGroup': True, 'randomized': True, 'measurement': 'ruler, same hour daily'}

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    issues, details = [], []
    checks = []
    def chk(ok, label, issue):
        checks.append(bool(ok))
        if not ok: issues.append(issue)
        details.append(("OK  " if ok else "MISS") + " " + label)
    chk(bool(str(data.get("question","")).strip()), "research question stated", "no research question")
    hyp = str(data.get("hypothesis",""))
    chk(len(hyp) >= 20, "testable hypothesis written", "hypothesis missing or too short to test")
    chk(bool(data.get("independent")), "independent variable named", "independent variable missing")
    chk(bool(data.get("dependent")), "dependent variable named", "dependent variable missing")
    controlled = data.get("controlled") or []
    chk(len(controlled) >= 2, f"{len(controlled)} controlled variables", "fewer than 2 controlled variables")
    levels = data.get("levels") or []
    chk(len(levels) >= 2, f"{len(levels)} levels of the independent variable", "need at least 2 levels to compare")
    reps = int(data.get("replicates") or 0)
    chk(reps >= 3, f"{reps} replicates per level", "fewer than 3 replicates: spread cannot be estimated")
    chk(bool(data.get("controlGroup")), "control group present", "no control group")
    chk(bool(data.get("randomized")), "assignment randomized", "assignment not randomized (bias risk)")
    chk(bool(data.get("measurement")), "measurement method defined", "measurement method undefined")
    completeness = round(100 * sum(checks) / len(checks))
    total_trials = max(len(levels),1) * max(reps,0)
    if reps and reps < 5:
        details.append(f"Tip: {reps} replicates is thin; 5+ per level steadies the mean.")
    details.append(f"Plan: {len(levels)} levels x {reps} replicates = {total_trials} trials"
                   + (" plus control group." if data.get("controlGroup") else "."))
    score = max(0, min(100, completeness - 4*len(issues)))
    return {"agent":"ara1642","score":score,
            "verdictKey":"strong" if score>=85 else "ok" if score>=55 else "weak",
            "metrics":[{"key":"completeness","value":str(completeness)},
                       {"key":"controlledCount","value":str(len(controlled))},
                       {"key":"totalTrials","value":str(total_trials)},
                       {"key":"issues","value":str(len(issues))}],
            "details":details}

def grafico_svg():
    r = analyze(DEMO_INPUT)
    vals = [abs(float(m["value"])) for m in r["metrics"]]
    mx = max(vals + [1.0]); bars = []
    for i, m in enumerate(r["metrics"]):
        w = vals[i]/mx*420; y = 70+i*56
        bars.append(f'<text x="24" y="{y+18}" fill="#cbd5e1" font-size="14">{m["key"]}</text>'
                    f'<rect x="210" y="{y}" width="{w:.2f}" height="26" rx="8" fill="#fb923c"/>'
                    f'<text x="{222+w:.2f}" y="{y+18}" fill="#eef4ff" font-size="14">{m["value"]}</text>')
    h = 110 + len(r["metrics"])*56
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}">'
            f'<rect width="100%" height="100%" fill="#070b12"/>'
            f'<text x="24" y="40" fill="#eef4ff" font-size="22" font-weight="bold">Scientific Method Planner — score {r["score"]}</text>\n'
            + "\n".join(bars) + "\n</svg>\n")
