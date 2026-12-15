"""Audit a live route and explicitly mapped percentages. Python 3.9+, stdlib."""
import argparse
import json
import math
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U000323af]")
WORD = re.compile(r"[^\W_]+(?:[.'’-][^\W_]+)*")
PCT = re.compile(r"([+−-]?\d+(?:\.\d+)?)\s*[%％]")


def counts(text):
    return len(HAN.findall(text)), len(WORD.findall(HAN.sub(" ", text)))


def number(value, positive=False, integer=False):
    if (type(value) not in (float, int) or not math.isfinite(value)
            or value < 0 or (positive and not value) or (integer and int(value) != value)):
        raise ValueError(f"invalid amount or count: {value!r}")
    return value


def rounded_equal(value, printed):
    """Compare to the precision actually printed, including trailing zeros."""
    label = Decimal(printed.replace("−", "-"))
    return value.quantize(Decimal(1).scaleb(label.as_tuple().exponent),
                          rounding=ROUND_HALF_UP) == label


def audit_metric(metric, visible, unmatched, fail):
    """One displayed percentage per local group. Pair rows are [id, old, new]."""
    label = metric["label"]
    if not label or label not in visible:
        fail("label absent from slide")
    matches = PCT.findall(label)
    if len(matches) != 1:
        raise ValueError("provide exactly one percentage per metric label")
    printed = matches[0]
    if printed in unmatched:
        unmatched.remove(printed)
    else:
        fail("percentage missing or mapped twice")
    if not metric.get("source", "").strip():
        fail("missing source")
    if metric["kind"] == "share":
        a = number(metric["count"], integer=True)
        n = number(metric["n"], positive=True, integer=True)
        if a > n:
            fail("count exceeds denominator")
        if not re.search(rf"(?<![0-9]){a}/{n}(?![0-9])", label):
            fail("missing count/base")
        expected = Decimal(a) * 100 / Decimal(n)
    elif metric["kind"] == "saving":
        rows = metric["pairs"]
        if not rows or any(len(row) != 3 or row[0] is None or not str(row[0]).strip() for row in rows):
            raise ValueError("need matched [id, baseline, candidate] rows")
        if len({str(row[0]) for row in rows}) != len(rows):
            raise ValueError("duplicate pair ID")
        n = len(rows)
        base = [Decimal(str(number(row[1]))) for row in rows]
        diff = [v - Decimal(str(number(row[2]))) for v, row in zip(base, rows)]
        if not sum(base):
            raise ValueError("zero baseline has no relative saving")
        delta = sum(diff)
        expected = delta * 100 / sum(base)
        wins = sum(d > 0 for d in diff)
        ties = diff.count(0)
        print(f"    {n} pairs, saved {delta}, mean {delta / n:.3f}, "
              f"W/T/L {wins}/{ties}/{n-wins-ties}, range {min(diff)}..{max(diff)}")
        if n > 1 and any(diff):
            peak = max(diff, key=abs)
            print(f"    without largest absolute change: {delta - peak}")
        if not re.search(rf"(?<![0-9]){wins}/{n}(?![0-9])", label):
            fail("wins/base missing or incorrect")
        # Fractions and percentages must not satisfy an absolute or mean label.
        amounts = PCT.sub(" ", label)
        amounts = re.sub(r"\d+\s*/\s*\d+", " ", amounts)
        for key, actual in (("total", delta), ("mean", delta / n)):
            token = metric.get(key, "")
            if not isinstance(token, str) or not re.fullmatch(r"[+−-]?\d+(?:\.\d+)?", token):
                fail(f"missing printed {key}")
                continue
            pattern = r"(?<![0-9.+−-])" + re.escape(token) + r"(?![0-9.])"
            amounts, found = re.subn(pattern, " ", amounts, count=1)
            if not rounded_equal(actual, token) or not found:
                fail(f"incorrect or missing {key}")
    else:
        raise ValueError("unsupported metric kind (review manually)")
    if not rounded_equal(expected, printed):
        fail(f"incorrect percentage {printed}% (calculated {expected:.4f}%)")


