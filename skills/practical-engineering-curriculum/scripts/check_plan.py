"""Check curriculum timing, dependencies and declared assessment coverage."""

import argparse
import json
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"invalid JSON number {value}")


def text(value):
    return isinstance(value, str) and bool(value.strip())


def ids(value, label):
    require(isinstance(value, list) and all(map(text, value)),
            f"{label} must be a list of nonblank IDs")
    require(len(set(value)) == len(value), f"duplicate ID in {label}")
    return set(value)


def check(plan):
    require(isinstance(plan, dict), "plan must be an object")
    budget, target = plan.get("budget"), plan.get("target", 80)
    require(type(budget) is int and budget > 0, "budget must be a positive integer")
    require(type(target) is int and 0 <= target <= 100, "target must be an integer from 0 to 100")
    outcomes = ids(plan.get("outcomes"), "outcomes")
    require(outcomes, "outcomes must not be empty")
    modules = plan.get("modules")
    require(isinstance(modules, list) and modules, "modules must be a nonempty list")

    seen, taught, checked = set(), set(), set()
    practice = theory = overhead = 0
    for i, module in enumerate(modules):
        label = f"modules[{i}]"
        require(isinstance(module, dict), f"{label} must be an object")
        mid = module.get("id")
        require(text(mid), f"{label}.id must be a nonblank string")
        require(mid not in seen, f"duplicate module ID {mid!r}")
        missing = ids(module.get("needs"), f"{mid}.needs") - seen
        require(not missing, f"{mid} needs earlier modules {sorted(missing)}")
        seen.add(mid)

        for field in ("practice", "theory", "overhead"):
            value = module.get(field)
            require(type(value) is int and value >= 0, f"{mid}.{field} must be a nonnegative integer")
        p, t = module["practice"], module["theory"]
        require(p + t > 0, f"{mid} needs positive learning time")
        practice += p
        theory += t
        overhead += module["overhead"]

        teaches = ids(module.get("teaches"), f"{mid}.teaches")
        require(teaches <= outcomes, f"{mid} teaches unknown outcomes {sorted(teaches - outcomes)}")
        taught.update(teaches)
        checks = module.get("checks")
        require(isinstance(checks, dict), f"{mid}.checks must be an object")
        require(not checks or p > 0, f"{mid} needs practice time for checks")
        for outcome, criterion in checks.items():
            require(outcome in outcomes, f"{mid} checks unknown outcome {outcome!r}")
            require(outcome in taught, f"{mid} checks {outcome!r} before teaching it")
            require(text(criterion), f"{mid}.checks[{outcome!r}] needs a nonblank criterion")
            checked.add(outcome)

    require(checked == outcomes, f"unchecked outcomes {sorted(outcomes - checked)}")
    total = practice + theory + overhead
    require(total <= budget, f"estimated {total} minutes exceeds budget of {budget}")
    learning = practice + theory
    print(f"Estimated minutes: practice={practice} theory={theory} overhead={overhead} "
          f"total={total} budget={budget}")
    print(f"Practice share: {100 * practice / learning:.2f}% (target {target}%)")
    if 100 * practice != target * learning:
        print("warning: practice share differs from target", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", help="UTF-8 JSON file or - for stdin")
    path = parser.parse_args().plan
    try:
        raw = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
        check(json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant))
    except (OSError, ValueError, RecursionError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
