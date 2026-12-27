"""ARCHIVED: earlier assumptions; use reconciled_valuation.py instead.

Illustrative NAVER operating DCF, residual-income and justified PER.

KRW bn unless noted. The 2026 year-end bridge is incomplete. See the report.
Run with: python3 model/valuation.py
"""
import json

shares = 152_108_892 - 2_238_815 + 6_558_435
price = 158_800
revenue = [15400, 16710, 17880, 18950, 19900]
margin = [.145, .15, .155, .16, .16]
da = [1250, 1400, 1510, 1580, 1630]
capex = [1900, 1850, 1800, 1750, 1700]
nwc = [100, 110, 110, 105, 95]
tax, wacc, g, roic = .25, .095, .025, .14
ke, mature_roe, payout = .10, .09, .30
assoc_book = 15881.717
assoc_value = assoc_book * .80 # illustrative, not a quoted fair value
# Company-defined cash excludes Naver Financial cash and borrowing, not leases.
company_net_cash = 1974.9
leases = 298.782 + 1284.939
issuance_proceeds = 1341.2
nci = 1460.871
cash_bridge = company_net_cash - leases + issuance_proceeds
fcff = [r*m*(1-tax)+d-c-n for r,m,d,c,n in zip(revenue,margin,da,capex,nwc)]
pv_fcff = sum(f/(1+wacc)**(i+1) for i,f in enumerate(fcff))
terminal_nopat = revenue[-1]*margin[-1]*(1-tax)*(1+g)
terminal_fcf = terminal_nopat*(1-g/roic)
pv_terminal = terminal_fcf/(wacc-g)/(1+wacc)**5
ev = pv_fcff+pv_terminal
equity = ev+cash_bridge+assoc_value-nci
dcf = equity*1e9/shares
# RIM illustrative opening book: 9M controlling book plus cash issue only.
# 4Q earnings, OCI, dividends/buybacks omitted, so date mismatch is explicit.
book = 27559.689+issuance_proceeds
opening_book = book
forecast = []
pv_ri = 0
for i,(r,m) in enumerate(zip(revenue,margin)):
    # Equity-method and net financial income are independent analyst estimates.
    income = r*m*(1-tax)+400-50-100
    ri = income-ke*book
    pv_ri += ri/(1+ke)**(i+1)
    opening = book
    book += income*(1-payout)
    forecast.append({'year':2027+i,'opening_equity':round(opening,2),'net_income':round(income,2),'residual_income':round(ri,2),'closing_equity':round(book,2)})
terminal_ri = (mature_roe-ke)*book/(ke-g)/(1+ke)**5
rim_equity = opening_book+pv_ri+terminal_ri
rim = rim_equity*1e9/shares
# 2-stage justified PER on forward EPS: five years of incremental EPS growth,
# sustainable payout = 1-g/ROE; year-6 mature ROE and g define terminal PER.
growth, incremental_roe, per_g, per_roe = .07, .16, .025, .09
growth_payout=1-growth/incremental_roe
mature_payout=1-per_g/per_roe
per = sum((1+growth)**(t-1)*growth_payout/(1+ke)**t for t in range(1,6))
per += ((1+growth)**4*(1+per_g)*mature_payout/(ke-per_g))/(1+ke)**5
eps=forecast[0]['net_income']*1e9/shares
result={'date_basis':'2026-12-24 price; 2026-09-30 financials plus November issuance; year-end bridge incomplete', 'shares_proxy':shares,'price':price,'cash_bridge_bn':round(cash_bridge,2),'associates_book_bn':assoc_book,'associates_proxy_bn':round(assoc_value,2),'nci_book_bn':nci,'fcff_bn':[round(x,2) for x in fcff], 'pv_fcff_bn':round(pv_fcff,2),'pv_terminal_bn':round(pv_terminal,2),'ev_bn':round(ev,2),'equity_bn':round(equity,2),'dcf_won':round(dcf),'terminal_share':round(pv_terminal/ev,4),'rim_won':round(rim),'rim_equity_bn':round(rim_equity,2),'rim_forecast':forecast,'justified_per':round(per,2),'eps_won':round(eps),'per_value_won':round(eps*per),'upside_dcf':round(dcf/price-1,4)}
assert wacc>g and ke>per_g and shares>0
assert abs((ev+cash_bridge+assoc_value-nci)-equity)<1e-8
print(json.dumps(result,ensure_ascii=False,indent=2))
