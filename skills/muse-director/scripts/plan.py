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


def export(plan, directory):
    shots = build_shots(plan)
    directory.mkdir(parents=True, exist_ok=False)
    for index, (_, prompt) in enumerate(shots, 1):
        with (directory / f"shot-{index:02d}.txt").open("x", encoding="utf-8") as file:
            file.write(prompt + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--export", type=Path, metavar="DIR",
                        help="Write one plain-text prompt per shot to a new directory")
    args = parser.parse_args()
    try:
        data = json.loads(args.plan.read_text(encoding="utf-8"))
        if args.export:
            export(data, args.export)
        else:
            print(render(data))
    except (OSError, ValueError) as error:
        sys.exit(f"Error: {error}")
