import unittest
from scripts.meta_ad_observations import parse_ads

class MetaObservationTests(unittest.TestCase):
    def test_group_label_and_advertiser_are_preserved_without_roi(self):
        text='Active\nLibrary ID: 12345678\nStarted running on Oct 1, 2026\n3 ads use this creative and text\nSee summary details\nExample Brand\nSponsored\nProduct text\nEXAMPLE.COM'
        ad=parse_ads(text,'2026-10-21T12:00:00+00:00','BR','filhote')[0]
        self.assertEqual(ad['advertiser'],'Example Brand')
        self.assertEqual(ad['days_since_reported_start'],20)
        self.assertEqual(ad['grouped_creative_count'],3)
        self.assertTrue(ad['active_marker_observed'])
        self.assertTrue(all(ad[k] is None for k in ['roi','roas','sales','spend','virality']))
    def test_missing_date_remains_unknown(self):
        ad=parse_ads('Active\nLibrary ID: 12345678\nSee ad details\nBrand\nSponsored','2026-10-21','US','guide')[0]
        self.assertIsNone(ad['days_since_reported_start'])
    def test_future_date_and_inactive_status_not_treated_as_active_long_running(self):
        ad=parse_ads('Inactive\nLibrary ID: 12345678\nStarted running on Oct 22, 2026','2026-10-21','MX','guía')[0]
        self.assertIsNone(ad['reported_start_date'])
        self.assertFalse(ad['active_marker_observed'])
    def test_page_shell_is_not_a_zero_results_market_claim(self):
        self.assertEqual(parse_ads('Meta Ad Library\nSearch by keyword or advertiser','2026-10-21','ES','guía'),[])

if __name__=='__main__':unittest.main()
