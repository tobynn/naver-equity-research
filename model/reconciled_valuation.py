"""NAVER: comparable cash-flow, synthetic operating RIM and PER scenarios.

KRW billion except per-share; as-of 2026-12-24, valuation date 2026-12-31.
Independent of actual accounting classification. All future amounts are estimates.
Run `python3 model/reconciled_valuation.py`.
"""
from __future__ import annotations

import json

PRICE = 158_500  # KRX regular-session close; previous draft used NXT 158,800
SHARES_ISSUED_LATEST = 158_687_629
TREASURY_9M = 2_238_815  # latest available proxy; subsequent changes unknown
SHARES = SHARES_ISSUED_LATEST - TREASURY_9M
KE = .10  # synthetic unlevered operating discount rate; scenario, not observed beta
G = .025
ROIC = .14
TAX = .25

# FY26 bridge; 9M amounts are actual, 4Q items are estimated.
net_cash_9m = 1974.9     # IR's cash less fintech cash and borrowings; excludes leases
lease_9m = 298.782 + 1284.939
issuance_proceeds = 1341.1999575
q4_cfo = 2713 - 1882.388454499  # annual sell-side forecast less 9M actual
q4_capex = 500.0                 # analyst assumption; 9M was 1,417.3
q4_other_net_outflow = 250.0    # acquisitions and other discretionary cash uses
q4_dividends = 0.0             # scenario; annual dividend already paid in 9M
q4_net_borrowing = 0.0
q4_lease_change_ex_principal = 0.0
yearend_net_cash = (net_cash_9m - lease_9m + issuance_proceeds + q4_cfo
                    - q4_capex - q4_other_net_outflow - q4_dividends
                    + q4_net_borrowing - q4_lease_change_ex_principal)

book_9m = 27559.688610237
q4_parent_earnings = 1794 - 1383.470
q4_other_comprehensive_income = 0.0  # unknowable at as-of date; sensitivity needed
book_yearend = book_9m + issuance_proceeds + q4_parent_earnings - q4_dividends + q4_other_comprehensive_income

# LY: 9/30 ownership held constant through 12/24, no claim of actual disposal value.
ly_a_shares = 4_291_576_205
ly_price_jpy = 533.1
jpy_krw = 8.2679
naver_holding = .5
ly_gross_bn = ly_a_shares * ly_price_jpy * jpy_krw * naver_holding / 1e9
other_associates_book = 15881.717324017 - 13626.143508
assoc_book = 15881.717324017

revenue = [15400, 16710, 17880, 18950, 19900]
margin = [.145, .150, .155, .160, .160]
da = [1250, 1400, 1510, 1580, 1630]
capex = [1900, 1850, 1800, 1750, 1700]  # existing operator perimeter; excludes SPV GPU
nwc = [100, 110, 110, 105, 95]
noncontrolling_cash = [100]*5 # OTHER subsidiaries' annual NCI outflow; excludes Greeninfra
ai_sales = [300, 600, 850, 1000, 1100]  # illustrative; no published delivery schedule
ai_other_cost_share = .15

