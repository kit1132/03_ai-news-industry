#!/usr/bin/env python3
"""更新タグ検査の単体テスト。本番スクリプトは読み込むだけ。"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parent / "check-update-tags.py"
spec = importlib.util.spec_from_file_location("check_update_tags", SCRIPT)
if spec is None or spec.loader is None:
    sys.stderr.write("検査スクリプトを読み込めない\n")
    sys.exit(1)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

FAILURES: list[str] = []
TAGS = [
    "廃止",
    "破壊的変更",
    "セキュリティ",
    "料金",
    "新機能",
    "仕様",
    "予定",
    "動向",
    "版更新",
    "据え置き",
    "観測",
]
DIGEST = "digests/2026/12/ai-news-2026-12-03.md"
RENAMED = "digests/2026/12/ai-news-2026-12-04.md"
EM = "\u2014"
FULLWIDTH_ONE = "\uff11"


def expect(name: str, ok: bool, detail: str = "") -> None:
    if ok:
        print(f"合格: {name}")
        return
    FAILURES.append(name)
    line = f"不合格: {name}"
    if detail:
        line = f"{line}\n{detail}"
    print(line, file=sys.stderr)


def lists(actual, expected) -> str:
    return f"actual={actual!r}\nexpected={expected!r}"


def quiet(fn):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn()


def invoke_hook(raw: str, files: list[str] | None = None):
    stdout, stderr = io.StringIO(), io.StringIO()
    with contextlib.ExitStack() as stack:
        stack.enter_context(patch.object(sys, "stdin", io.StringIO(raw)))
        stack.enter_context(patch.object(sys, "stdout", stdout))
        stack.enter_context(patch.object(sys, "stderr", stderr))
        if files is not None:
            stack.enter_context(patch.object(mod, "git_lines", return_value=files))
        code = mod.run_hook()
    return code, stdout.getvalue(), stderr.getvalue()


def test_characters() -> None:
    expect("ダッシュは U+2014", EM == "—" and ord(EM) == 0x2014)
    expect("１は U+FF11", FULLWIDTH_ONE == "１" and ord(FULLWIDTH_ONE) == 0xFF11)


def test_tags() -> None:
    missed = [tag for tag in TAGS if mod.tag_error(tag) is not None]
    expect("11語はどれも通る", len(TAGS) == 11 and not missed, repr(missed))
    expect("料金+破壊的変更は通る", mod.tag_error("料金+破壊的変更") is None)
    expect("破壊的変更+新機能は通る", mod.tag_error("破壊的変更+新機能") is None)
    expect("料金+新機能は通る", mod.tag_error("料金+新機能") is None)
    expect(
        "新機能+破壊的変更は副が優先順で下",
        mod.tag_error("新機能+破壊的変更") == "副は主より優先順が下",
        repr(mod.tag_error("新機能+破壊的変更")),
    )
    expect(
        "新機能+新機能は副が優先順で下",
        mod.tag_error("新機能+新機能") == "副は主より優先順が下",
        repr(mod.tag_error("新機能+新機能")),
    )
    expect(
        "廃止+新機能+料金は主1語・副1語",
        mod.tag_error("廃止+新機能+料金") == "主は1語、副は1語まで",
        repr(mod.tag_error("廃止+新機能+料金")),
    )
    expect("未知は11語以外", mod.tag_error("未知") == "11語以外", repr(mod.tag_error("未知")))
    expect("新機能+は11語以外", mod.tag_error("新機能+") == "11語以外", repr(mod.tag_error("新機能+")))


def digest_ok_text() -> str:
    return "\n".join(
        [
            "## 今日のハイライト",
            "",
            f"### 1. [新機能] タイトル {EM} 含意",
            f"### 2. [料金+新機能] もう一つ {EM} 含意",
            "",
            "## 本文",
            "- [破壊的変更+新機能] 見出し",
            "- [版更新] 見出し",
            "- [据え置き] 見出し",
            "- [観測] 見出し",
            "  - 子行の [未知] は見ない",
            "- （ハイライト1参照）",
            "- （ハイライト参照）",
            f"- （ハイライト{FULLWIDTH_ONE}参照）",
            "- https://example.com/only",
            "- 直近の期限は明日",
            "",
            "## 注目スケジュール",
            "- タグなしの予定",
            "",
            "## 採録を見送った案件",
            "- タグなしの見送り",
            "",
            "## 改善メモ",
            "- タグなしのメモ",
        ]
    )


def test_digest_ok() -> None:
    text = digest_ok_text()
    errors = mod.check_text(text, "digest")
    expect("規約どおりのダイジェストは通る", errors == [], lists(errors, []))
    expect(
        "参照行に全角の１がある",
        f"（ハイライト{FULLWIDTH_ONE}参照）" in text and "（ハイライト1参照）" in text,
    )


def test_digest_bad() -> None:
    lines = [
        "## 今日のハイライト",
        "",
        f"### 1. [新機能+破壊的変更] 逆順 {EM} 含意",
        "### 1. [新機能] ハイフン - 含意",
        "",
        "## 本文",
        "- タグなし",
        "- [未知] 見出し",
        "- [廃止+新機能+料金] 三つ",
        "- https://example.com 注記",
    ]
    expect("壊れたハイライトの区切りは ASCII ハイフン", "\u2014" not in lines[3] and " - " in lines[3])
    expected = [
        "3: [新機能+破壊的変更] 副は主より優先順が下",
        f"4: ハイライトは「### N. [タグ] タイトル {EM} 含意」",
        "7: 項目の行頭に [タグ] が無い",
        "8: [未知] 11語以外",
        "9: [廃止+新機能+料金] 主は1語、副は1語まで",
        "10: 項目の行頭に [タグ] が無い",
    ]
    errors = mod.check_text("\n".join(lines), "digest")
    expect("壊れたダイジェストは行の順で止まる", errors == expected, lists(errors, expected))


def test_daily() -> None:
    lines = [
        "## 今日のハイライト",
        "",
        f"### 1. [新機能] タイトル {EM} 含意",
        "",
        "## その他",
        "- タグなし",
        "",
        "## カテゴリ別まとめ",
        f"- [料金+破壊的変更] **見出し** {EM} 本文",
        "- （ハイライト1参照）",
        "- https://example.com/only",
        "- 直近の期限は明日",
        f"- [新機能] 太字が無い {EM} 本文",
    ]
    expected = [f"13: カテゴリ行は「- [タグ] **見出し** {EM} 本文」"]
    errors = mod.check_text("\n".join(lines), "daily")
    expect("日次は太字の無いカテゴリ行だけを返す", errors == expected, lists(errors, expected))


def test_files() -> None:
    untagged = "## 本文\n- タグなし\n"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        old = root / "ai-news-2026-09-23.md"
        new = root / "ai-news-2026-09-24.md"
        old.write_text(untagged, encoding="utf-8")
        new.write_text(untagged, encoding="utf-8")
        expect("2026-09-23はタグが無くても見ない", mod.check_file(old) == [])
        checked = mod.check_file(new)
        expect(
            "2026-09-24は検査する",
            checked == ["2: 項目の行頭に [タグ] が無い"],
            lists(checked, ["2: 項目の行頭に [タグ] が無い"]),
        )

        daily = root / "ai-news-daily-2026-12-03.md"
        expect("日次の種別", mod.kind_of(daily) == "daily", repr(mod.kind_of(daily)))
        daily.write_text(
            f"## 今日のハイライト\n\n### 1. [新機能] タイトル {EM} 含意\n",
            encoding="utf-8",
        )
        passed = mod.check_file(daily)
        expect("正しい日次ハイライトは通る", passed == [], lists(passed, []))

        missing = root / "ai-news-2026-12-03-missing.md"
        missing_errors = mod.check_file(missing)
        expect(
            "無いファイルを返す",
            missing_errors == [f"ファイルが無い: {missing}"],
            lists(missing_errors, [f"ファイルが無い: {missing}"]),
        )

        expect("引数なしは1", quiet(lambda: mod.main([])) == 1)
        expect("適用前のファイルは0", quiet(lambda: mod.main([str(old)])) == 0)
        bad = root / "ai-news-2026-12-03.md"
        bad.write_text(untagged, encoding="utf-8")
        expect("壊れたファイルは1", quiet(lambda: mod.main([str(bad)])) == 1)

    expect("READMEはニュースではない", mod.is_news_file(Path("README.md")) is False)
    expect("ai-news-2026-12-03はニュース", mod.is_news_file(Path("ai-news-2026-12-03.md")) is True)


def test_hook_targets() -> None:
    with patch.object(mod, "git_lines", return_value=[DIGEST, "README.md"]) as mocked:
        result = mod.hook_targets("git commit -m test")
        expect("commitはダイジェストだけ残す", result == [Path(DIGEST)], repr(result))
        expect(
            "commitはステージしたパスを見る",
            mocked.call_args.args[0] == ["diff", "--cached", "--name-only"],
            repr(mocked.call_args.args[0]),
        )

    with patch.object(mod, "git_lines", side_effect=[[], [DIGEST, "index.html"]]) as mocked:
        result = mod.hook_targets("git push origin HEAD")
        calls = [call.args[0] for call in mocked.call_args_list]
        expect("pushはダイジェストだけ残す", result == [Path(DIGEST)], repr(result))
        expect(
            "pushは空なら HEAD~1 を見る",
            calls
            == [
                ["diff", "--name-only", "origin/main...HEAD"],
                ["diff", "--name-only", "HEAD~1", "HEAD"],
            ],
            repr(calls),
        )

    porcelain = [
        f"M  {DIGEST}",
        f"R  old.md -> {RENAMED}",
        "M  README.md",
    ]
    expect(
        "porcelain はステータス2文字のあとに空白",
        all(line.startswith(("M  ", "R  ")) for line in porcelain),
    )
    with patch.object(mod, "git_lines", return_value=porcelain) as mocked:
        result = mod.hook_targets("git commit --all")
        expect(
            "commit --allは改名先を含めてダイジェストだけ残す",
            result == [Path(DIGEST), Path(RENAMED)],
            repr(result),
        )
        expect(
            "commit --allは porcelain を見る",
            mocked.call_args.args[0] == ["status", "--porcelain"],
            repr(mocked.call_args.args[0]),
        )


def test_ci_targets() -> None:
    zeros = "0" * 40
    with patch.object(mod, "git_lines", return_value=[DIGEST, "README.md"]) as mocked:
        result = mod.ci_targets(zeros)
        args = [call.args[0] for call in mocked.call_args_list]
        expect(
            "0が40個なら HEAD~1",
            args == [["diff", "--name-only", "HEAD~1", "HEAD"]],
            repr(args),
        )
        expect("0が40個でもダイジェストだけ残す", result == [Path(DIGEST)], repr(result))

    with patch.object(mod, "git_lines", return_value=[DIGEST, "index.html"]) as mocked:
        result = mod.ci_targets("abc123")
        args = [call.args[0] for call in mocked.call_args_list]
        expect(
            "shaはそのままsinceに使う",
            args == [["diff", "--name-only", "abc123", "HEAD"]],
            repr(args),
        )
        expect("shaの結果はダイジェストだけ", result == [Path(DIGEST)], repr(result))


def test_run_hook() -> None:
    code, out, err = invoke_hook("")
    expect("空の標準入力は0", code == 0, repr(code))
    expect("空の標準入力は標準出力が空", out == "", repr(out))

    code, out, err = invoke_hook("not-json")
    expect("JSONでない入力は0", code == 0, repr(code))
    expect("JSONでない入力は標準出力が空", out == "", repr(out))

    code, out, err = invoke_hook(json.dumps({"tool_input": {"cmd": "ls"}}))
    expect("lsは0", code == 0, repr(code))
    expect("lsは標準出力が空", out == "", repr(out))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        good = root / "ai-news-2026-12-03.md"
        good.write_text(
            f"## 今日のハイライト\n\n### 1. [新機能] タイトル {EM} 含意\n",
            encoding="utf-8",
        )
        payload = json.dumps({"tool_input": {"cmd": "git commit -m test"}})
        code, out, err = invoke_hook(payload, [str(good)])
        expect("正しいファイルのフックは0", code == 0, f"code={code} stderr={err!r}")
        expect("正しいファイルのフックは標準出力が空", out == "", repr(out))
        expect("正しいファイルのフックは標準エラーに合格", ": 合格" in err, repr(err))

        bad = root / "ai-news-2026-12-04.md"
        bad.write_text("## 本文\n- タグなし\n", encoding="utf-8")
        code, out, err = invoke_hook(payload, [str(bad)])
        expect("壊れたファイルのフックは2", code == 2, f"code={code} stderr={err!r}")
        expect("壊れたファイルのフックは標準出力が空", out == "", repr(out))
        expect(
            "壊れたファイルのフックは不一致で止める",
            "不一致のままコミット・push しない" in err,
            repr(err),
        )


def main() -> int:
    test_characters()
    test_tags()
    test_digest_ok()
    test_digest_bad()
    test_daily()
    test_files()
    test_hook_targets()
    test_ci_targets()
    test_run_hook()
    if FAILURES:
        print(f"不合格 {len(FAILURES)}", file=sys.stderr)
        return 1
    print("合格")
    return 0


if __name__ == "__main__":
    sys.exit(main())
