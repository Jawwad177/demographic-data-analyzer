import unittest
import demographic_data_analyzer


class DemographicAnalyzerTestCase(unittest.TestCase):
    def test_calculate_demographic_data(self):
        actual = demographic_data_analyzer.calculate_demographic_data(print_data=False)

        expected = {
            "average_age_men": 39.4,
            "percentage_bachelors": 16.4,
            "higher_education_rich": 46.5,
            "lower_education_rich": 17.4,
            "min_work_hours": 1,
            "rich_percentage": 10.0,
            "highest_earning_country": "Iran",
            "highest_earning_country_percentage": 41.9,
            "top_IN_occupation": "Prof-specialty",
        }

        self.assertAlmostEqual(actual["average_age_men"], expected["average_age_men"], places=1)
        self.assertAlmostEqual(actual["percentage_bachelors"], expected["percentage_bachelors"], places=1)
        self.assertAlmostEqual(actual["higher_education_rich"], expected["higher_education_rich"], places=1)
        self.assertAlmostEqual(actual["lower_education_rich"], expected["lower_education_rich"], places=1)
        self.assertEqual(actual["min_work_hours"], expected["min_work_hours"])
        self.assertAlmostEqual(actual["rich_percentage"], expected["rich_percentage"], places=1)
        self.assertEqual(actual["highest_earning_country"], expected["highest_earning_country"])
        self.assertAlmostEqual(actual["highest_earning_country_percentage"], expected["highest_earning_country_percentage"], places=1)
        self.assertEqual(actual["top_IN_occupation"], expected["top_IN_occupation"])


if __name__ == "__main__":
    unittest.main()
