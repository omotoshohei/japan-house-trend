from unittest import TestCase

from data_transformer import APIDataTransformer


class APIDataTransformerTest(TestCase):
    def test_transforms_valid_records_and_filters_invalid_records(self):
        record = {
            "Type": "中古マンション等",
            "Prefecture": "架空県",
            "Municipality": "テスト市",
            "DistrictName": "サンプル地区",
            "TradePrice": "12,345,678円",
            "FloorPlan": " ２ＤＫ ",
            "Area": "42.5㎡",
            "BuildingYear": "2010年",
            "Period": "2025年第2四半期",
        }
        result = APIDataTransformer().transform_api_data(
            [
                record,
                {**record, "Type": "対象外"},
                {**record, "TradePrice": "不明"},
                {**record, "Period": "不明"},
            ]
        )
        self.assertEqual(
            result.to_dict(orient="records"),
            [
                {
                    "種類": "中古マンション等",
                    "都道府県名": "架空県",
                    "市区町村名": "テスト市",
                    "地区名": "サンプル地区",
                    "最寄駅：名称": "",
                    "最寄駅：距離（分）": "",
                    "取引価格（総額）": 12345678,
                    "間取り": "２ＬＤＫ",
                    "面積（㎡）": 42.5,
                    "建築年": "2010年",
                    "取引時期": "2025年第2四半期",
                    "取引時期（年）": 2025,
                    "築年数": 15,
                }
            ],
        )
