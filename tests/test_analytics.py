import unittest
import json
from pathlib import Path
import numpy as np
import pandas as pd
import build_dashboard as b

class AnalyticsTests(unittest.TestCase):
    def test_join(self):
        self.assertEqual(len(b.tickets),60); self.assertEqual(len(b.tourism),60); self.assertEqual(len(b.core),60)
        self.assertFalse(b.core.duplicated(['date','city']).any()); self.assertFalse(b.core.isna().any().any())
        self.assertEqual(b.quality['Unmatched records'],0)
    def test_metrics(self):
        m=b.metrics(b.core)
        self.assertEqual(m['purchases'],32810); self.assertEqual(m['visits'],46150)
        self.assertAlmostEqual(m['price'],331.676318195672); self.assertAlmostEqual(m['satisfaction'],4.36)
    def test_rankings(self):
        self.assertEqual([b.city_metrics[c]['purchases'] for c in b.cities],[9140,10910,5390,4390,2980])
        self.assertEqual([b.city_metrics[c]['visits'] for c in b.cities],[12600,15280,7520,6350,4400])
        self.assertAlmostEqual(b.city_metrics['AlUla']['price'],505)
        self.assertEqual(max(b.cities,key=lambda c:b.city_metrics[c]['satisfaction']),'AlUla')
    def test_correlations(self):
        self.assertAlmostEqual(b.corr(b.core,'ticket_purchases'),-.23307343897482546)
        self.assertAlmostEqual(b.corr(b.core,'satisfaction'),.5099329697130647)
        self.assertIsNone(b.corr(b.core.iloc[:2],'satisfaction'))
        self.assertIsNone(b.corr(b.core.assign(ticket_price_sar=100),'satisfaction'))
    def test_filter(self):
        s=b.core[(b.core.city!='Jeddah')&(b.core.date>='2025-02-03')]
        self.assertEqual(len(s),32)
        self.assertEqual(b.metrics(b.core[b.core.city!='Jeddah'])['purchases'],21900)
        self.assertIsNone(b.metrics(b.core.iloc[:0])['price'])
        self.assertIsNone(b.metrics(b.core.iloc[:0])['satisfaction'])
    def test_complaints(self):
        d=b.complaint_data
        self.assertEqual(d.complaints.sum(),433)
        self.assertEqual(d.loc[d.complaints.idxmax(),'city'],'Jeddah')
        self.assertEqual(d.loc[d.rate.idxmax(),'city'],'AlUla')
        self.assertAlmostEqual(d.rate.max(),76/4400*1000)
        self.assertAlmostEqual(b.reference['complaint_rate'],433/46150*1000)
    def test_publication(self):
        d=b.published_types
        self.assertEqual((d.status=='Published').sum(),3)
        self.assertEqual((d.status=='Withheld').sum(),2)
        self.assertTrue(d.loc[d.status=='Withheld',['complaints','rate']].isna().all().all())
    def test_historical(self):
        self.assertEqual(b.historical.groupby('year').visitors.sum().tolist(),[201200,222000,252000])
        self.assertAlmostEqual(b.historical.loc[b.historical.year==2023,'seasonal_index'].mean(),1)
        self.assertTrue(b.historical.loc[b.historical.year==2023,'year_growth'].isna().all())
    def test_satisfaction_reversal(self):
        self.assertAlmostEqual(b.annual_overall['2024'],4.4)
        self.assertAlmostEqual(b.annual_overall['2025'],4.1886363636363635)
        self.assertTrue(np.allclose(np.array(b.scores_2025)-np.array(b.scores_2024),.1))
    def test_monthly_peaks(self):
        g=b.monthly_data
        self.assertEqual(g.loc[g.groupby('city').visitors.idxmax(),'visitors'].tolist(),[4300,3800,3900,8500,8200])
    def test_artifacts(self):
        root=Path(b.__file__).parent
        data=json.loads((root/'docs/assets/dashboard-data.json').read_text())
        self.assertEqual(len(data['joined_dataset']),60)
        self.assertTrue(all(x['complaints'] is None and x['rate'] is None for x in data['published_complaint_types'] if x['status']=='Withheld'))
        self.assertTrue((root/'docs/index.html').is_file())
        self.assertTrue((root/'dashboard.html').is_file())
    def test_training_figures(self):
        figures=b.training_figures()
        self.assertEqual(len(figures),20)
        for fig in figures: self.assertTrue(fig.to_json())

if __name__=='__main__': unittest.main()
