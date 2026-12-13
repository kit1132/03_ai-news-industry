"""更新タグ検査の単体テスト。

実行: python3 -m unittest discover -s tests -v

固定しているのは検査スクリプトの判定だけ。タグの語が記事の内容と合うかは見ない。
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import unittest
from unittest import mock
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check-update-tags.py"


def load_checker():
    spec = importlib.util.spec_from_file_location("check_update_tags", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tags = load_checker()


def line_no(text: str, fragment: str) -> int:
    for number, line in enumerate(text.splitlines(), 1):
        if fragment in line:
            return number
    raise AssertionError(fragment)


class TagErrorTest(unittest.TestCase):
    def test_vocabulary_and_order(self):
        cases = [
            ("新機能", None),
            ("料金+破壊的変更", None),
            ("破壊的変更+料金", None),
            ("新機能+仕様", None),
            ("仕様+新機能", "副は主より優先順が下"),
            ("廃止+廃止", "副は主より優先順が下"),
            ("速報", "11語以外"),
            ("新機能+仕様+動向", "主は1語、副は1語まで"),
            ("新機能++仕様", "主は1語、副は1語まで"),
            ("", "11語以外"),
        ]
        for token, expected in cases:
            with self.subTest(token=token):
                self.assertEqual(tags.tag_error(token), expected)


class CheckTextTest(unittest.TestCase):
    def test_digest_accepts_tags_urls_and_highlight_refs(self):
        text = """# AI News — 2026-12-13

## 今日のハイライト

### 1. [新機能] 例 — 含意

## 分野

- [新機能] 本文
- [料金+破壊的変更] 従量の既定オン
- https://example.com/source
- [不明] 詳細は（ハイライト1参照）
- [不明] 詳細は（ハイライト１参照）
- [不明] 詳細はハイライト参照
- 直近の期限: 12/20

## 注目スケジュール

- タグ無しの予定
- [存在しない] ここは見ない
"""
        self.assertEqual(tags.check_text(text, "digest"), [])

    def test_digest_rejects_bad_shape_and_order(self):
        text = """## 今日のハイライト

### 1. [新機能] ダッシュが無い

## 分野

- タグ無し
- [仕様+新機能] 副の方が優先される
"""
        errors = tags.check_text(text, "digest")
        self.assertIn(
            f"{line_no(text, 'ダッシュが無い')}: ハイライトは「### N. [タグ] タイトル — 含意」",
            errors,
        )
        self.assertIn(
            f"{line_no(text, 'タグ無し')}: 項目の行頭に [タグ] が無い",
            errors,
        )
        self.assertIn(
            f"{line_no(text, '副の方が優先')}: [仕様+新機能] 副は主より優先順が下",
            errors,
        )

    def test_daily_checks_only_highlights_and_category_lines(self):
        text = """## 今日のハイライト

### 1. [廃止] モデルが止まる — 移行が必要

## カテゴリ別まとめ

- [新機能] **見出し** — 本文
- [新機能] 見出しが太字でない

## メモ