def audit(data):
    failures, reviews = [], []
    slot = number(data["slot_s"], positive=True)
    reserve = number(data["reserve_s"])
    usable = slot - reserve
    if usable <= 0:
        raise ValueError("no live time after reserves")
    han_rate = number(data.get("han_per_min", 200), positive=True)
    word_rate = number(data.get("words_per_min", 130), positive=True)
    max_demos = number(data.get("max_demos", math.ceil(usable / 600)), integer=True)
    max_action = number(data.get("max_action_s", usable * .15))
    planned = actions = demos = live = 0
    ids = set()
    for slide in data["slides"]:
        key = slide["id"]
        if not isinstance(key, str) or not key.strip() or key in ids:
            raise ValueError(f"blank or duplicate slide ID {key!r}")
        ids.add(key)
        role = slide["role"]
        if role not in ("main", "appendix"):
            raise ValueError(f"{key}: unknown role")
        visible = slide["visible"]
        speech = slide.get("speech", "")
        h, w = counts(visible)
        buttons, tabs, disclosures = [number(slide[k], integer=True)
                                       for k in ("buttons", "tabs", "disclosures")]
        print(f"{key} {role}: Han {h}, other words {w}, "
              f"buttons/tabs/disclosures {buttons}/{tabs}/{disclosures}")
        if not visible.strip():
            reviews.append(f"{key}: check text coverage")
        if not slide.get("takeaway", "").strip():
            failures.append(f"{key}: missing takeaway")
        for alias in data.get("aliases", []):
            if alias in visible or alias in speech:
                reviews.append(f"{key}: check alias {alias!r}")
        if role == "main":
            live += 1
            if h > 100 or w > 50 or buttons + tabs + disclosures > 3:
                reviews.append(f"{key}: inspect density")
            if number(slide["required_actions"], integer=True):
                failures.append(f"{key}: conclusion requires interaction")
            if not speech.strip() or not slide.get("planned_s"):
                failures.append(f"{key}: missing speech or time")
            action = number(slide["action_s"])
            actions += action
            demos += int(action > 0)
            sh, sw = counts(speech)
            response = number(slide.get("response_s", 0))
            estimate = (60 * (sh / han_rate + sw / word_rate) + action
                        + number(slide["pause_s"]) + response)
            budget = number(slide.get("planned_s", 0))
            if response and estimate > budget + 1e-8:
                failures.append(f"{key}: audience response and speech exceed page budget")
            print(f"    planned {budget}s, estimated {estimate:.1f}s")
            planned += max(estimate, budget)
        unmatched = PCT.findall(visible)
        groups = {}
        for metric in slide.get("metrics", []):
            group, scope = metric["group"], metric["scope"]
            if not group or not scope:
                failures.append(f"{key}: missing group or scope")
            if groups.setdefault(group, scope) != scope:
                failures.append(f"{key}: mixed scopes in {group}")
            audit_metric(metric, visible, unmatched,
                         lambda issue: failures.append(f"{key}: {issue}"))
        if unmatched:
            failures.append(f"{key}: unmapped percentages {unmatched}")
    if not live:
        raise ValueError("no main slides")
    print(f"Route {planned:.1f}/{usable:g}s, demo slides {demos}/{max_demos}, "
          f"actions {actions:g}/{max_action:g}s")
    if planned > usable + 1e-8:
        failures.append("route over budget")
    if demos > max_demos or actions > max_action:
        reviews.append("interaction budget exceeded")
    for item in reviews:
        print("REVIEW", item)
    for item in failures:
        print("FAIL", item)
    return 1 if failures else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        sys.exit(audit(json.loads(args.plan.read_text(encoding="utf-8"))))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, AttributeError) as error:
        print(f"INVALID: {error}", file=sys.stderr)
        sys.exit(2)
