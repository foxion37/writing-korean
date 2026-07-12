import importlib.util
import sys
import tempfile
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


class MainPushTests(unittest.TestCase):
    def test_commit_push_validates_target_before_pushing_origin_main(self):
        events: list[object] = []
        state = {
            "repos": [{
                "name": "example",
                "url": "https://github.com/example/repo.git",
                "branch": "main",
                "last_seen_head": "old-head",
            }],
        }
        push_command = [
            "git",
            "-c",
            "credential.helper=!gh auth git-credential",
            "push",
            "origin",
            "main",
        ]

        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            with (
                patch.object(upstream_sync, "ROOT", root),
                patch.object(upstream_sync, "DEFAULT_STATE", root / "state.json"),
                patch.object(upstream_sync, "DEFAULT_LOG", root / "updates.md"),
                patch.object(upstream_sync.sys, "argv", ["upstream_sync.py", "--commit", "--push"]),
                patch.object(upstream_sync, "dirty_paths", return_value=[]),
                patch.object(upstream_sync, "load_state", return_value=state),
                patch.object(upstream_sync, "remote_head", return_value="new-head"),
                patch.object(upstream_sync, "now_iso", return_value="2026-07-12T09:30:00+09:00"),
                patch.object(upstream_sync, "append_log"),
                patch.object(upstream_sync, "validate"),
                patch.object(
                    upstream_sync,
                    "validate_push_target",
                    side_effect=lambda: events.append("validated"),
                ),
                patch.object(upstream_sync.subprocess, "run") as subprocess_run,
            ):
                subprocess_run.side_effect = lambda command, **_kwargs: events.append(command)
                self.assertEqual(upstream_sync.main(), 0)

            subprocess_run.assert_any_call(
                push_command,
                cwd=str(root),
                check=True,
            )
            self.assertLess(events.index("validated"), events.index(push_command))


if __name__ == "__main__":
    unittest.main()
