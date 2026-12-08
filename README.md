# ua-jecon [![CTAN](https://img.shields.io/badge/CTAN-ua--jecon-blue.svg?style=flat-square)](https://ctan.org/pkg/ua-jecon)

An extended BibTeX style for economics (`ua-jecon.bst`) and its wrapper package (`ua-jecon.sty`).

- Author / Maintainer: Ryoya Ando — <https://ryoya9826.github.io/>
- Version: 0.8.0 (2026-12-07)
- License: LaTeX Project Public License (LPPL), version 1.3c or later
- CTAN: <https://ctan.org/pkg/ua-jecon>
- Repository: <https://github.com/ryoya9826/ua-jecon>

## Description (English)

`ua-jecon.bst` is a derived work of `jecon.bst` (v6.2.1) by Shiro Takeda
(<https://github.com/ShiroTakeda/jecon-bst>), a BibTeX style for economics
that handles both Japanese and English references. It adds:

- new fields `arxiv`, `etranslator` and `label`;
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


Author: Ryoya Ando — [https://ryoya9826.github.io/](https://ryoya9826.github.io/)  
License: [LPPL](https://www.latex-project.org/lppl.txt) version 1.3c 以降  
CTAN: [https://ctan.org/pkg/ua-jecon](https://ctan.org/pkg/ua-jecon)  

`ua-jecon.bst` は，武田史郎氏によって作成された経済学用 BibTeX スタイルファイル [`jecon.bst`](https://github.com/ShiroTakeda/jecon-bst) (v 6.2.1) をベースに，独自の拡張を加えた派生版です．
`ua-jecon.sty`は，そちらを利用しやすくするためのパッケージです．

名前の `ua` は upBibTeX と amsrefs に由来します．最初の版は `jecon.bst` を upBibTeX で使えるようにした改変版で（`u`），amsrefs 風のラベルに対応したときに `a` を加えました．

## ベースとなったオリジナル作品

- プロジェクト名: `jecon.bst` (経済学用 BibTeX スタイルファイル)
- 原著作者: 武田史郎 (Shiro Takeda)
- 配布元: [https://github.com/ShiroTakeda/jecon-bst](https://github.com/ShiroTakeda/jecon-bst)
- バージョン: v 6.2.1

## 主な特徴・拡張内容

1. ベース: `jecon.bst` v 6.2.1
2. 新規フィールドの追加:
  - `arxiv`: arXiv のプレプリント情報を扱うためのフィールドを追加.
  - `etranslator`: 翻訳者情報の追加フィールド（英語・日本語など複数言語対応時）．
  - `label`: ユーザー定義の引用ラベル．
  - `sortname`: 並べ替えに使う読み．`yomi` より優先します（`jecon.bst` 6.4 から取り込み）．
  - `langid`: 文献の言語．`language` より優先し，`japanese`・`chinese`・`korean` を日本語などの文献と判定します（`jecon.bst` 6.3 から取り込み）．
3. 重複エントリへの添字付与:
  - 同一著者・同一年による重複エントリに対して，`a, b` などの接尾辞（`extra.label`）を自動的に付与します．
4. `amsrefs` への対応:
  - `amsrefs` パッケージに近い形式での整形に対応し，`.aux` ファイルに情報を書き出します．
5. その他のカスタマイズ:
  - `bysame = #0`
  - `authorname = #2`
  - `number.index = #1`
  - `unicode = #1`
  - `bst.number.index` や `bibhang` 等の出力レイアウト微調整．

## 動作条件


| 項目       | 条件                                       |
| -------- | ---------------------------------------- |
| ベース      | `jecon.bst` v 6.2.1                      |
| TeX エンジン | upLaTeX + upBibTeX または LuaLaTeX           |
| パッケージ構成  | `ua-jecon.sty` が内部で `natbib` 等を自動的に読み込みます |


## ライセンス

元制作物である `jecon.bst` と同様に，LaTeX Project Public License (LPPL) version 1.3c 以降が適用されます．ライセンスの告知は `LICENSE` にあります．全文は <https://www.latex-project.org/lppl.txt> を参照してください．

改変前の `jecon.bst` v6.2.1 は <https://github.com/ShiroTakeda/jecon-bst/tree/6.2.1> から入手できます．
本パッケージは原作者のサポート対象ではありません．不具合や要望は原作者ではなく <https://github.com/ryoya9826/ua-jecon/issues> にお寄せください．

## 使用方法

プリアンブルで `ua-jecon` パッケージを読み込むだけで、必要な設定（`natbib`の読み込み、`\acite`コマンドの定義、`\bibliographystyle{ua-jecon}`の指定）がすべて完了します。`\bibliographystyle` を文書中で再度指定しないでください。

```latex
\documentclass{article}
% プリアンブルでパッケージを読み込むだけ
\usepackage{ua-jecon}

\begin{document}
Citing a reference in the text: \cite{example_key}, \acite{example_key}.

\bibliography{refs} % あなたの .bib ファイル（サンプルは ua-jecon-example.bib）
\end{document}
```

> Note: `note` フィールドの末尾には，文末のピリオドを付けないでください．`ua-jecon.bst` は `Math.` や `15 pp.` のような略語のピリオドと文末のピリオドを区別できないため，`note` の後ろに DOI や URL が続くと `Translated from the Russian., DOI:` のようになります（略語で終わる場合は `15 pp., DOI:` と正しく出ます）．文献の末尾のピリオドは自動で付きます．

> Note: `.bib` ファイルの具体的な書き方（日本語著者名のフォーマットや特殊なフィールドの使い方など）に関する細かな要件は，ベースとなった[オリジナルの `jecon.bst` のドキュメント（`jecon-example.pdf` 等）](https://github.com/ShiroTakeda/jecon-bst)をご参照ください．

詳細な仕様や出力例については，`ua-jecon-doc.tex`（およびコンパイル後の PDF）をご参照ください．

本文では，`natbib` 標準の `\cite` に加え、`amsrefs`風の圧縮ラベル（例：`[And26]`）を出力する `\acite` が利用できます（`\acite{キー}*{Thm.~1}` で追記も可能）。圧縮ラベルは自動生成されて `.aux` に書き込まれるため、ユーザーが手動でラベル定義をする必要はありません。

著者（または編者）が1人のときは姓の先頭3文字，複数のときは各人の姓の先頭1文字を並べ，発行年の下2桁を続けます。著者が4人以上のときは，先頭3人の頭文字に `+` を続けます。姓は文献リストの並べ替えと同じく `van der` などの von 部を除いた部分で，複数の語からなる姓も1つの姓として扱います（`van der Waerden` → `[Wae30]`，`Angeleri H\"ugel and Herbera and Trlifaj` → `[AHT05]`）。非 ASCII の文字で始まる語は von 部に含めないので，`Łoś Nowak` も波括弧で囲まずに書けます（`Herbera and Łoś Nowak` → `[HŁ11]`）。著者リストが `and others` で終わるときも `+` を続けます（`Smith and Doe and others` → `[SD+22]`，和文は `[山田他24]`）。アクセント付き文字は UTF-8 で直接書いても（`Łoś` → `[Łoś34]`），TeX 記法で書いても（`G{\"o}del` → `[Göd31]`）1文字として数えます。著者が違っても同じラベルになるときは，文献一覧の順に `a`, `b` を付けて区別します（`Bergman 1972` と `Bertin 1972` → `[Ber72a]`，`[Ber72b]`）。同じ著者・同じ年の文献もこのグループに含めて通しで振るので，`Smith 2001` が2件と `Smirnov 2001` が2件なら `[Smi01a]`〜`[Smi01d]` になります（`\cite` の `2001a` などとは文字が一致しないことがあります）。`label` フィールドで指定したラベルには付けません。

---

## 開発者向け：回帰テスト

`dev/test/` に回帰テストがあります。`ua-jecon.bst` を変更したら，次のコマンドで出力が変わっていないことを確かめてください。詳しくは [`dev/README.md`](dev/README.md) をご参照ください．

```bash
python3 dev/test/run_tests.py
```

`dev/` は開発用のディレクトリで，CTAN のパッケージには含めません．

---

## 変更履歴

- Version 0.8.0 (2026-12-07): 本家 `jecon.bst` 6.3〜6.6 の修正を取り込み（`sortname`・`langid` フィールド，並べ替えでの月の扱い，upBibTeX で名が1文字の和名の判定，`\textit{` の直後の余分な空白の削除，book の総ページ数を出さない）．出力の不具合を修正：series と number だけの本で `in ,` と出る，略語のピリオドの後のカンマが消える（`Progr. Math., pp.`），語で始まる pages に `p.` が付く（`Art. 18`），書名の後ろに余分な `~` が入る，year が空のとき著者名と題名がくっつく，数字の month がそのまま出る（`10` → `October`）・`jun` が `Jun` になる，note が DOI の後ろに出る．著者違いでぶつかる圧縮ラベルに `a`, `b` を付けて区別（`Bergman 1972` と `Bertin 1972` → `[Ber72a]`, `[Ber72b]`）．upLaTeX で，UTF-8 のアクセント付き文字で始まる項目の前に「ΩÅstrup」のような余計な行が出る natbib 由来の不具合を修正（`ua-jecon.sty` で `\harvarditem` を定義し直す）．`{\c C}etin` のように空白を含むアクセントの書き方で圧縮ラベルが壊れ，文書が組めなくなる不具合を修正．回帰テストを `dev/test/` に追加．
- Version 0.7.3 (2026-12-01): 複数著者の圧縮ラベルで，各人の姓を語ごとではなく1つの姓として先頭1文字を取るように修正（`Angeleri Hügel` らの3名が `[A.~HHT05]` ではなく `[AHT05]` になる）．UTF-8 で書いた `Łoś Nowak` の `Łoś` が von 部と誤認され，`Nowak` で並べ替え・ラベル付けされる不具合を修正（非 ASCII の文字で始まる語は von 部に含めない）．圧縮ラベルで `and others` を `+` として扱うように変更し，和文の編者が複数いるときのラベルの不具合を修正．和文を含む著者リストで欧文の著者の von 部が落ちる不具合を修正．並べ替えで UTF-8 のアクセント付きラテン文字を ASCII として扱うように変更（`Łoś` が `Z` より後ろではなく `{\L}o{\'s}` と同じく L の位置に並ぶ）．`natbib` の「et al.」付きのラベルで von 部が落ちる本家 `jecon.bst` 由来の不具合を修正（`Waerden et al.` ではなく `van der Waerden et al.`）．
- Version 0.7.2 (2026-11-25): `.bbl` 冒頭のコメントで，本家 `jecon.bst` ではなく `ua-jecon` の最新版の入手先（CTAN・GitHub）を案内するように変更．圧縮ラベルを文字単位で生成するように変更し，`Ł` `ś` `Ç` などのアクセント付き文字や `{\"o}` のような TeX 記法を含む著者名でも先頭3文字が正しく取り出されるように修正．
- Version 0.7.1 (2026-11-16): `\acite` の直前に余分な空白が入る不具合を修正．未定義ラベルの警告を追加．CTAN 公開に向けたライセンス表記の整備．サンプル文献ファイルを `ua-jecon-example.bib` に改名．
- Version 0.7 (2026-04-21): 重複エントリへの `a,b` 付与，`label` フィールドの追加，`number.index` フォーマットの調整．パッケージとして提供 (`ua-jecon.sty`)．
- Version 0.6 (2026-04-07): `ua-jecon.version` 変数の修正，`\harvarditem` コメントの typo 修正．
- Version 0.5 (2021-12-20): `amsrefs` 形式に整形したデータを `.aux` に書き出し．
- Version 0.4 (2021-08-25): `etranslator` フィールドを追加．
- Version 0.3 (2021-08-05): `bst.amsrefs` を追加し，`amsrefs` 形式の出力に対応．
- Version 0.2: ベースを `jecon.bst` v6.2.1 に更新．
- Version 0.1: `arxiv` フィールドを追加．
