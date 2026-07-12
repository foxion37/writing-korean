import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "upstream_sync", ROOT / "scripts/upstream_sync.py"
)
assert SPEC is not None and SPEC.loader is not None
upstream_sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(upstream_sync)


class ValidatePushTargetTests(unittest.TestCase):
    def test_allows_expected_main_origin_and_push_url(self):
        with patch.object(
            upstream_sync,
            "run",
            side_effect=[
                "main",
                upstream_sync.EXPECTED_ORIGIN,
                upstream_sync.EXPECTED_ORIGIN,
            ],
        ):
            upstream_sync.validate_push_target()

    def test_rejects_wrong_branch(self):
        with patch.object(upstream_sync, "run", return_value="feature"):
            with self.assertRaisesRegex(RuntimeError, "expected main"):
                upstream_sync.validate_push_target()

    def test_rejects_wrong_origin(self):
        with patch.object(
            upstream_sync,
            "run",
            side_effect=["main", "https://github.com/example/other.git"],
        ):
            with self.assertRaisesRegex(RuntimeError, "unexpected origin"):
                upstream_sync.validate_push_target()

    def test_rejects_wrong_push_url(self):
        with patch.object(
            upstream_sync,
            "run",
            side_effect=[
                "main",
                upstream_sync.EXPECTED_ORIGIN,
                "https://github.com/example/other.git",
            ],
        ):
            with self.assertRaisesRegex(RuntimeError, "unexpected URL"):
                upstream_sync.validate_push_target()


if __name__ == "__main__":
    unittest.main()
