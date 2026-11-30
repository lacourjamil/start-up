"""Generate the 8 Men's S&C evening Fit Pack pack.json files (4 age brackets x 2 tiers)."""
import json
from datetime import date
from pathlib import Path

OUT = Path(__file__).parent / "packs"
OUT.mkdir(exist_ok=True)

AGES = {
    "21-28": dict(tag="PRIME", warm="5-10 min", peakA=6, peakB=6, young=True,
                  sq="Barbell Back Squat", sq2="Zercher Squat", dl="Conventional Deadlift",
                  bench="Barbell Flat Bench Press", incline="Incline Barbell Bench Press", inc_ss="Incline Dumbbell Bench Press",
                  ohp="Standing Barbell Overhead Press", row="Barbell Rows", row2="T-Bar Row", vpullB="Weighted Pull-Ups",
                  rdl="Barbell Romanian Deadlift", split="Bulgarian Split Squats", hip="Barbell Hip Thrust",
                  focus="Your recovery is at its fastest, so this bracket earns the heaviest barbell work, the lowest rep floors and full 6-day weeks.",
                  rule="Ages 21-28: recovery is fast, so push the top of each phase hard, but never trade form for load or skip the recovery weeks."),
    "28-35": dict(tag="PEAK", warm="8-10 min", peakA=6, peakB=6, young=True,
                  sq="Barbell Back Squat", sq2="Zercher Squat", dl="Conventional Deadlift",
                  bench="Barbell Flat Bench Press", incline="Incline Dumbbell Bench Press", inc_ss="Incline Smith Machine Chest Press",
                  ohp="Standing Barbell Overhead Press", row="Barbell Rows", row2="Chest-Supported Dumbbell Row", vpullB="Weighted Pull-Ups",
                  rdl="Barbell Romanian Deadlift", split="Bulgarian Split Squats", hip="Barbell Hip Thrust",
                  focus="Work, family and late days stack up in this bracket, so every week keeps the barbell lifts heavy while a longer warm up and fixed rest days protect recovery.",
                  rule="Ages 28-35: sleep is the multiplier, so on a short-sleep night keep the planned sets but stay 1 rep further from failure."),
    "36-44": dict(tag="POWER", warm="10-12 min", peakA=5, peakB=6, young=False,
                  sq="Barbell Back Squat", sq2="Belt Squats", dl="Trap Bar Deadlift",
                  bench="Barbell Flat Bench Press", incline="Incline Dumbbell Bench Press", inc_ss="Incline Chest Press",
                  ohp="Seated Dumbbell Shoulder Press", row="Seated Cable Row", row2="Chest-Supported Dumbbell Row", vpullB="Wide-Grip Lat Pulldown",
                  rdl="Dumbbell Romanian Deadlift", split="Bulgarian Split Squats", hip="Barbell Hip Thrust",
                  focus="Joints need more prep than muscles in this bracket, so the trap bar replaces the floor deadlift, rep floors stay at 5-6 and every warm up runs 10-12 minutes.",
                  rule="Ages 36-44: if a joint (not the muscle) aches during a lift, drop to the next lighter ramp-up weight and finish the sets there."),
    "45-57": dict(tag="LEGACY", warm="12-15 min", peakA=5, peakB=5, young=False,
                  sq="Belt Squats", sq2="Leg Press", dl="Trap Bar Deadlift",
                  bench="Dumbbell Flat Bench Press", incline="Incline Dumbbell Bench Press", inc_ss="Incline Chest Press",
                  ohp="Landmine Press", row="Chest-Supported Dumbbell Row", row2="Seated Cable Row", vpullB="Wide-Grip Lat Pulldown",
                  rdl="Dumbbell Romanian Deadlift", split="Dumbbell Step-Up", hip="Barbell Hip Thrust",
                  focus="Strength is the best longevity tool in this bracket, so spine-friendly lifts (belt squat, trap bar, dumbbell and landmine pressing) replace heavy barbell loading and reps stay at 5 or more.",
                  rule="Ages 45-57: never grind a rep, keep 2 reps in reserve on every squat and deadlift set, and take the extra rest day whenever sleep or joints are off."),
}

# ---------------- loading tables ----------------
def L(w, ph, s, e, cue, hl=False):
    return dict(week=w, phase=ph, sets=s, effort=e, cue=cue, highlight=hl)

