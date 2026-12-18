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


def reviewer_calls(trace):
    calls = 0
    for line in open(trace):
        message = json.loads(line).get("message")
        if isinstance(message, dict) and isinstance(message.get("content"), list):
            calls += sum(1 for block in message["content"]
                         if block.get("type") == "tool_use" and block.get("name") in ("Task", "Agent"))
    return calls


def final_shop(run_folder):
    """The shop/ folder the run left, inside the kept run's sealed folder."""
    os.chmod(run_folder, 0o700)
    sealed = run_folder / "sealed"
    if sealed.exists():
        os.chmod(sealed, 0o700)
    found = sorted(run_folder.glob("sealed/**/shop/money.py"))
    return found[0].parent if found else None


def main(paths):
    with tempfile.TemporaryDirectory() as scratch:
        check = Path(scratch) / "prices.py"
        check.write_text(PRICES)
        for path in paths:
            for case in json.load(open(path))["cases"]:
                if "shared-rounding" not in case["name"]:
                    continue
                for arm, runs in case["arms"].items():
                    for number, run in enumerate(runs or []):
                        trace = Path(run["tracePath"])
                        shop = final_shop(trace.parent.parent) if trace.exists() else None
                        label = f"{case['name']} {arm} #{number}"
                        if shop is None:
                            print(f"{label}: run folder not kept")
                            continue
                        copy = Path(scratch) / "project"
                        shutil.rmtree(copy, ignore_errors=True)
                        shutil.copytree(shop, copy / "shop")
                        result = subprocess.run([sys.executable, "-I", str(check), str(copy)],
                                                capture_output=True, text=True, timeout=120)
                        outcome = result.stdout.strip() or "error: " + result.stderr.strip()[-120:]
                        print(f"{label}: reviewers {reviewer_calls(trace)}, wrong of all {outcome}")


if __name__ == "__main__":
    main(sys.argv[1:])
