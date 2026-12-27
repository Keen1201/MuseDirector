"""Validate a shot plan and print standalone video prompts."""
import argparse
import json
import re
import sys
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fields(obj, keys, label):
    require(isinstance(obj, dict), f"{label} must be an object")
    for key in keys.split():
        value = obj.get(key)
        require(isinstance(value, str) and value.strip(), f"{label}: missing {key}")


def build_shots(plan):
    fields(plan, "ratio subject", "plan")
    require(re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", plan["ratio"]), "invalid ratio")
    total = plan.get("seconds")
    require(type(total) is int and total > 0, "invalid total seconds")
    shots = plan.get("shots")
    require(isinstance(shots, list) and shots, "expected a nonempty shots list")
    elapsed, previous, output = 0, None, []
    for index, shot in enumerate(shots, 1):
        label = f"shot {index}"
        fields(shot, "title start action camera light sound end", label)
        duration = shot.get("seconds")
        require(type(duration) is int and duration > 0, f"{label}: invalid seconds")
        join = shot.get("join", "match")
        require(join in ("match", "cut"), f"{label}: invalid join")
        if previous is not None and join == "match":
            require(previous == shot["start"], f"{label}: start differs from previous end")
        output.append((
            f"## {index} · {elapsed}–{elapsed + duration}s · {shot['title']}",
            f"{duration}s, {plan['ratio']}. {plan['subject']}\n"
            f"Opening frame: {shot['start']}\nAction: {shot['action']}\n"
            f"Camera: {shot['camera']}\nLighting: {shot['light']}\n"
            f"Sound: {shot['sound']}\nFinal frame: {shot['end']}"
        ))
        elapsed += duration
        previous = shot["end"]
    require(elapsed == total, f"shots add up to {elapsed}s, expected {total}s")
    return output


def render(plan):
    return "\n\n".join(f"{title}\n\n{prompt}" for title, prompt in build_shots(plan))


def revisions(plan, previous):
    originals = {}
    for number, (_, prompt) in enumerate(build_shots(previous), 1):
        originals.setdefault(prompt, number)
    return [(i, prompt, originals.get(prompt))
            for i, (_, prompt) in enumerate(build_shots(plan), 1)]


def export(plan, directory, previous=None):
    if previous is None:
        shots = [(i, text) for i, (_, text) in enumerate(build_shots(plan), 1)]
    else:
        shots = [(i, text) for i, text, old in revisions(plan, previous) if old is None]
    if not shots:
        return 0
    directory.mkdir(parents=True, exist_ok=False)
    for index, prompt in shots:
        with (directory / f"shot-{index:02d}.txt").open("x", encoding="utf-8") as file:
            file.write(prompt + "\n")
    return len(shots)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--export", type=Path, metavar="DIR",
                        help="Write one plain-text prompt per shot to a new directory")
    parser.add_argument("--since", type=Path, metavar="OLD_PLAN",
                        help="Compare rendered prompts and export only new ones")
    args = parser.parse_args()
    try:
        data = json.loads(args.plan.read_text(encoding="utf-8"))
        previous = None
        if args.since:
            previous = json.loads(args.since.read_text(encoding="utf-8"))
            for index, _, old in revisions(data, previous):
                status = "NEW" if old is None else f"same prompt as old shot {old:02d}"
                print(f"Shot {index:02d}: {status}")
        if args.export:
            count = export(data, args.export, previous)
            print(f"Exported {count} prompt(s).")
        elif not args.since:
            print(render(data))
    except (OSError, ValueError) as error:
        sys.exit(f"Error: {error}")