def calculate(ly_discount: float, other_book_factor: float, fee_share: float,
              cash_delta: float = 0.0, revenue_multiplier: float = 1.0,
              discount_rate: float = KE, extra_annual_fixed_cost: float = 0.0) -> dict:
    assert 0 <= ly_discount <= 1 and 0 <= other_book_factor <= 1
    assert 0 <= fee_share <= 1 and discount_rate > G
    ly_value = ly_gross_bn*(1-ly_discount)
    others_value = other_associates_book*other_book_factor
    assoc_value = ly_value+others_value
    cash = yearend_net_cash+cash_delta
    # Synthetic carved-out operating capital, not statutory NAVER book/ROE.
    operating_book = book_yearend - assoc_book - cash
    initial_book = operating_book
    items = []
    pv_cash = 0.0
    pv_residual = 0.0
    for i in range(5):
        sales = ai_sales[i]*revenue_multiplier
        ai_fee = sales*fee_share
        # A stress-only fixed expense applies during the explicit period only.
        ai_other = sales*ai_other_cost_share+extra_annual_fixed_cost
        ai_profit = (sales-ai_fee-ai_other)*(1-TAX)
        nopat = revenue[i]*margin[i]*(1-TAX)
        # NCI distributions are treated as recurring operating owner outflows.
        income = nopat + ai_profit - noncontrolling_cash[i]
        cashflow = income+da[i]-capex[i]-nwc[i]
        residual = income-discount_rate*operating_book
        closing = operating_book+income-cashflow
        disc = (1+discount_rate)**(i+1)
        pv_cash += cashflow/disc
        pv_residual += residual/disc
        items.append({'year':2027+i,'operating_revenue_bn':revenue[i],
                      'ai_revenue_bn':sales,'ai_supplier_fee_bn':ai_fee,
                      'ai_other_cost_bn':ai_other,'owner_income_bn':income,
                      'owner_cashflow_bn':cashflow,'opening_synthetic_book_bn':operating_book,
                      'residual_income_bn':residual,'closing_synthetic_book_bn':closing})
        operating_book=closing
    # Reinvestment is tied to terminal NOPAT, not depreciation and CAPEX separately.
    next_nopat = revenue[-1]*margin[-1]*(1-TAX)*(1+G)
    terminal_core_cash = next_nopat*(1-G/ROIC) - noncontrolling_cash[-1]*(1+G)
    terminal_ai_cash = ai_sales[-1]*revenue_multiplier*(1+G)*(1-fee_share-ai_other_cost_share)*(1-TAX)
    terminal_cash = terminal_core_cash+terminal_ai_cash
    terminal_value = terminal_cash/(discount_rate-G)
    terminal_income = terminal_cash+G*operating_book
    terminal_residual = terminal_income-discount_rate*operating_book
    pv_terminal = terminal_value/(1+discount_rate)**5
    dcf_operating = pv_cash+pv_terminal
    rim_operating = initial_book+pv_residual+(terminal_residual/(discount_rate-G))/(1+discount_rate)**5
    total = dcf_operating+cash+assoc_value
    rim_total = rim_operating+cash+assoc_value
    return {'dcf_won':total*1e9/SHARES,'rim_won':rim_total*1e9/SHARES,
            'difference_won':(rim_total-total)*1e9/SHARES,
            'operating_value_bn':dcf_operating,'pv_terminal_bn':pv_terminal,
            'net_cash_bn':cash,'ly_gross_bn':ly_gross_bn,'ly_net_proxy_bn':ly_value,
            'other_associates_proxy_bn':others_value,'yearend_book_bn':book_yearend,
            'synthetic_book_start_bn':initial_book,'synthetic_book_end_bn':operating_book,
            'terminal_owner_income_bn':terminal_income,'terminal_cash_bn':terminal_cash,
            'terminal_synthetic_roe':terminal_income/operating_book,
            'per_forward_eps_won':items[0]['owner_income_bn']*1e9/SHARES,
            'forecast':items}

def main() -> None:
    cases = {
        'bear': calculate(.25, .6, .85, -500, .65),
        'base': calculate(.15, .8, .70, 0, 1.0),
        'bull': calculate(.05, 1.0, .60, 500, 1.25),
    }
    # 12/24 Kakao price and a November EPS forecast: a dated reference, not consensus.
    kakao_per = 30900/2155  # KRX KIND 12/24 close
    # Whole-company EPS and price are compared without adding the assets a second time.
    naver_broker_eps = 11951  # Mirae Asset, 2026-11-12, not this model's EPS
    naver_forward_per = PRICE / naver_broker_eps
    peer_implied_whole_company = naver_broker_eps * kakao_per
    result = {'pricing_date':'2026-12-24', 'valuation_date':'2026-12-31, estimated',
              'price_won':PRICE,'shares_proxy':SHARES,'bridge':{'q4_cfo_bn':q4_cfo,
              'q4_capex_bn':q4_capex,'q4_other_outflow_bn':q4_other_net_outflow,
              'net_cash_yearend_bn':yearend_net_cash,'q4_parent_net_income_bn':q4_parent_earnings,
              'parent_book_yearend_bn':book_yearend},'cases':cases,
              'discount_sensitivity_won':{str(int(rate*100)):calculate(.15,.8,.70,discount_rate=rate)['dcf_won'] for rate in (.09,.10,.11)},
              'fixed_cost_stress_won':calculate(.15,.8,.70,extra_annual_fixed_cost=300)['dcf_won'],
              'peer':{'kakao_price_20261224':30900,'kakao_eps_2027_nov_forecast':2155,
                      'dated_reference_per':kakao_per,'naver_eps_mirae_2027_20261112':naver_broker_eps,
                      'naver_forward_per':naver_forward_per,
                      'unadjusted_whole_company_peer_won':peer_implied_whole_company}}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
