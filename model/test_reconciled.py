"""Independent arithmetic, clean-surplus identity and driver sensitivity checks."""
import math
import unittest
import reconciled_valuation as v


class ReconciledChecks(unittest.TestCase):
    def test_ly_share_count_and_fx(self):
        independently_computed = 4291576205 * 533.1 * (826.79/100) * .5 / 1e9
        self.assertAlmostEqual(v.ly_gross_bn, independently_computed, places=7)

    def test_capital_bridge(self):
        self.assertAlmostEqual(v.book_yearend, 27559.688610237 + 1341.1999575 + 410.53)
        self.assertAlmostEqual(v.yearend_net_cash, 1974.9 - 1583.721 + 1341.1999575 + (2713-1882.388454499) - 500 - 250)

    def test_dcf_rim_identity(self):
        for fee in (.60, .70, .85):
            for h in (.05, .15, .25):
                result = v.calculate(h, .8, fee)
                self.assertAlmostEqual(result['dcf_won'], result['rim_won'], places=6)
                for row in result['forecast']:
                    self.assertAlmostEqual(row['closing_synthetic_book_bn'], row['opening_synthetic_book_bn'] + row['owner_income_bn'] - row['owner_cashflow_bn'])

    def test_sensitivities(self):
        base = v.calculate(.15, .8, .70)
        self.assertGreater(v.calculate(.15, .8, .60)['dcf_won'], base['dcf_won'])
        self.assertLess(v.calculate(.25, .8, .70)['dcf_won'], base['dcf_won'])
        self.assertAlmostEqual(v.calculate(.15, .8, .70, 1000)['dcf_won'] - base['dcf_won'], 1000*1e9/v.SHARES)
        self.assertGreater(v.calculate(.15, .8, .70, revenue_multiplier=1.2)['dcf_won'], base['dcf_won'])
        stress = v.calculate(.15, .8, .70, extra_annual_fixed_cost=300)
        self.assertLess(stress['dcf_won'], base['dcf_won'])
        self.assertAlmostEqual(stress['dcf_won'], stress['rim_won'], places=6)

    def test_scenarios_are_ordered(self):
        bear=v.calculate(.25,.6,.85,-500,.65)['dcf_won']
        base=v.calculate(.15,.8,.70,0,1)['dcf_won']
        bull=v.calculate(.05,1,.60,500,1.25)['dcf_won']
        self.assertTrue(bear<base<bull)

if __name__ == '__main__':
    unittest.main()
