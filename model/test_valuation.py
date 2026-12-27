"""Independent checks of the disclosed input arithmetic and model output."""
import json
import subprocess
import sys
from pathlib import Path

p = Path(__file__).with_name('valuation.py')
r = json.loads(subprocess.check_output([sys.executable, str(p)], text=True))
assert r['shares_proxy'] == 152_108_892 - 2_238_815 + 6_558_435
assert abs(r['fcff_bn'][0] - (15400 * .145 * .75 + 1250 - 1900 - 100)) < .01
assert abs(r['equity_bn'] - (r['ev_bn'] + r['cash_bridge_bn'] + r['associates_proxy_bn'] - r['nci_book_bn'])) < .03
assert abs(r['dcf_won'] - r['equity_bn'] * 1e9 / r['shares_proxy']) < 1
assert abs(r['per_value_won'] - r['eps_won'] * r['justified_per']) < 100
assert abs(r['upside_dcf'] - (r['dcf_won'] / r['price'] - 1)) < .001
print('valuation arithmetic: PASS; financial assumptions and timing remain unverified')
