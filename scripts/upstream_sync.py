#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse


KST = dt.timezone(dt.timedelta(hours=9), name="Asia/Seoul")
EXPECTED_ORIGIN = "https://github.com/foxion37/writing-korean.git"


def repo_root() -> Path:
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return Path(result.stdout.strip())


ROOT = repo_root()
DEFAULT_STATE = ROOT / "skills/writing-korean/references/upstream-state.json"
DEFAULT_LOG = ROOT / "UPSTREAM_UPDATES.md"


def run(command: list[str], *, cwd: Path = ROOT) -> str:
    result = subprocess.run(
        command,
        cwd=str(cwd),
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return result.stdout.strip()


def now_iso() -> str:
    return dt.datetime.now(KST).replace(microsecond=0).isoformat()


def load_state(path: Path) -> dict:
    if not path.exists():
        return {
            "tracked_at": now_iso(),
            "repos": [
                {
                    "name": "im-not-strange-ai",
                    "url": "https://github.com/itssosunny/im-not-strange-ai.git",
                    "branch": "main",
                    "last_seen_head": None,
                },
                {
                    "name": "im-not-ai",
                    "url": "https://github.com/epoko77-ai/im-not-ai.git",
                    "branch": "main",
                    "last_seen_head": None,
                },
            ],
        }
    return json.loads(path.read_text(encoding="utf-8"))


def remote_head(url: str, branch: str) -> str:
    output = run(["git", "ls-remote", url, f"refs/heads/{branch}"])
    if not output:
        raise RuntimeError(f"No remote head found for {url} refs/heads/{branch}")
    return output.split()[0]


def github_compare_url(url: str, old: str | None, new: str) -> str | None:
    if not old:
        return None
    clean_url = url[:-4] if url.endswith(".git") else url
    parsed = urlparse(clean_url)
    if parsed.netloc != "github.com":
        return None
    path = parsed.path.strip("/")
    if not path or "/" not in path:
        return None
    return f"https://github.com/{path}/compare/{old}...{new}"


def append_log(path: Path, changes: list[dict], checked_at: str) -> None:
    if not path.exists():
        path.write_text(
            "# Upstream Updates\n\n"
            "원본 레퍼런스 repo의 변경을 기록하는 파일입니다.\n",
            encoding="utf-8",
        )
    lines = ["", f"## {checked_at}", ""]
    for change in changes:
        lines.append(f"- `{change['name']}` 변경 감지")
        lines.append(f"  - 이전 head: `{change['old'] or 'none'}`")
        lines.append(f"  - 현재 head: `{change['new']}`")
        if change.get("compare_url"):
            lines.append(f"  - 비교 링크: {change['compare_url']}")
        lines.append("  - 자동 반영: upstream head, compare 링크, 업데이트 기록")
        lines.append("  - 검토 필요: `writing-korean` 지침에 새 규칙을 채택할지 판단")
    path.write_text(path.read_text(encoding="utf-8").rstrip() + "\n" + "\n".join(lines) + "\n", encoding="utf-8")


def dirty_paths() -> list[str]:
    output = run(["git", "status", "--porcelain"])
    return [line[3:] for line in output.splitlines() if line.strip()]


def validate(state_path: Path) -> None:
    subprocess.run([sys.executable, "-m", "json.tool", str(state_path)], check=True, stdout=subprocess.DEVNULL)
    quick_validate = Path("/Users/seongqkim/.codex/skills/.system/skill-creator/scripts/quick_validate.py")
    if quick_validate.exists():
        for skill in [
            "skills/writing-korean",
            "skills/writing-korean-report",
            "skills/writing-korean-doc",
            "skills/writing-korean-redo",
        ]:
            subprocess.run([sys.executable, str(quick_validate), str(ROOT / skill)], check=True)
    subprocess.run(["git", "diff", "--check"], cwd=str(ROOT), check=True)


def validate_push_target() -> None:
    branch = run(["git", "branch", "--show-current"])
    if branch != "main":
        raise RuntimeError(f"Refusing to push from {branch or 'detached HEAD'}, expected main")
    origin = run(["git", "remote", "get-url", "origin"])
    if origin != EXPECTED_ORIGIN:
        raise RuntimeError(f"Refusing to push to unexpected origin: {origin}")
    push_urls = run(["git", "remote", "get-url", "--push", "--all", "origin"]).splitlines()
    if push_urls != [EXPECTED_ORIGIN]:
        raise RuntimeError(f"Refusing to push to unexpected URL(s): {', '.join(push_urls) or 'none'}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Track upstream reference repos for writing-korean.")
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE)
    parser.add_argument("--log", type=Path, default=DEFAULT_LOG)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--commit", action="store_true")
    parser.add_argument("--push", action="store_true")
    args = parser.parse_args()

    if args.commit and dirty_paths():
        raise SystemExit("Working tree is dirty. Commit or stash local changes before automated upstream sync.")

    state = load_state(args.state)
    checked_at = now_iso()
    changes: list[dict] = []

    for repo in state.get("repos", []):
        branch = repo.get("branch", "main")
        new_head = remote_head(repo["url"], branch)
        old_head = repo.get("last_seen_head")
        compare_url = github_compare_url(repo["url"], old_head, new_head)
        repo["last_reviewed_at"] = checked_at
        repo["last_compare_url"] = compare_url
        if old_head != new_head:
            changes.append(
                {
                    "name": repo["name"],
                    "old": old_head,
                    "new": new_head,
                    "compare_url": compare_url,
                }
            )
            repo["last_seen_head"] = new_head

    state["tracked_at"] = checked_at

    if not changes:
        print("원본 변경 없음.")
        return 0

    if args.dry_run:
        for change in changes:
            print(f"{change['name']}: {change['old']} -> {change['new']}")
        return 0

    args.state.parent.mkdir(parents=True, exist_ok=True)
    args.state.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    append_log(args.log, changes, checked_at)
    validate(args.state)

    if args.commit:
        subprocess.run(["git", "add", str(args.state.relative_to(ROOT)), str(args.log.relative_to(ROOT))], cwd=str(ROOT), check=True)
        subprocess.run(["git", "diff", "--cached", "--check"], cwd=str(ROOT), check=True)
        subprocess.run(["git", "commit", "-m", "Update upstream tracking"], cwd=str(ROOT), check=True)
        if args.push:
            validate_push_target()
            subprocess.run(
                ["git", "-c", "credential.helper=!gh auth git-credential", "push", "origin", "main"],
                cwd=str(ROOT),
                check=True,
            )

    for change in changes:
        print(f"기록 완료 {change['name']}: {change['old']} -> {change['new']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
