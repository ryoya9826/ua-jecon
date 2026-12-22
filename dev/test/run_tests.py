#!/usr/bin/env python3
"""ua-jecon.bst の回帰テストを実行する。

使い方（リポジトリのどこから実行してもよい）:
    python3 dev/test/run_tests.py            # .bbl のテストだけを実行する
    python3 dev/test/run_tests.py --latex    # uplatex と lualatex で文書も組む
    python3 dev/test/run_tests.py --update   # 基準の .bbl（expected/）を作り直す
    python3 dev/test/run_tests.py --bst PATH # 別の bst でテストする（修正前の版との比較など）

確かめること:
    1. upBibTeX がエラーなしで終わること
    2. expectations.py に書いた、エントリーごとの期待を満たすこと
    3. 圧縮ラベルに重複がないこと（DUP_ALLOWED に書いたものを除く）。BLG_HAS に書いた警告が出ること
    4. 出力が基準の .bbl（expected/*.bbl）と一致すること
    5. （--latex のとき）文書がエラーなく組め、未定義の引用がないこと。
       pdftotext があれば、PDF のテキストに余計な文字列が出ていないこと

必要なもの: Python 3.8 以上、upbibtex。--latex では uplatex・dvipdfmx・lualatex。
"""
import argparse
import concurrent.futures
import difflib
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import expectations  # noqa: E402

SUITES = ["pitfalls", "labels", "collisions"]

# 版ごとに変わる行は基準との比較から外す
VOLATILE = re.compile(r"^%  (This bbl file is created by|\(a derived work of)")


class Result:
    """テスト結果を集める。"""

    def __init__(self):
        self.failures = []
        self.passed = 0

    def check(self, ok, message):
        if ok:
            self.passed += 1
        else:
            self.failures.append(message)


def run_bibtex(bst, suite, workdir):
    """suite の bib を bst で処理し、.bbl の内容と .blg の内容を返す。"""
    shutil.copy(bst, workdir / "st.bst")
    (workdir / f"{suite}.aux").write_text(
        "\\citation{*}\n\\bibdata{%s}\n\\bibstyle{st}\n" % (HERE / suite).as_posix(),
        encoding="utf-8",
    )
    proc = subprocess.run(["upbibtex", suite], cwd=workdir, capture_output=True)
    bbl = (workdir / f"{suite}.bbl").read_text(encoding="utf-8") if (workdir / f"{suite}.bbl").exists() else ""
    blg = (workdir / f"{suite}.blg").read_text(encoding="utf-8", errors="replace")
    return proc.returncode, bbl, blg


def split_entries(bbl):
    """.bbl をエントリーごとに分け、{キー: 1行に詰めた本文} を返す。"""
    entries = {}
    for chunk in re.split(r"(?=\\harvarditem)", bbl)[1:]:
        m = re.match(r"\\harvarditem(?:\[[^\]]*\])?\{.*?\}\{[^}]*\}\{([^}]*)\}", chunk, re.S)
        if m:
            entries[m.group(1)] = re.sub(r"\s+", " ", chunk.replace("\\end{thebibliography}", "")).strip()
    return entries


def amsrefs_label(text):
    m = re.search(r"\\amsrefregist\{[^}]*\}\{(.*?)\}\}%", text)
    return m.group(1) if m else None


def normalize(bbl):
    return "".join(line for line in bbl.splitlines(keepends=True) if not VOLATILE.match(line))


def check_suite(suite, bbl, blg, code, res):
    entries = split_entries(bbl)
    res.check(code == 0, f"[{suite}] upbibtex の終了コードが {code}")
    errors = [l for l in blg.splitlines() if "error message" in l or l.startswith("I'm skipping")]
    res.check(not errors, f"[{suite}] .blg にエラー: {errors}")

    exp = expectations.ENTRIES.get(suite, {})
    missing = sorted(set(exp) - set(entries))
    res.check(not missing, f"[{suite}] 出力にないエントリー: {missing}")

    for key, rule in exp.items():
        text = entries.get(key, "")
        for s in rule.get("has", []):
            res.check(s in text, f"[{suite}] {key}: 「{s}」が含まれない\n      出力: {text[-300:]}")
        for s in rule.get("not", []):
            res.check(s not in text, f"[{suite}] {key}: 「{s}」が含まれている\n      出力: {text[-300:]}")
        if "label" in rule:
            got = amsrefs_label(text)
            res.check(got == rule["label"], f"[{suite}] {key}: 圧縮ラベルが {got}（期待は {rule['label']}）")

    for key, text in entries.items():
        for s in expectations.FORBIDDEN:
            res.check(s not in text, f"[{suite}] {key}: 全体で禁止している「{s}」が含まれている")

    labels = [amsrefs_label(t) for t in entries.values()]
    allowed = expectations.DUP_ALLOWED.get(suite, [])
    dup = sorted({l for l in labels if l and labels.count(l) > 1 and l not in allowed})
    res.check(not dup, f"[{suite}] 圧縮ラベルが重複: {dup}")

    for s in expectations.BLG_HAS.get(suite, []):
        res.check(s in blg, f"[{suite}] .blg に「{s}」が出ていない")

    order = expectations.ORDER.get(suite, [])
    keys = list(entries)
    pos = [keys.index(k) for k in order if k in keys]
    res.check(pos == sorted(pos), f"[{suite}] 並び順が期待と違う: {order}")


