# 複合姓の圧縮ラベルの規則

作成日: 2026-12-22

ua-jecon の圧縮ラベルは、`Angeleri Hügel` のような複合姓の扱いが alpha.bst や amsrefs と異なります。このメモには、その違いと、BibTeX の作者に由来を問い合わせた結果を記録します。

## 結論

ua-jecon の規則は変えません。複数著者のラベルでは、複合姓も1つの姓とみなし、1人につき1文字を取ります。

alpha.bst の規則は意図して選ばれたものですが、特定の標準に従ったものではありません。作者の Oren Patashnik から、別の規則を採っても慣習には反しないという回答を得ました。

## 規則の違い

| 著者 | alpha.bst | ua-jecon |
|---|---|---|
| Angeleri Hügel, Herbera, Trlifaj（2005） | `[AHHT05]` | `[AHT05]` |
| Vaughan Williams, Tallis（1910） | `[VWT10]` | `[VT10]` |
| Angeleri Hügel（2006） | `[AH06]` | `[Ang06]` |
| Brinch Hansen（1973） | `[BH73]` | `[Bri73]` |
| van der Waerden（1930） | `[vdW30]` | `[Wae30]` |
| 4人（2019） | `[ABCD19]` | `[ABC+19]` |
| 5人（2020） | `[ABC+20]` | `[ABC+20]` |

alpha.bst 0.99b と、v0.8.0 より後の `ua-jecon.bst`（コミット 06a1db8）の出力です。alpha.bst の `+` は、実際には上付きで組まれます。

- **複合姓**: alpha.bst は、von 部と Last 部の各語から頭文字を取ります。ua-jecon は、共著なら Last 部全体から1文字、単著なら先頭の3文字を取ります。
- **単著の3文字**: alpha.bst が先頭の3文字を使うのは、von 部と Last 部を合わせて1語のときだけです。
- **`+` による省略**: alpha.bst は5人以上、ua-jecon は4人以上のときに、先頭3人の頭文字に `+` を続けます。

ua-jecon が1人1文字にしているのは、ラベルの頭文字と、それが表す著者を一対一に対応させるためです。

## alpha.bst の規則の由来

Patashnik の回答の要点は次のとおりです。本人は、41年前のことなので記憶が完全に正確とは限らないと断っています。

- alpha.bst は、アルファベット式ラベルの一例として1985年に作った。Howard Trickey も作成に関わった。
- 各語から頭文字を取るのは意図した設計で、ラベルを短くしつつ、役に立つ情報を残すことがねらいだった。
- 複合姓の典型例として考えていたのは、計算機科学者の Per Brinch Hansen だった。初期の利用者には計算機科学の関係者が多かった。
- この例では、`BH` のほうが `Bri` より少し情報が多いと考えた（"a little more informative"）。

### amsrefs との関係

amsrefs も、複合姓の各語から頭文字を取ります。説明書（v2.14）の §6.19.1 に、Vaughan Williams と Tallis の2人で `VWT` となる例があります。

Karl Berry は、amsrefs が BibTeX に倣ったのではないかと述べています。ただし、確かな情報はないと断ったうえでの推測です。

### btxbst.doc の説明

この規則は、`btxbst.doc` の `format.lab.names` のコメントで、Knuth（1語）と Brinch Hansen（2語）を対比して説明されています。

問い合わせでは説明の追記も提案しました。Berry は前向きでしたが、Patashnik はすでに十分明示されているという考えでした。追記が決まったわけではありません。

## ua-jecon の実装

- ラベルの著者部分は、`ua-jecon.bst` の `amsrefs.names` で作ります。
- Patashnik は、1人1文字にするなら、von 部ではなく Last 部から取るよう助言しています。ua-jecon はもともとそうしているので、変更は不要です。
- 回帰テストでは、`pitfalls.bib` の `label_compound_surname`（Aranda Ferrer、Bloom、Croft の3人）が `ABC05` になることを確かめています。
- README の v0.7.3 の変更履歴にある `[A.~HHT05]` は、修正前の ua-jecon の出力です。alpha.bst の出力ではありません。

## やり取りの記録

TUG の biblio メーリングリストでのやり取りです。日付はアーカイブの表示（中央ヨーロッパ時間）に合わせています。

| 日付 | 投稿者 | 内容 |
|---|---|---|
| 2026-12-17 | Ryoya Ando | [規則の由来と、`btxbst.doc` への追記についての質問](https://tug.org/pipermail/biblio/2026q4/000086.html) |
| 2026-12-17 | Karl Berry | [amsrefs についての推測と、追記への賛意](https://tug.org/pipermail/biblio/2026q4/000087.html) |
| 2026-12-21 | Oren Patashnik | [設計の理由と、ua-jecon への助言](https://tug.org/pipermail/biblio/2026q4/000088.html) |
| 2026-12-22 | Ryoya Ando | [お礼と、ua-jecon の規則の説明](https://tug.org/pipermail/biblio/2026q4/000089.html) |

## 参照先

- [スレッドの一覧（biblio、2026年第4四半期）](https://tug.org/pipermail/biblio/2026q4/thread.html)
- [BibTeX の配布ファイル（`alpha.bst`、`btxbst.doc`）](https://ctan.org/tex-archive/bibliography/bibtex/base)
- [amsrefs の説明書（§6.19.1）](https://tug.ctan.org/macros/latex/contrib/amsrefs/amsrefs.pdf#page=86)
