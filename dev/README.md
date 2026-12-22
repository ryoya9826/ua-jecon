# 開発用ファイル

`dev/` には、ua-jecon の開発に使うファイルを置きます。CTAN に登録するパッケージには含めません。

## 回帰テスト（`dev/test/`）

これまでに不具合の原因になった書き方を集めた bib で `ua-jecon.bst` を動かし、出力が期待どおりかを確かめます。

### 実行のしかた

リポジトリのどこからでも実行できます。

```bash
python3 dev/test/run_tests.py
```

uplatex と lualatex で文書も組む場合は、`--latex` を付けます。

```bash
python3 dev/test/run_tests.py --latex
```

失敗がなければ、最後に「失敗 0 件」と表示され、終了コードは 0 になります。

### 必要なもの

- Python 3.8 以上（標準ライブラリだけを使います）
- upBibTeX
- `--latex` を付ける場合は uplatex、dvipdfmx、lualatex。PDF のテキストの確認には pdftotext（Poppler）も使います（なければ省略）

### 確かめること

1. upBibTeX がエラーなしで終わること
2. `expectations.py` に書いた、エントリーごとの期待を満たすこと
3. 圧縮ラベルに重複がないこと（`expectations.py` の `DUP_ALLOWED` に書いた、意図した重複を除く）。`BLG_HAS` に書いた警告が .blg に出ること
4. 出力が基準の .bbl（`expected/*.bbl`）と一致すること
5. `--latex` のとき、文書がエラーなく組め、未定義の引用がないこと

### ファイル

| ファイル | 内容 |
|---|---|
| `pitfalls.bib` | 不具合の原因になった書き方を集めた bib（92件） |
| `labels.bib` | 圧縮ラベルの文字の取り出しを確かめる bib（39件） |
| `collisions.bib` | 接尾辞が `z` を超えるときと、ラベルが重なるときの警告を確かめる bib（31件） |
| `pitfalls.tex` | 実際に使っている文書と同じ構成のテスト用文書 |
| `acite.tex`、`acite.bib` | `\let\cite\acite` としたときの挙動を確かめる文書（柱、hyperref、babel の french、後ろの `*`） |
| `expectations.py` | エントリーごとに期待する出力 |
| `run_tests.py` | テストを実行するスクリプト |
| `expected/*.bbl` | 基準の出力 |

bib の著者名と題名はすべて架空のものです。実在の文献から、問題になった書き方だけを取り出しています。

### 出力を意図して変えたとき

bst を直して出力が変わると、基準の .bbl との比較が失敗します。差分を確かめて意図どおりであれば、基準を作り直します。

```bash
python3 dev/test/run_tests.py --update
```

基準の .bbl の差分も、bst の変更と同じコミットに含めてください。新しい不具合を直すときは、`pitfalls.bib` にその書き方を足し、`expectations.py` に期待を書きます。

修正前の bst と比べたいときは、`--bst` で bst を指定します。

```bash
git show master:ua-jecon.bst > /tmp/old.bst
python3 dev/test/run_tests.py --bst /tmp/old.bst
```

### 対応する Issue

| 区分（`pitfalls.bib` の見出し） | Issue |
|---|---|
| アクセント付き文字のラベル | #5 |
| 空白を含むアクセントの書き方（`{\c C}`、`labels.bib` の e1〜e3） | #26 |
| 接尾辞が `z` を超える・ラベルの重なりの警告（`collisions.bib`） | #30 |
| UTF-8 の右引用符で書いたアポストロフィの並び順（`labels.bib` の f1〜f3） | #32 |
| MR 番号（`mrnumber`） | #33 |
| 複合姓・von 部・others | #9 |
| series・volume・number | #11 |
| 略語のピリオドの後のカンマ | #12 |
| pages | #13 |
| booktitle の後ろ | #14 |
| year がない | #15 |
| month | #16 |
| note と DOI・URL の順 | #17 |
| 圧縮ラベルの衝突 | #18 |
| 本家 jecon 6.3〜6.6 からの取り込み | #19 |
| 区切りの組み合わせ（ピリオドで終わるフィールドの後ろ） | #12、#17 |
| uplatex で余計な「Ω」の行が出る（`--latex` で確認） | #24 |

`FORBIDDEN`（`expectations.py`）では、本家 jecon 6.6 で起きる不具合（series が二重に出るなど）がないことも確かめています。

### PDF のテキストの確認

`--latex` のとき、`pdftotext` があれば PDF のテキストも確かめます。uplatex で、natbib のラベルが UTF-8 のアクセント付き文字（`Å`、`Ç`、`Ł` など）で始まる項目の前に「ΩÅstrup」のような余計な行が出ていないかを見ます（#24）。

uplatex では、UTF-8 の `Ł` が PDF のテキストでは `L` として取り出されます。見た目は正しく `Ł` なので、不具合ではありません。

## 設計メモ

- [複合姓の圧縮ラベルの規則](compound-surname-labels.md): alpha.bst・amsrefs との違いと、BibTeX の作者への問い合わせの記録
