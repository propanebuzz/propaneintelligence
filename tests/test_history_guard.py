import unittest
from scripts.build_dashboard import preserve_history

class HistoryGuardTests(unittest.TestCase):
    def setUp(self):
        self.daily=[{'date':'2026-12-10','cwy':0.89}]
        self.weekly=[{'date':'2026-12-04','inv':100.4,'imports_bpd':0}]
        self.old={'daily':self.daily,'archive':self.weekly}
    def test_preserves_history_with_new_observation(self):
        preserve_history(self.old,self.weekly,self.daily+[{'date':'2026-12-11','cwy':0.9}])
    def test_missing_daily_date_stops(self):
        with self.assertRaisesRegex(ValueError,'omits saved history'):
            preserve_history(self.old,self.weekly,[])
    def test_older_weekly_source_stops(self):
        with self.assertRaisesRegex(ValueError,'omits saved history'):
            preserve_history(self.old,[],self.daily)
    def test_zero_observation_cannot_be_dropped(self):
        with self.assertRaisesRegex(ValueError,'omits validated fields'):
            preserve_history(self.old,[{'date':'2026-12-04','inv':100.4}],self.daily)
    def test_missing_detail_can_be_filled(self):
        self.weekly[0]['imports_bpd']=None
        preserve_history(self.old,[{'date':'2026-12-04','inv':100.4,'imports_bpd':25}],self.daily)
