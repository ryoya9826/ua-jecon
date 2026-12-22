# ua-jecon [![CTAN](https://img.shields.io/badge/CTAN-ua--jecon-blue.svg?style=flat-square)](https://ctan.org/pkg/ua-jecon)

An extended BibTeX style for economics (`ua-jecon.bst`) and its wrapper package (`ua-jecon.sty`).

- Author / Maintainer: Ryoya Ando — <https://ryoya9826.github.io/>
- Version: 0.9.0 (2026-12-22)
- License: LaTeX Project Public License (LPPL), version 1.3c or later
- CTAN: <https://ctan.org/pkg/ua-jecon>
- Repository: <https://github.com/ryoya9826/ua-jecon>

## Description (English)

`ua-jecon.bst` is a derived work of `jecon.bst` (v6.2.1) by Shiro Takeda
(<https://github.com/ShiroTakeda/jecon-bst>), a BibTeX style for economics
that handles both Japanese and English references. It adds:

- new fields `arxiv`, `etranslator` and `label`;
- the field `mrnumber` (MathSciNet MR number, as in the AMS styles), printed as a link;
- the fields `sortname` and `langid` (shared with biblatex) and other fixes
  taken from later versions of `jecon.bst` (up to v6.6);
- automatic `a`, `b`, ... suffixes for entries with the same author(s) and year;
- amsrefs-like compressed labels (e.g. `[And26]`) written to the `.aux` file.

`ua-jecon.sty` loads `natbib`, selects `\bibliographystyle{ua-jecon}` and
defines `\acite{key}` (and `\acite{key}*{note}`), which prints the compressed
label. Do not call `\bibliographystyle` again in your document.

The name stands for upBibTeX + amsrefs: the first version was an adaptation
of `jecon.bst` for upBibTeX ("u"), and the "a" was added together with the
amsrefs-like labels.

Requirements: upLaTeX + upBibTeX, or LuaLaTeX with upBibTeX (for Japanese entries).
The documentation (`ua-jecon-doc.pdf`) is written in Japanese.

### Files

| File | Description |
| --- | --- |
| `ua-jecon.sty` | Wrapper package |
| `ua-jecon.bst` | BibTeX style |
| `ua-jecon-doc.tex`, `ua-jecon-doc.pdf` | Documentation (Japanese) and its source |
| `ua-jecon-example.bib` | Sample database used by the documentation |
| `README.md` | This file |
| `LICENSE` | License notice (LPPL 1.3c or later) |

To rebuild the documentation:

```
uplatex ua-jecon-doc
upbibtex ua-jecon-doc
uplatex ua-jecon-doc
uplatex ua-jecon-doc
dvipdfmx ua-jecon-doc
```

### License

This material is subject to the LaTeX Project Public License, version 1.3c
or later (see `LICENSE`). The work has the LPPL maintenance status `maintained`; the Current
Maintainer is Ryoya Ando. As required by the LPPL, `ua-jecon.bst` is renamed
from `jecon.bst` and its changes are listed in the file header.
The unmodified original is available at
<https://github.com/ShiroTakeda/jecon-bst/tree/6.2.1>.
Shiro Takeda does not provide support for `ua-jecon`; please report issues to
<https://github.com/ryoya9826/ua-jecon/issues>, not to the original author.

---

# ua-jecon パッケージ（日本語）

- 作者：Ryoya Ando — <https://ryoya9826.github.io/>
- ライセンス：[LPPL](https://www.latex-project.org/lppl.txt) version 1.3c 以降
- CTAN：<https://ctan.org/pkg/ua-jecon>

`ua-jecon.bst` は，武田史郎氏が作成した経済学用の BibTeX スタイルファイル [`jecon.bst`](https://github.com/ShiroTakeda/jecon-bst)（v6.2.1）に，独自の拡張を加えた派生版です．
`ua-jecon.sty` は，`ua-jecon.bst` を使いやすくするためのパッケージです．

名前の `ua` は upBibTeX と amsrefs に由来します．

- 最初の版は，`jecon.bst` を upBibTeX で使えるようにした改変版でした（`u`）．
- amsrefs 風のラベルに対応したときに，`a` を加えました．

## ベースとなったオリジナル作品

- プロジェクト名：`jecon.bst`（経済学用の BibTeX スタイルファイル）
- 原著作者：武田史郎（Shiro Takeda）
- 配布元：<https://github.com/ShiroTakeda/jecon-bst>
- バージョン：v6.2.1

## 主な特徴・拡張内容

1. ベース：`jecon.bst` v6.2.1
2. 新しいフィールド
   - `arxiv`：arXiv のプレプリントの情報．
   - `etranslator`：翻訳者の情報（英語・日本語など，複数の言語に対応するとき）．
   - `label`：ユーザーが決める引用ラベル．
   - `mrnumber`：MathSciNet の MR 番号．AMS の文献スタイルと同じフィールド名です．`MR1251956` のように，MathSciNet へのリンクを付けて出します．`1251956 (95h:13020)` のような古い形式でも，最初の番号だけを使います．`bst.show.mrnumber` を `#0` にすると出しません．
   - `sortname`：並べ替えに使う読み．`yomi` より優先します（`jecon.bst` 6.4 から取り込み）．
   - `langid`：文献の言語．`language` より優先します．`japanese`・`chinese`・`korean` を日本語などの文献と判定します（`jecon.bst` 6.3 から取り込み）．
3. 同じ著者・同じ年の文献への接尾辞
   - `a`，`b` などの接尾辞（`extra.label`）を自動で付けます．
4. `amsrefs` への対応
   - `amsrefs` パッケージに近い形式の圧縮ラベルを作り，`.aux` ファイルに書き出します．
5. そのほかの設定
   - `bysame = #0`
   - `authorname = #2`
   - `number.index = #1`
   - `unicode = #1`
   - `bst.number.index` や `bibhang` などで，出力のレイアウトを細かく調整．

## 動作条件

| 項目 | 条件 |
| --- | --- |
| ベース | `jecon.bst` v6.2.1 |
| TeX エンジン | upLaTeX + upBibTeX，または LuaLaTeX |
| パッケージ構成 | `ua-jecon.sty` が `natbib` などを自動で読み込みます |

## ライセンス

元の作品である `jecon.bst` と同じく，LaTeX Project Public License（LPPL）version 1.3c 以降が適用されます．

- ライセンスの告知は `LICENSE` にあります．
- 全文は <https://www.latex-project.org/lppl.txt> を参照してください．
- 改変前の `jecon.bst` v6.2.1 は <https://github.com/ShiroTakeda/jecon-bst/tree/6.2.1> から入手できます．

本パッケージは，原作者のサポートの対象ではありません．不具合や要望は，原作者ではなく <https://github.com/ryoya9826/ua-jecon/issues> にお寄せください．

## 使用方法

プリアンブルで `ua-jecon` パッケージを読み込むだけで，次の設定がすべて済みます．

- `natbib` の読み込み
- `\acite` コマンドの定義
- `\bibliographystyle{ua-jecon}` の指定

`\bibliographystyle` を文書の中で改めて指定しないでください．

```latex
\documentclass{article}
% プリアンブルでパッケージを読み込むだけ
\usepackage{ua-jecon}

\begin{document}
Citing a reference in the text: \cite{example_key}, \acite{example_key}.

\bibliography{refs} % あなたの .bib ファイル（サンプルは ua-jecon-example.bib）
\end{document}
```

詳しい仕様や出力例は，`ua-jecon-doc.tex`（とそれを組んだ PDF）をご参照ください．

> [!NOTE]
> `.bib` ファイルの具体的な書き方（日本語の著者名の書き方，特殊なフィールドの使い方など）は，ベースとなった[オリジナルの `jecon.bst` のドキュメント（`jecon-example.pdf` など）](https://github.com/ShiroTakeda/jecon-bst)をご参照ください．

### `note` フィールドの書き方

`note` フィールドの末尾には，文末のピリオドを付けないでください．文献の末尾のピリオドは自動で付きます．

`ua-jecon.bst` は，`Math.` や `15 pp.` のような略語のピリオドと，文末のピリオドを区別できません．そのため，`note` の後ろに DOI や URL が続くと，次のようになります．

- 文末のピリオドを付けた場合：`Translated from the Russian., DOI:`
- 略語で終わる場合：`15 pp., DOI:`（正しい）

## 圧縮ラベル（`\acite`）

本文では，`natbib` の `\cite` に加えて，`amsrefs` 風の圧縮ラベル（例：`[And26]`）を出す `\acite` を使えます．

- `\acite{キー}*{Thm.~1}` または `\acite[Thm.~1]{キー}` のように，追記もできます．
- `\acite{キー1,キー2}` のように，複数の文献をまとめて引用できます（例：`[And26, AHT05]`）．
- 本文の `\cite` をまとめて圧縮ラベルに切り替えたいときは，プリアンブルの `\usepackage{ua-jecon}` より後に `\let\cite\acite` と書きます．
  - `\cite*` は `\cite` と同じ出力になります．
  - `\citet`，`\citep`，`\citeauthor` などは変わりません．
  - `\setcitestyle` による括弧や区切りの指定と，`natbib` の `sort`，`compress` は効きません．文献は書いた順に並びます．
- `hyperref` を読み込むと，圧縮ラベルが文献へのリンクになります．
- 圧縮ラベルは自動で作られ，`.aux` に書き込まれます．ラベルを手で定義する必要はありません．

### ラベルの作り方

著者（または編者）の姓から文字を取り，発行年の下2桁を続けます．

| 著者 | 取る文字 | 例 |
| --- | --- | --- |
| 1人 | 姓の先頭3文字 | `[And26]` |
| 2〜3人 | 各人の姓の先頭1文字 | `[AHT05]` |
| 4人以上 | 先頭3人の頭文字に `+` を続ける | `[ABC+19]` |
| `and others` で終わる | 頭文字に `+` を続ける | `[SD+22]`，和文は `[山田他24]` |

### 姓の扱い

- 文献リストの並べ替えと同じく，`van der` などの von 部を除いた部分を姓とします（`van der Waerden` → `[Wae30]`）．
- 複数の語からなる姓も，1つの姓として扱います（`Angeleri H\"ugel and Herbera and Trlifaj` → `[AHT05]`）．
- 非 ASCII の文字で始まる語は，von 部に含めません．そのため，`Łoś Nowak` も波括弧で囲まずに書けます（`Herbera and Łoś Nowak` → `[HŁ11]`）．
- アクセント付き文字は，どの書き方でも1文字と数えます．
  - UTF-8 で直接書く：`Łoś` → `[Łoś34]`
  - TeX 記法で書く：`G{\"o}del` → `[Göd31]`

### ラベルがぶつかるとき

- 著者が違っても同じラベルになるときは，文献一覧の順に `a`，`b` を付けて区別します（`Bergman 1972` と `Bertin 1972` → `[Ber72a]`，`[Ber72b]`）．
- 同じ著者・同じ年の文献も，このグループに含めて通しで振ります．`Smith 2001` が2件と `Smirnov 2001` が2件なら，`[Smi01a]`〜`[Smi01d]` になります．このため，`\cite` の `2001a` などとは文字が一致しないことがあります．
- `z` の次は `aa`，`ab`，…，`az`，`ba` と2文字で続けます．年に付ける `2001a` なども同じです．
- `label` フィールドで指定したラベルには付けません．指定したラベルがほかのラベルと重なるときは，upBibTeX が `amsrefs label ... is used more than once` と警告します．

---

## 開発者向け：回帰テスト

`dev/test/` に回帰テストがあります．`ua-jecon.bst` を変更したら，次のコマンドで出力が変わっていないことを確かめてください．詳しくは [`dev/README.md`](dev/README.md) をご参照ください．

```bash
python3 dev/test/run_tests.py
```

`dev/` は開発用のディレクトリで，CTAN のパッケージには含めません．

---

## 変更履歴

### 未リリース

- `\acite` で複数の文献をまとめて引用できるように変更．`\acite[補足]{キー}` の書き方にも対応
- `\acite{キー}` の後ろの空白が消える不具合を修正
- `hyperref` を読み込んだとき，`\acite` のラベルを文献へのリンクにするように変更
- 見出しの `\acite` が，大文字にした柱で `[??]` になる不具合を修正（2022年11月以降の LaTeX）
- `\acite{キー} * x` のように，補足ではない `*` が消える不具合を修正（`*` の直後が `{` のときだけ補足とみなす）
- babel の french などで，`:` を含むキーを `\acite` で引用するとエラーになる不具合を修正
- `\acite*` を `\acite` と同じ動作で使えるように変更

### Version 0.9.0（2026-12-22）

- `mrnumber` フィールドを追加し，MathSciNet の MR 番号をリンク付きで出力（DOI・arXiv の後ろ）
- UTF-8 の右引用符で書いた `O’Neill` が，並べ替えで `Ozawa` より後ろに並ぶ不具合を修正（`’`，`‘`，`ʼ` を ASCII の `'` と同じく無視する）
- `incollection` で，volume がないと series と number が出ない不具合を修正
- 題名が `'` で終わるとき，閉じの引用符が ”’ の順に組まれる不具合を修正（’” の順にする）
- 和文の文献で，arXiv の前の区切りを「，」に変更
- DOI のリンク先を `https://doi.org/` に変更

### Version 0.8.0（2026-12-07）

- 本家 `jecon.bst` 6.3〜6.6 の修正を取り込み
  - `sortname`・`langid` フィールド
  - 並べ替えでの月の扱い
  - upBibTeX で名が1文字の和名の判定
  - `\textit{` の直後の余分な空白の削除
  - book の総ページ数を出さない
- 出力の不具合を修正
  - series と number だけの本で `in ,` と出る
  - 略語のピリオドの後のカンマが消える（`Progr. Math., pp.`）
  - 語で始まる pages に `p.` が付く（`Art. 18`）
  - 書名の後ろに余分な `~` が入る
  - year が空のとき，著者名と題名がくっつく
  - 数字の month がそのまま出る（`10` → `October`），`jun` が `Jun` になる
  - note が DOI の後ろに出る
- 著者違いでぶつかる圧縮ラベルに `a`，`b` を付けて区別（`Bergman 1972` と `Bertin 1972` → `[Ber72a]`，`[Ber72b]`）
- upLaTeX で，UTF-8 のアクセント付き文字で始まる項目の前に「ΩÅstrup」のような余計な行が出る，natbib 由来の不具合を修正（`ua-jecon.sty` で `\harvarditem` を定義し直す）
- `{\c C}etin` のように空白を含むアクセントの書き方で，圧縮ラベルが壊れて文書が組めなくなる不具合を修正
- 同じラベルの文献が27件以上あると，接尾辞が `z` の次で `{` になり文書が組めなくなる不具合を修正（`aa`，`ab` と続ける．圧縮ラベルと年の両方）．`label` フィールドの指定がほかのラベルと重なるときに警告を出す
- 回帰テストを `dev/test/` に追加

### Version 0.7.3（2026-12-01）

- 複数著者の圧縮ラベルで，各人の姓を語ごとではなく1つの姓として先頭1文字を取るように修正（`Angeleri Hügel` らの3名が `[A.~HHT05]` ではなく `[AHT05]` になる）
- UTF-8 で書いた `Łoś Nowak` の `Łoś` が von 部と誤認され，`Nowak` で並べ替え・ラベル付けされる不具合を修正（非 ASCII の文字で始まる語は von 部に含めない）
- 圧縮ラベルで `and others` を `+` として扱うように変更
- 和文の編者が複数いるときのラベルの不具合を修正
- 和文を含む著者リストで，欧文の著者の von 部が落ちる不具合を修正
- 並べ替えで，UTF-8 のアクセント付きラテン文字を ASCII として扱うように変更（`Łoś` が `Z` より後ろではなく，`{\L}o{\'s}` と同じく L の位置に並ぶ）
- `natbib` の「et al.」付きのラベルで von 部が落ちる，本家 `jecon.bst` 由来の不具合を修正（`Waerden et al.` ではなく `van der Waerden et al.`）

### Version 0.7.2（2026-11-25）

- `.bbl` の冒頭のコメントで，本家 `jecon.bst` ではなく `ua-jecon` の最新版の入手先（CTAN・GitHub）を案内するように変更
- 圧縮ラベルを文字単位で作るように変更．`Ł` `ś` `Ç` などのアクセント付き文字や，`{\"o}` のような TeX 記法を含む著者名でも，先頭3文字を正しく取り出す

### Version 0.7.1（2026-11-16）

- `\acite` の直前に余分な空白が入る不具合を修正
- 未定義ラベルの警告を追加
- CTAN での公開に向けて，ライセンスの表記を整備
- サンプルの文献ファイルを `ua-jecon-example.bib` に改名

### Version 0.7（2026-04-21）

- 同じ著者・同じ年の文献への `a`，`b` の付与
- `label` フィールドを追加
- `number.index` の書式を調整
- パッケージ（`ua-jecon.sty`）として提供

### Version 0.6（2026-04-07）

- `ua-jecon.version` 変数を修正
- `\harvarditem` のコメントの typo を修正

### Version 0.5（2021-12-20）

- `amsrefs` 形式に整形したデータを `.aux` に書き出す

### Version 0.4（2021-08-25）

- `etranslator` フィールドを追加

### Version 0.3（2021-08-05）

- `bst.amsrefs` を追加し，`amsrefs` 形式の出力に対応

### Version 0.2

- ベースを `jecon.bst` v6.2.1 に更新

### Version 0.1

- `arxiv` フィールドを追加
