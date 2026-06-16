from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from src.feature_manager import FeatureStore


class FeatureStoreTests(unittest.TestCase):
    def test_add_and_list_features(self) -> None:
        with TemporaryDirectory() as tmp_dir:
            db_path = Path(tmp_dir) / "features.json"
            store = FeatureStore(db_path)
            store.add_feature("Auth", "Implement login")
            store.add_feature("Dashboard", "")

            open_items = store.list_features()
            self.assertEqual(2, len(open_items))
            self.assertEqual("Auth", open_items[0]["title"])

    def test_done_filters_from_default_listing(self) -> None:
        with TemporaryDirectory() as tmp_dir:
            db_path = Path(tmp_dir) / "features.json"
            store = FeatureStore(db_path)
            first = store.add_feature("Billing")
            store.add_feature("Reports")
            updated = store.mark_done(first["id"])

            self.assertIsNotNone(updated)
            self.assertTrue(updated["done"])
            self.assertEqual(1, len(store.list_features()))
            self.assertEqual(2, len(store.list_features(include_done=True)))

    def test_remove_feature(self) -> None:
        with TemporaryDirectory() as tmp_dir:
            db_path = Path(tmp_dir) / "features.json"
            store = FeatureStore(db_path)
            item = store.add_feature("Notifications")
            removed = store.remove_feature(item["id"])

            self.assertIsNotNone(removed)
            self.assertEqual(item["id"], removed["id"])
            self.assertEqual(0, len(store.list_features(include_done=True)))


if __name__ == "__main__":
    unittest.main()