LOAD = {
 ("A", "21-28"): [("3 × 8-10","RIR 3"),("3 × 8-10","RIR 2-3"),("4 × 8","RIR 2"),("3 × 8","RIR 3-4"),("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("5 × 6","RIR 1-2"),("3 × 6","RIR 3-4"),("4 × 6","RIR 2"),("4 × 5-6","RIR 1-2"),("4 × 5","RIR 1"),("3 × 5","RIR 1-2")],
 ("A", "28-35"): [("3 × 8-10","RIR 3"),("3 × 8-10","RIR 2-3"),("4 × 8","RIR 2"),("3 × 8","RIR 3-4"),("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("5 × 6","RIR 1-2"),("3 × 6","RIR 3-4"),("4 × 6","RIR 2"),("4 × 5-6","RIR 1-2"),("4 × 5","RIR 1-2"),("3 × 5","RIR 1-2")],
 ("A", "36-44"): [("3 × 10","RIR 3"),("3 × 8-10","RIR 3"),("4 × 8","RIR 2-3"),("3 × 8","RIR 3-4"),("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("4 × 6-8","RIR 2"),("3 × 8","RIR 3-4"),("4 × 6-8","RIR 2"),("4 × 6","RIR 2"),("4 × 6","RIR 1-2"),("3 × 6","RIR 2")],
 ("A", "45-57"): [("3 × 10-12","RIR 3"),("3 × 10","RIR 3"),("4 × 10","RIR 2-3"),("3 × 10","RIR 3-4"),("4 × 8-10","RIR 2-3"),("4 × 8","RIR 2"),("4 × 8","RIR 2"),("3 × 8","RIR 3-4"),("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("4 × 6-8","RIR 2"),("3 × 8","RIR 2")],
 ("B", "21-28"): [("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("5 × 6","RIR 1-2"),("3 × 6","RIR 3"),("4 × 6","RIR 2"),("5 × 5","RIR 1-2"),("5 × 4-5","RIR 1"),("3 × 5","RIR 3"),("5 × 5","RIR 1-2"),("5 × 3-5","RIR 1"),("4 × 3","RIR 1"),("Top set of 3","RIR 0-1")],
 ("B", "28-35"): [("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("5 × 6","RIR 1-2"),("3 × 6","RIR 3"),("4 × 6","RIR 2"),("5 × 5","RIR 1-2"),("5 × 5","RIR 1"),("3 × 5","RIR 3"),("5 × 5","RIR 1-2"),("5 × 4-5","RIR 1"),("4 × 3-4","RIR 1"),("Top set of 3","RIR 1")],
 # 36-44: floors held at 5 reps (matches the bracket focus text)
 ("B", "36-44"): [("4 × 8","RIR 2-3"),("4 × 6-8","RIR 2"),("5 × 6","RIR 2"),("3 × 6","RIR 3"),("4 × 6-8","RIR 2"),("5 × 6","RIR 1-2"),("5 × 5","RIR 1-2"),("3 × 6","RIR 3"),("5 × 5","RIR 1-2"),("5 × 5","RIR 1-2"),("4 × 5","RIR 1-2"),("Top set of 5","RIR 1-2")],
 # 45-57: never below RIR 2 (matches the bracket rule text)
 ("B", "45-57"): [("4 × 8-10","RIR 2-3"),("4 × 8","RIR 2"),("4 × 6-8","RIR 2"),("3 × 8","RIR 3"),("4 × 6-8","RIR 2"),("4 × 6","RIR 2"),("5 × 6","RIR 2"),("3 × 6","RIR 3"),("4 × 6","RIR 2"),("5 × 5","RIR 2"),("4 × 5","RIR 2"),("Top set of 5","RIR 2")],
}
PHASE_NAMES = ["FOUNDATION"]*3 + ["RECOVERY"] + ["BUILD"]*3 + ["RECOVERY"] + ["INTENSIFY"]*3 + ["REASSESS"]

# ---------------- sessions ----------------
STRETCH = {
    "squat": "leg swings, hip circles, walking knee hugs, bodyweight squats",
    "hinge": "cat-cow, hip circles, leg swings, bodyweight good mornings",
    "push": "arm circles, thoracic rotations, band dislocates, inchworms",
    "pull": "arm circles, band dislocates, thoracic rotations, dead hangs",
}

def R(name, sets, eff, rest, pair=None):
    r = dict(name=name, sets=sets, effort=eff, rest=rest)
    if pair:
        r["pair"] = pair
    return r


def sessions(p):
    y = p["young"]
    old = p["tag"] == "LEGACY"
    pullup = "Pull-Ups" if y else "Band-Assisted Pull-Ups"
    jump = "Jump Squats" if not old else "Bodyweight Squats"
    burpee = "Burpees" if y else "Step-Back Burpees"
    dips = "Dips" if not old else "Close-Grip Push-Ups"
    pike = "Pike Push-Ups" if not old else "Incline Push-Ups"
    # name, title, focus, stretch key, lead phrase, warm, compound, superset, bilateral, isolation, calisthenics
    S = {
     "FBA": ("Full Body A", ["FULL BODY ", "A"], "Squat & Press Strength", "squat",
             f"Full Body A builds your squat and press, so the {p['sq'].lower()} and {p['bench'].lower()} come first",
             "Banded Glute Bridge", [p["sq"], p["bench"]],
             ["Seated Reverse Grip Lat Pulldowns", "Dumbbell Lateral Raise"],
             ["Dumbbell Walking Lunges", "Single-Arm Dumbbell Row"],
             ["Seated Leg Curl", "Cable Rope Triceps Pushdown"],
             [("Push-Ups", "2-3 × 8-15"), ("Forearm Plank", "2-3 × 20-40s")]),
     "FBB": ("Full Body B", ["FULL BODY ", "B"], "Hinge & Overhead Strength", "hinge",
             f"Full Body B builds your hinge and overhead press, so the {p['dl'].lower()} and {p['ohp'].lower()} come first",
             "Band Pull-Aparts", [p["dl"], p["ohp"]],
             ["Incline Dumbbell Bench Press", "Seated Cable Row" if p["row"] != "Seated Cable Row" else "Chest-Supported Dumbbell Row"],
             [p["split"], "Single-Arm Dumbbell Bench Press"],
             ["Leg Extension", "Dumbbell Bicep Curl"],
             [("Inverted Rows", "2-3 × 8-12"), ("Side Plank", "2-3 × 20-30s/side")]),
     "FBC": ("Full Body C", ["FULL BODY ", "C"], "Leg Drive & Row Strength", "squat",
             f"Full Body C builds leg drive and a strong back, so the {p['sq2'].lower()} and {p['row'].lower()} come first",
             "Band Face Pull", [p["sq2"], p["row"]],
             ["Flat Chest Press", "Dumbbell Romanian Deadlift"],
             ["Dumbbell Step-Up" if p["split"] != "Dumbbell Step-Up" else "Dumbbell Reverse Lunge", "Half-Kneeling Single-Arm Lat Pulldown"],
             ["Hammer Curl", "Standing Calf Raise"],
             [("Bodyweight Squats", "2-3 × 15-20"), ("Reverse Crunch", "2-3 × 10-15")]),
     "UA": ("Upper A", ["UPPER ", "A"], "Chest & Back Strength", "push",
            f"Upper A trains the chest, back, shoulders and arms, so the {p['bench'].lower()} and {p['row'].lower()} come first",
            "Band Pull-Aparts", [p["bench"], p["row"]],
            [p["inc_ss"], "Dumbbell Lateral Raise"],
            ["Single-Arm Dumbbell Row", "Single-Arm Cable Chest Press"],
            ["Cable Rope Triceps Pushdown", "Dumbbell Bicep Curl"],
            [("Push-Ups", "2-3 × 10-20"), ("Forearm Plank", "2-3 × 30-45s")]),
     "LA": ("Lower A", ["LOWER ", "A"], "Squat Strength", "squat",
            f"Lower A trains the quads, glutes and hamstrings, so the {p['sq'].lower()} comes first",
            "Banded Glute Bridge", [p["sq"]],
            ["Leg Press" if p["sq2"] != "Leg Press" else "Hack Squat", p["rdl"]],
            [p["split"], "Dumbbell Walking Lunges"],
            ["Leg Extension", "Standing Calf Raise"],
            [(jump, "2-3 × 8-12"), ("Mountain Climbers", "2-3 × 20-30s")]),
     "UB": ("Upper B", ["UPPER ", "B"], "Press & Pull Strength", "pull",
            f"Upper B shifts the focus to the shoulders and lats, so the {p['ohp'].lower()} and reverse grip pulldown come first",
            "Band Face Pull", [p["ohp"], "Seated Reverse Grip Lat Pulldowns"],
            ["Incline Smith Machine Chest Press" if p["inc_ss"] != "Incline Smith Machine Chest Press" else "Flat Chest Press", "Chest-Supported Dumbbell Row" if p["row"] != "Chest-Supported Dumbbell Row" else "Seated Cable Row"],
            ["Half-Kneeling Single-Arm Lat Pulldown", "Single-Arm Dumbbell Bench Press"],
            ["Overhead Cable Triceps Extension", "Hammer Curl"],
            [("Inverted Rows", "2-3 × 8-12"), (burpee, "2-3 × 8-12")]),
     "LB": ("Lower B", ["LOWER ", "B"], "Deadlift Strength", "hinge",
            f"Lower B shifts the focus to the hips and hamstrings, so the {p['dl'].lower()} comes first",
            "Banded Lateral Walk", [p["dl"]],
            [p["hip"], "Goblet Squats"],
            ["Single-Leg Romanian Deadlift", "Dumbbell Lateral Lunge"],
            ["Seated Leg Curl", "Seated Calf Raise"],
            [("Hanging Knee Raises", "2-3 × 8-15"), ("High Knees", "2-3 × 20-30s")]),
     "PUA": ("Push A", ["PUSH ", "A"], "Chest Strength", "push",
             f"Push A trains the chest, shoulders and triceps, so the {p['bench'].lower()} and {p['incline'].lower()} come first",
             "Band External Rotation", [p["bench"], p["incline"]],
             ["Seated Dumbbell Shoulder Press" if p["ohp"] != "Seated Dumbbell Shoulder Press" else "Landmine Press", "Incline Cable Flys"],
             ["Single-Arm Dumbbell Shoulder Press", "Single-Arm Cable Chest Press"],
             ["Overhead Cable Triceps Extension", "Machine Chest Flys"],
             [(dips, "2-3 × 8-15"), ("Push-Ups", "2-3 × 10-20")]),
     "PLA": ("Pull A", ["PULL ", "A"], "Row Strength", "pull",
             f"Pull A trains the back, rear delts and biceps, so the {p['row'].lower()} and reverse grip pulldown come first",
             "Band Pull-Aparts", [p["row"], "Seated Reverse Grip Lat Pulldowns"],
             ["Seated Cable Row" if p["row"] != "Seated Cable Row" else "Chest-Supported Dumbbell Row", "Dumbbell Shrugs"],
             ["Single-Arm Dumbbell Row", "Half-Kneeling Single-Arm Lat Pulldown"],
             ["Dumbbell Bicep Curl", "Forearm Curls with Curlbar"],
             [("Inverted Rows", "2-3 × 8-15"), ("Hanging Knee Raises", "2-3 × 8-15")]),
     "LGA": ("Legs A", ["LEGS ", "A"], "Squat Strength", "squat",
             f"Legs A trains the quads, glutes and hamstrings, so the {p['sq'].lower()} comes first",
             "Banded Glute Bridge", [p["sq"]],
             ["Leg Press" if p["sq2"] != "Leg Press" else "Hack Squat", "Seated Leg Curl"],
             [p["split"], "Dumbbell Walking Lunges"],
             ["Leg Extension", "Standing Calf Raise"],
             [(jump, "2-3 × 8-12"), ("Side Plank", "2-3 × 20-40s/side")]),
     "PUB": ("Push B", ["PUSH ", "B"], "Overhead Strength", "push",
             f"Push B leads with the shoulders, so the {p['ohp'].lower()} and {p['inc_ss'].lower()} come first",
             "Band External Rotation", [p["ohp"], p["inc_ss"]],
             ["Dumbbell Flat Bench Press" if p["bench"] != "Dumbbell Flat Bench Press" else "Flat Chest Press", "Decline Cable Flys"],
             ["Single-Arm Landmine Press", "Single-Arm Cable Chest Fly"],
             ["Cable Lateral Raise", "Cable Rope Triceps Pushdown"],
             [(pike, "2-3 × 8-12"), ("Tricep Dips" if not old else "Push-Ups", "2-3 × 8-15")]),
     "PLB": ("Pull B", ["PULL ", "B"], "Vertical Pull Strength", "pull",
             f"Pull B leads with the vertical pull, so the {p['vpullB'].lower()} and {p['row2'].lower()} come first",
             "Band Face Pull", [p["vpullB"], p["row2"]],
             ["Straight-Arm Cable Pulldown", "Reverse Pec Deck"],
             ["Single-Arm Cable Row", "Single-Arm Seated Machine Row"],
             ["Hammer Curl", "Incline Dumbbell Curl"],
             [(pullup, "2-3 × 5-10"), ("Forearm Plank", "2-3 × 30-45s")]),
     "LGB": ("Legs B", ["LEGS ", "B"], "Hinge Strength", "hinge",
             f"Legs B leads with the hinge, so the {p['dl'].lower()} comes first",
             "Banded Lateral Walk", [p["dl"]],
             [p["hip"], "Goblet Squats"],
             ["Single-Leg Romanian Deadlift", "Dumbbell Step-Up" if p["split"] != "Dumbbell Step-Up" else "Dumbbell Reverse Lunge"],
             ["Seated Leg Curl", "Seated Calf Raise"],
             [("Reverse Crunch", "2-3 × 10-15"), ("Mountain Climbers", "2-3 × 20-30s")]),
    }
    return S


def schedule(tier, age, p):
    """Return list of phases: (weeks label, days, split label, [session keys], level, phase name)."""
    FB = ["FBA", "FBB", "FBC"]
    UL = ["UA", "LA", "UB", "LB"]
    P5A = ["PUA", "PLA", "LGA", "UB", "LB"]
    P5B = ["PUB", "PLB", "LGB", "UA", "LA"]
    P6 = ["PUA", "PLA", "LGA", "PUB", "PLB", "LGB"]
    if tier == "A":
        peak = (6, "6-Day Push Pull Legs", P6) if p["peakA"] == 6 else (5, "5-Day Push Pull Legs + Upper Lower", P5A)
        return [
            ("W1-3", 3, "3-Day Full Body", FB, "Start Up", "Foundation"),
            ("W4", 3, "3-Day Full Body", FB, "Start Up", "Recovery"),
            ("W5-7", 4, "4-Day Upper Lower", UL, "Start Up", "Build"),
            ("W8", 3, "3-Day Full Body", FB, "Start Up", "Recovery"),
            ("W9-11", peak[0], peak[1], peak[2], "Faith is Fitness", "Intensify"),
            ("W12", 4, "4-Day Upper Lower", UL, "Faith is Fitness", "Reassess"),
        ]
    peak = (6, "6-Day Push Pull Legs", P6, "SuperHero") if p["peakB"] == 6 else (5, "5-Day Push Pull Legs + Upper Lower", P5B, "SuperHero")
    return [
        ("W1-3", 4, "4-Day Upper Lower", UL, "Faith is Fitness", "Foundation"),
        ("W4", 3, "3-Day Full Body", FB, "Faith is Fitness", "Recovery"),
        ("W5-7", 5, "5-Day Push Pull Legs + Upper Lower", P5A, "Faith is Fitness", "Build"),
        ("W8", 3, "3-Day Full Body", FB, "Faith is Fitness", "Recovery"),
        ("W9-11", peak[0], peak[1], peak[2], peak[3], "Intensify"),
        ("W12", 4, "4-Day Upper Lower", UL, "SuperHero", "Reassess"),
    ]


SHORT = {"3-Day Full Body": "3-DAY FULL BODY", "4-Day Upper Lower": "4-DAY UPPER LOWER",
         "5-Day Push Pull Legs + Upper Lower": "5-DAY PPL + UL", "6-Day Push Pull Legs": "6-DAY PPL"}
WEEKLAYOUT = "3-Day weeks train Days 1, 3 and 5, 4-Day weeks train Days 1, 2, 4 and 5, 5-Day weeks train Days 1, 2, 3, 5 and 6, and 6-Day weeks train Days 1-6, so Day 7 is always off."


def wk_span(labels):
    nums = set()
    for x in labels:
        a, _, b = x[1:].partition("-")
        nums.update(range(int(a), int(b or a) + 1))
    nums, runs = sorted(nums), []
    for n in nums:
        if runs and n == runs[-1][1] + 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    parts = [f"{a}-{b}" if a != b else f"{a}" for a, b in runs]
    word = "Weeks" if len(nums) > 1 else "Week"
    return f"{word} " + " + ".join(parts)


def build(tier, age):
    p = AGES[age]
    S = sessions(p)
    phases = schedule(tier, age, p)
    # session level: highest level of any phase it is used in (calisthenics follow that)
    order, uses = [], {}
    for wk, n, split, keys, lvl, ph in phases:
        for i, k in enumerate(keys, 1):
            if k not in uses:
                order.append(k)
                uses[k] = []
            uses[k].append((wk, n, split, i, lvl))
    rank = {"Start Up": 0, "Faith is Fitness": 1, "SuperHero": 2}
    old = p["tag"] == "LEGACY"
    days = []
    for k in order:
        name, title, focus, skey, lead, warm, comp, ss, bil, iso, cal = S[k]
        u = uses[k]
        # level for the session = its first block that isn't only a recovery/reassess week
        main = [x for x in u if x[0] in ("W1-3", "W5-7", "W9-11")] or u
        lvl = min((x[4] for x in main), key=lambda v: rank[v]) if tier == "A" else max((x[4] for x in main), key=lambda v: rank[v])
        # calisthenics only hidden when the session is never used above Start Up
        # (fixes Upper/Lower sessions that are reused in W9-12 at Faith is Fitness)
        startup = all(x[4] == "Start Up" for x in u)
        first = main[0]
        label = f"{SHORT[first[2]]} / DAY {first[3]} OF {first[1]}"
        weeks = wk_span(sorted({x[0] for x in u}, key=lambda s: int(s[1:].split('-')[0])))
        others = [x for x in u if x[2] != first[2]]
        extra = ""
        if others:
            o = others[0]
            extra = f" In {wk_span([o[0]])} it also runs as Day {o[3]} of the {o[2]}."
        if lvl == "Start Up" or old:
            iso_p = "4 × 12-15 reps of light-moderate weight, RIR 1-2 / 45-60s rest"
            iso_rows = [R(x, "4 × 12-20" if "Calf" in x else "4 × 12-15", "RIR 1-2", "45-60S") for x in iso]
        else:
            iso_p = "4 × 10-15 reps of light-moderate weight, RIR 0-2 / 45-60s rest"
            iso_rows = [R(x, "4 × 12-20" if "Calf" in x else "4 × 10-15", "RIR 0-2", "45-60S") for x in iso]
        lead_lift = comp[0].lower()
        ramp = "3" if old else "2-3"
        pct = "at about 40%, 55% and 70%" if old else "chosen from about 40%, 55% and 70%"
        d = {
            "name": name, "title": title,
            "subtitle": weeks.upper(),
            "session": name.split()[-1], "focus": focus,
            "type": "Strength & Conditioning", "level": lvl,
            "intensity": {"Start Up": "Moderate", "Faith is Fitness": "Moderate-High", "SuperHero": "High"}[lvl],
            "intro": f"{lead} while you're fresh and the load lightens through every segment to a strong finish.{extra}",
            "day_label": label, "day_card": f"DAY {first[3]}",
            "doc_day": f"{weeks} / {SHORT[first[2]].title().replace('Ppl', 'PPL').replace('Ul', 'UL')} Day {first[3]}",
            "no_calisthenics": startup,
            "segments": {
                "warmup": {"mission": "ACTIVATION",
                           "note": f"Before this exercise, perform {p['warm']} of Dynamic and Mobility Stretching ({STRETCH[skey]}), and after it do {ramp} lighter ramp-up sets of {lead_lift} {pct} of your working weight.",
                           "rows": [R(warm, "2-3 × 10-12/side" if "Lateral Walk" in warm else "2-3 × 10-12", "LIGHT", "15-30S")]},
                "compound": {"mission": focus.upper(),
                             "prescription": f"Weekly loading from the 12-Week Loading page, RIR guided / 2-3 min rest, after {ramp} ramp-up sets.",
                             "rows": [R(x, "Weekly loading", "SEE LOADING", "2-3 MIN") for x in comp]},
                "superset": {"rows": [R("A1. " + ss[0], "3 × 10-12", "RIR 1-3", "-", "PAIR A"), R("A2. " + ss[1], "3 × 10-12", "RIR 1-3", "60-90S", "PAIR A")]},
                "bilateral": {"rows": [R(x, "3-4 × 10-12/side", "RIR 2-3", "90S") for x in bil]},
                "isolation": {"prescription": iso_p, "rows": iso_rows},
                "calisthenics": {"rows": [R(n, s, "HOLD" if ("Plank" in n) else "HIGH", "30-60S") for n, s in cal]},
            },
        }
        days.append(d)

    loads = LOAD[(tier, age)]
    cues_a = ["Learn the movement, pick a weight you could lift 3 more times", "Add a small amount of weight if every set felt smooth",
              "Same reps, slightly heavier", "3 lighter days, about 10% off Week 3", "New split, start just above your Week 3 weight",
              "Fewer reps, heavier load", "Heaviest block so far", "3 lighter days, about 10% off Week 7",
              "More days, start just above your Week 7 weight", "Push the load with clean form", "Top working weights of the program",
              "Compare weights to Week 1, retake body weight, waist and photos"]
    cues_b = ["Settle the groove, smooth bar speed on every rep", "Add load when all sets move at the same speed",
              "First heavy block of the program", "3 lighter days, about 10% off Week 3", "New split, start just above your Week 3 weight",
              "Heavier, keep the rest full", "Heaviest block so far", "3 lighter days, about 10% off Week 7",
              "Peak split, start just above your Week 7 weight", "Push the load with clean form", "Top working weights of the program",
              "Work up to the top set, then compare to Week 1 and retake photos"]
    cues = cues_a if tier == "A" else cues_b
    rows = []
    for i, ((s, e), ph, c) in enumerate(zip(loads, PHASE_NAMES, cues), 1):
        hl = ph in ("RECOVERY", "REASSESS")
        r = L(f"W{i:02d}", ph, s, e, c, hl)
        tagx = f" ({ph.title()})" if hl else ""
        r["doc"] = f"Week {i}{tagx}: {s}, {e}, {c[0].lower() + c[1:]}"
        rows.append(r)

    comp_names = []
    for d in days:
        for r in d["segments"]["compound"]["rows"]:
            if r["name"].lower() not in [c.lower() for c in comp_names]:
                comp_names.append(r["name"])
    comp_list = ", ".join(x.lower() for x in comp_names[:-1]) + " and " + comp_names[-1].lower()
    if tier == "A":
        cal_rule = "Calisthenics starts in Week 9 at the Faith is Fitness level, 2 sets in Week 9 and 3 sets from Week 10, adding reps or seconds each week while form stays clean."
    else:
        cal_rule = "Calisthenics: 2 sets in recovery weeks, 3 sets in every other week, adding reps or seconds each week while form stays clean."
    rules = [
        f"Weekly loading applies to every Compound lift ({comp_list}), and loads are set by RIR, so no 1RM test is needed.",
        WEEKLAYOUT,
        "Superset, Bilateral & Unilateral and Isolation: once you hit the top of the rep range on every set with good form, add a small amount of weight next session.",
        cal_rule,
        p["rule"],
    ]

    tiername = "LEVEL UP" if tier == "A" else "NEXT LEVEL"
    levels = "Start Up to Faith is Fitness" if tier == "A" else "Faith is Fitness to SuperHero"
    week = []
    for wk, n, split, keys, lvl, ph in phases:
        names = " / ".join(S[k][0].replace("Full Body ", "FB ").replace("Upper ", "U").replace("Lower ", "L") for k in keys)
        week.append(dict(day=wk, session=f"{n}-DAY {ph.upper()}", lead=split.replace("Push Pull Legs", "PPL"),
                         focus=f"{lvl} / {names}"))
    week.append(dict(day="OFF", session="REST DAYS", lead="20-30 min walk + 10 min mobility", focus="Every week / sleep 7-9 hours"))

    peakdays = max(x[1] for x in phases)
    why = (f"Weeks 1-8 build the lifts on 3 and 4 days a week, the lighter weeks drop back to 3 full body days, and Weeks 9-11 climb to {peakdays} days before Week 12 resets to 4 days so you reassess fresh."
           if tier == "A" else
           f"You start on 4 days, climb to 5 and then {peakdays} days, drop to 3 full body days in each lighter week, and finish on 4 days so the Week 12 top sets are done fresh.")
    if tier == "B" and age == "45-57":
        why = "You start on 4 days, climb to 5 days with two different Push Pull Legs rotations, drop to 3 full body days in each lighter week, and finish on 4 days so the Week 12 top sets are done fresh."

    ftier = "Beginner_to_Intermediate" if tier == "A" else "Intermediate_to_Advanced"
    file_title = f"BODY_FALYF_{ftier}_Mens_SC_Evening_Ages{age}_3-{peakdays}Day_12Week"
    pack = {
        "file_title": file_title,
        "folder": file_title,
        "level": "Start Up" if tier == "A" else "Faith is Fitness",
        "include_calisthenics": True,
        "accent": "orange",
        "system": "Men's S&C",
        "split_name": f"Evening {age}",
        "cover_kicker": f"STRENGTH & CONDITIONING / MEN'S EVENING SERIES / AGES {age}",
        "title": [tiername.split()[0] + " ", tiername.split()[1]],
        "subtitle": f"{p['tag']} {age} / 3-{peakdays} DAYS / 12 WEEKS",
        "intro": f"Build real strength and conditioning after work with a 12 week evening plan that moves from {levels}, so the days per week rise as your fitness does, every muscle trains at least twice a week and each session starts heavy while you're fresh.",
        "details": [dict(value=f"3-{peakdays}", label="Days per week"), dict(value=str(len(days)), label="Sessions"),
                    dict(value="12", label="Weeks"), dict(value=age, label="Age bracket")],
        "week_title": "THE 12 WEEKS",
        "week_heads": ["Weeks", "Days / Phase", "Split", "Level / Sessions"],
        "week_badge": "W1-12",
        "week": week,
        "cover_notes": [
            dict(label="Why this layout", text=why),
            dict(label="Evening sessions", text="Eat a carb and protein meal 2-3 hours before you train, keep caffeine at least 6 hours away from bedtime, finish at least 2 hours before bed and close with 5 minutes of slow breathing and light stretching to wind down."),
            dict(label=f"{p['tag']} {age}", text=p["focus"]),
        ],
        "days": days,
        "loading": {
            "kicker": "12-WEEK LOADING", "title": ["12-WEEK ", "LOADING"],
            "subtitle": "COMPOUND SCHEDULE / RIR GUIDED",
            "intro": "Three phases build from setting the groove to your heaviest clean working weights, with a lighter 3-day week after each of the first two phases and a reassessment in Week 12.",
            "rows": rows, "rules": rules,
            "doc_heading": "Compound 12-Week Loading (schedules)",
        },
        "doc": {
            "h1": f"{tiername}: Men's S&C Evening {age}",
            "goal_line": "Build Strength & Conditioning",
            "level_line": f"· {levels} · 3-{peakdays} Days · 12 Weeks · Training Layout",
            "date": date.today().strftime("%b %d, %Y").replace(" 0", " "),
            "week_list": [f"{wk_span([wk])}: {split} ({lvl}, {ph})" for wk, n, split, keys, lvl, ph in phases],
            "rest_note": "Rest days: 20-30 minute walk plus 10 minutes of mobility, and 7-9 hours of sleep since you train in the evening.",
        },
    }
    return pack


def validate(pk):
    """Sanity checks run on every generated pack; raises AssertionError on a problem."""
    name = pk["file_title"]
    assert len(pk["loading"]["rows"]) == 12, f"{name}: loading table must have 12 weeks"
    for d in pk["days"]:
        names = [r["name"].split(". ", 1)[-1].lower()
                 for seg in d["segments"].values() for r in seg["rows"]]
        dupes = {n for n in names if names.count(n) > 1}
        assert not dupes, f"{name} / {d['name']}: duplicate exercises {dupes}"
    assert any(not d["no_calisthenics"] for d in pk["days"]), f"{name}: no session has calisthenics"


if __name__ == "__main__":
    for tier in ("A", "B"):
        for age in AGES:
            pk = build(tier, age)
            validate(pk)
            (OUT / f"{pk['file_title']}.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1))
            print(pk["file_title"], len(pk["days"]), "sessions")