- タグが無くても日次のこの節は見ない
"""
        errors = tags.check_text(text, "daily")
        self.assertEqual(
            errors,
            [f"{line_no(text, '見出しが太字でない')}: カテゴリ行は「- [タグ] **見出し** — 本文」"],
        )


class CheckFileTest(unittest.TestCase):
    def test_rollout_ignores_files_before_2026_09_24(self):
        with TemporaryDirectory() as tmp:
            early = Path(tmp) / "ai-news-2026-09-23.md"
            first = Path(tmp) / "ai-news-2026-09-24.md"
            body = "## 分野\n\n- タグ無し\n"
            early.write_text(body, encoding="utf-8")
            first.write_text(body, encoding="utf-8")
            self.assertEqual(tags.check_file(early), [])
            self.assertTrue(tags.check_file(first))

    def test_missing_file_after_rollout_is_an_error(self):
        missing = Path("/tmp/ai-news-does-not-exist-2026-12-13.md")
        self.assertEqual(tags.check_file(missing), [f"ファイルが無い: {missing}"])

    def test_news_paths_keep_only_digest_names(self):
        kept = tags.news_paths(
            [
                "digests/2026/12/ai-news-2026-12-13.md",
                "daily/ai-news-daily-2026-12-13.md",
                "README.md",
                "scripts/check-update-tags.py",
            ]
        )
        self.assertEqual(
            [path.name for path in kept],
            ["ai-news-2026-12-13.md", "ai-news-daily-2026-12-13.md"],
        )


class HookTest(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.good = Path(self.tmp.name) / "ai-news-2026-12-13.md"
        self.good.write_text("## 分野\n\n- [新機能] 本文\n", encoding="utf-8")
        self.bad = Path(self.tmp.name) / "ai-news-2026-12-14.md"
        self.bad.write_text("## 分野\n\n- タグ無し\n", encoding="utf-8")

    def run_hook(self, payload, git_lines):
        stdout, stderr = io.StringIO(), io.StringIO()
        raw = payload if isinstance(payload, str) else json.dumps(payload)
        with mock.patch.object(tags, "git_lines", git_lines):
            with mock.patch.object(tags.sys, "stdin", io.StringIO(raw)):
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    code = tags.run_hook()
        return code, stdout.getvalue(), stderr.getvalue()

    def test_ignores_empty_invalid_and_non_git_commands(self):
        for payload in ("", "not-json", {"tool_input": {"command": "ls"}}):
            with self.subTest(payload=payload):
                code, stdout, stderr = self.run_hook(payload, lambda args: [])
                self.assertEqual(code, 0)
                self.assertEqual(stdout, "")
                self.assertEqual(stderr, "")

    def test_commit_of_bad_digest_exits_2(self):
        code, stdout, stderr = self.run_hook(
            {"tool_input": {"command": "git commit -m x"}},
            lambda args: [str(self.bad)] if args == ["diff", "--cached", "--name-only"] else [],
        )
        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("更新タグの検査が不合格", stderr)
        self.assertIn("不一致のままコミット・push しない", stderr)

    def test_passing_hook_writes_the_pass_line_to_stderr_only(self):
        code, stdout, stderr = self.run_hook(
            {"tool_input": {"cmd": "git commit -m x"}},
            lambda args: [str(self.good)] if args == ["diff", "--cached", "--name-only"] else [],
        )
        self.assertEqual(code, 0)
        self.assertEqual(stdout, "")
        self.assertIn(f"{self.good}: 合格", stderr)
        self.assertNotIn("不一致のまま", stderr)

    def test_push_falls_back_when_the_remote_diff_is_empty(self):
        seen = []

        def git_lines(args):
            seen.append(args)
            if args == ["diff", "--name-only", "HEAD~1", "HEAD"]:
                return [str(self.good)]
            return []

        code, stdout, _stderr = self.run_hook(
            {"tool_input": {"command": "git push origin HEAD:main"}},
            git_lines,
        )
        self.assertEqual(code, 0)
        self.assertEqual(stdout, "")
        self.assertEqual(seen[0], ["diff", "--name-only", "origin/main...HEAD"])
        self.assertEqual(seen[1], ["diff", "--name-only", "HEAD~1", "HEAD"])

    def test_commit_all_follows_a_rename(self):
        renamed = f"R  digests/old.md -> {self.good}"
        code, stdout, stderr = self.run_hook(
            {"tool_input": {"command": "git commit -a -m x"}},
            lambda args: [renamed] if args == ["status", "--porcelain"] else [],
        )
        self.assertEqual(code, 0)
        self.assertEqual(stdout, "")
        self.assertIn(f"{self.good}: 合格", stderr)


class CiAndCliTest(unittest.TestCase):
    def test_all_zero_since_compares_with_the_parent(self):
        seen = []

        def git_lines(args):
            seen.append(args)
            return []

        with mock.patch.object(tags, "git_lines", git_lines):
            self.assertEqual(tags.ci_targets("0000000"), [])
            self.assertEqual(tags.ci_targets(""), [])
            self.assertEqual(tags.ci_targets("abc123"), [])
        self.assertEqual(seen[0], ["diff", "--name-only", "HEAD~1", "HEAD"])
        self.assertEqual(seen[1], ["diff", "--name-only", "HEAD~1", "HEAD"])
        self.assertEqual(seen[2], ["diff", "--name-only", "abc123", "HEAD"])

    def test_cli_reports_a_file_and_requires_a_path(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "ai-news-2026-12-13.md"
            path.write_text("## 分野\n\n- [新機能] 本文\n", encoding="utf-8")
            stdout, stderr = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = tags.main([str(path)])
            self.assertEqual(code, 0)
            self.assertIn("合格", stdout.getvalue())
            self.assertEqual(stderr.getvalue(), "")

        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = tags.main([])
        self.assertEqual(code, 1)
        self.assertIn("ファイルを指定する", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
