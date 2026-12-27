"""Validate a shot plan and print standalone video prompts."""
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


def render(plan):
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
        output.append(
            f"## {index} · {elapsed}–{elapsed + duration}s · {shot['title']}\n\n"
            f"{duration}s, {plan['ratio']}. {plan['subject']}\n"
            f"Opening frame: {shot['start']}\nAction: {shot['action']}\n"
            f"Camera: {shot['camera']}\nLighting: {shot['light']}\n"
            f"Sound: {shot['sound']}\nFinal frame: {shot['end']}"
        )
        elapsed += duration
        previous = shot["end"]
    require(elapsed == total, f"shots add up to {elapsed}s, expected {total}s")
    return "\n\n".join(output)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 plan.py PLAN.json")
    try:
        print(render(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
    except (OSError, ValueError) as error:
        sys.exit(f"Invalid plan: {error}")