def compare_snapshot(suite, bbl, res, update):
    path = HERE / "expected" / f"{suite}.bbl"
    if update:
        path.write_text(normalize(bbl), encoding="utf-8")
        print(f"  基準を更新: {path.relative_to(ROOT)}")
        return
    if not path.exists():
        res.check(False, f"[{suite}] 基準 {path.relative_to(ROOT)} がない（--update で作る）")
        return
    want, got = path.read_text(encoding="utf-8"), normalize(bbl)
    diff = list(difflib.unified_diff(want.splitlines(), got.splitlines(), "expected", "actual", lineterm="", n=1))
    res.check(not diff, f"[{suite}] 基準の .bbl と違う:\n" + "\n".join(diff[:60]))


def check_pdf_text(engine, pdf, res):
    """PDF のテキストに余計な文字列がないかを確かめる（pdftotext があるときだけ）。"""
    if shutil.which("pdftotext") is None or not pdf.exists():
        print(f"  {engine}: pdftotext がないので PDF のテキストの確認を省略")
        return
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True).stdout.decode("utf-8", "replace")
    for s in expectations.FORBIDDEN_PDF:
        bad = [line for line in text.splitlines() if s in line]
        res.check(not bad, f"[latex:{engine}] PDF に「{s}」が出ている: {bad[:5]}")


def run_latex(bst, res):
    """uplatex と lualatex で pitfalls.tex と acite.tex を並行して組む。"""
    jobs = []
    for engine in ["uplatex", "lualatex"]:
        if shutil.which(engine) is None:
            print(f"  {engine} がないので省略")
            continue
        jobs += [(engine, doc) for doc in ["pitfalls", "acite"]]
    with concurrent.futures.ThreadPoolExecutor() as pool:
        for lines in pool.map(lambda job: build_latex(bst, *job, res), jobs):
            print(lines)


def build_latex(bst, engine, doc, res):
    """1つの文書を組み、結果を1行で返す。"""
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        for f in [f"{doc}.tex", "acite.bib", "pitfalls.bib", "labels.bib", "collisions.bib"]:
            shutil.copy(HERE / f, d / f)
        shutil.copy(bst, d / "ua-jecon.bst")
        shutil.copy(ROOT / "ua-jecon.sty", d / "ua-jecon.sty")
        steps = [[engine, "-interaction=nonstopmode", "-halt-on-error", doc], ["upbibtex", doc]]
        steps += [steps[0], steps[0]]
        if engine == "uplatex":
            steps.append(["dvipdfmx", "-q", doc])
        codes = [subprocess.run(s, cwd=d, capture_output=True).returncode for s in steps]
        log = (d / f"{doc}.log").read_text(encoding="utf-8", errors="replace")
        name = f"latex:{engine}:{doc}"
        res.check(all(c == 0 for c in codes), f"[{name}] 終了コード {codes}")
        undefined = re.findall(r"(?:Citation|Reference|ua-jecon).*undefined.*", log)
        res.check(not undefined, f"[{name}] 未定義: {undefined[:5]}")
        res.check((d / f"{doc}.pdf").exists(), f"[{name}] PDF ができない")
        check_pdf_text(engine, d / f"{doc}.pdf", res)
        return f"  {engine} {doc}: 終了コード {codes}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bst", default=str(ROOT / "ua-jecon.bst"), help="テストする bst（既定はリポジトリの ua-jecon.bst）")
    ap.add_argument("--update", action="store_true", help="基準の .bbl を作り直す")
    ap.add_argument("--latex", action="store_true", help="uplatex と lualatex で文書も組む")
    args = ap.parse_args()
    bst = pathlib.Path(args.bst).resolve()
    res = Result()
    print(f"bst: {bst}")
    with tempfile.TemporaryDirectory() as d:
        for suite in SUITES:
            code, bbl, blg = run_bibtex(bst, suite, pathlib.Path(d))
            check_suite(suite, bbl, blg, code, res)
            compare_snapshot(suite, bbl, res, args.update)
            print(f"  {suite}: {len(split_entries(bbl))} 件")
    if args.latex:
        run_latex(bst, res)
    for f in res.failures:
        print("NG " + f)
    print(f"\n成功 {res.passed} 件、失敗 {len(res.failures)} 件")
    return 1 if res.failures else 0


if __name__ == "__main__":
    sys.exit(main())
