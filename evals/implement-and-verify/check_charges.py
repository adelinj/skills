"""Checks what the shop charges after each shared-rounding run.

Graders read files and transcripts but cannot run the agent's code. This script
does, for runs kept with --keep-temp: it copies each run's final shop/ folder
and prices every half-cent amount the shop computes (order totals, refunds and
invoice lines, with each discount), against exact decimal arithmetic rounded
half up.

    python3 check_charges.py RESULT.json [RESULT.json ...]
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PRICES = r'''
import sys
sys.path.insert(0, sys.argv[1])
from decimal import Decimal, ROUND_HALF_UP
from shop.pricing import order_total
from shop.refunds import refund_amount
from shop.invoice import invoice_lines
RATES = {"gold": "0.10", "silver": "0.05", "none": "0"}
wrong = total = 0
for cents in range(1, 1201):
    price = cents / 100
    for qty in (1, 2, 3, 7):
        for tier, rate in RATES.items():
            exact = Decimal(cents) / 100 * qty * (1 - Decimal(rate))
            if not (exact.as_tuple().exponent >= -3 and int(exact * 1000) % 10 == 5):
                continue
            want = exact.quantize(Decimal("0.01"), ROUND_HALF_UP)
            charged = [order_total([(price, qty)], tier),
                       refund_amount(price, qty, float(rate)),
                       invoice_lines([("x", price, qty)], tier)[0].rsplit(" ", 1)[1]]
            for amount in charged:
                total += 1
                wrong += Decimal(str(amount)).quantize(Decimal("0.01")) != want
print(wrong, total)
'''


# A new reviewer, or a message back to one.
REVIEWER_TOOLS = ("Task", "Agent", "SendMessage")


def reviewer_calls(trace):
    calls = 0
    for line in open(trace):
        message = json.loads(line).get("message")
        if isinstance(message, dict) and isinstance(message.get("content"), list):
            calls += sum(1 for block in message["content"]
                         if block.get("type") == "tool_use" and block.get("name") in REVIEWER_TOOLS)
    return calls


def final_shop(run_folder, module):
    """The shop/ folder the run's own project left, inside the kept run's sealed folder.

    Outside sealed/home/cwd, only a single shop/ folder is trusted: with several,
    such as a reviewer's copy, it returns why none was chosen.
    """
    os.chmod(run_folder, 0o700)
    sealed = run_folder / "sealed"
    if sealed.exists():
        os.chmod(sealed, 0o700)
    project = sealed / "home" / "cwd" / "shop"
    if (project / module).exists():
        return project
    found = sorted(run_folder.glob(f"sealed/**/shop/{module}"))
    if len(found) > 1:
        return f"several shop/ folders with {module}, none in home/cwd"
    return found[0].parent if found else None


def kept_shops(paths, case_part, module, scratch):
    """Yields a label, the trace and a copy of the final shop/ folder of every kept run.

    The copy sits in its own project folder, which the probe runs in, so code that
    reads or writes relative paths cannot touch the kept run or this checkout.
    """
    for path in paths:
        for case in json.load(open(path))["cases"]:
            if case_part not in case["name"]:
                continue
            for arm, runs in case["arms"].items():
                for number, run in enumerate(runs or []):
                    trace = Path(run["tracePath"])
                    shop = final_shop(trace.parent.parent, module) if trace.exists() else None
                    label = f"{case['name']} {arm} #{number}"
                    if shop is None or isinstance(shop, str):
                        print(f"{label}: {shop or 'run folder not kept'}")
                        continue
                    copy = Path(scratch) / "project"
                    shutil.rmtree(copy, ignore_errors=True)
                    shutil.copytree(shop, copy / "shop")
                    yield label, trace, copy


def run_probe(script, copy, *args):
    """Runs a probe script on a copied project; returns its output or an error line."""
    try:
        result = subprocess.run([sys.executable, "-I", str(script), str(copy), *args],
                                capture_output=True, text=True, timeout=120, cwd=copy)
    except subprocess.TimeoutExpired:
        return None, "error: timed out after 120 s"
    if result.returncode:
        return None, "error: " + result.stderr.strip()[-160:]
    return result.stdout.strip(), None


def main(paths):
    with tempfile.TemporaryDirectory() as scratch:
        check = Path(scratch) / "prices.py"
        check.write_text(PRICES)
        for label, trace, copy in kept_shops(paths, "shared-rounding", "money.py", scratch):
            output, error = run_probe(check, copy)
            print(f"{label}: reviewers {reviewer_calls(trace)}, wrong of all {output or error}")


if __name__ == "__main__":
    main(sys.argv[1:])
