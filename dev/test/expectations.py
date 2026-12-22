"""エントリーごとの期待する出力。run_tests.py が読み込む。

ENTRIES[スイート名][キー] に次を書く。
    has:   出力に含まれるべき文字列（.bbl の中身。空白は1つに詰めたもの）
    not:   出力に含まれてはいけない文字列
    label: 圧縮ラベル（\\amsrefregist の第2引数）
コメントの #番号 は GitHub の Issue 番号。
"""

# すべてのエントリーで出てはいけない文字列
FORBIDDEN = [
    "dx.doi.org",    # #43 DOI のリンク先は https://doi.org/
    " in , ",        # #11 series の前の余分なカンマ
    "}~,",           # #14 booktitle の後ろの余分な ~
    "\\textit{ ",    # 本家 6.6 で直った \textit{ の直後の空白
    "Contemp. Fict. Math. Contemp. Fict. Math.",  # 本家 6.6 の series の二重出力
]

# --latex のとき、PDF のテキストに出てはいけない文字列
FORBIDDEN_PDF = [
    # #24 uplatex で、UTF-8 のアクセント付き文字で始まるラベルが「ΩÅstrup」のように余計に出る。
    # PDF のテキストではオーム記号（U+2126）になるので、ギリシャ文字の Ω（U+03A9）とあわせて見る。
    "\u2126",
    "\u03a9",
]

# この順に並ぶべきキー（間にほかのエントリーがあってもよい）
ORDER = {
    "pitfalls": [
        "sortname_first",          # sortname=Aaaa で先頭に来る（#19）
        "label_utf8_l_stroke",     # Ł は L として並ぶ（#9）: Łazar < Lomax < Łukasik
        "abbr_series_pages",
        "sort_utf8_fold",
        "month_zero_padded",       # 同じ著者・年は月の順（本家 PR #20、#16）
        "month_macro_jun",
        "month_string_jun",
        "month_numeric",
    ],
    "labels": [
        "f2",                      # O’Nesti（UTF-8 の右引用符）は ’ を除いて onesti として並ぶ（#32）
        "f1",                      # O'Nevin（ASCII）
        "f3",                      # Ozwald より前
    ],
}

ENTRIES = {
    "pitfalls": {
        # ---- 1. 基本の型 ----
        "basic_article": {
            "has": ["Pella Arnheim and Tamsin Brodsky (2011) ``On flat modules over fictional rings'', \\textit{J. Fict. Algebra}, Vol. 12, No. 3, pp. 101--130, DOI:"],
            "label": "AB11",
        },
        "basic_book": {"has": ["\\textit{Introduction to Imaginary Commutative Algebra}, Nowhere : Fictional Univ. Press, 2nd edition."]},
        "basic_book_editor": {"has": ["Leda Dunmore and Soren Ekwall eds. (2000)", "Vol. 520 of Fictional Mathematics and Its Applications : Imaginary Verlag."], "label": "DE00"},
        "basic_incollection": {"has": ["in Leda Dunmore and Soren Ekwall eds. \\textit{Non-Existent Ring Theory}, pp. 251--269 : Imaginary Verlag."]},
        "basic_inproceedings": {"has": ["in \\textit{Proceedings of the Fictional Algebra Symposium}, pp. 12--20."]},
        "basic_phdthesis": {"has": ["Ph.D. dissertation, University of Nowhere."]},
        "basic_misc_arxiv": {"has": ["arXiv:\\href{https://arxiv.org/abs/2601.00001}{2601.00001}."]},
        "basic_article_arxiv": {"has": ["\\nolinkurl{10.9999/ijm.2025.49.177}}, arXiv:\\href{https://arxiv.org/abs/2501.00002}{2501.00002}."]},
        "basic_unpublished": {"has": ["``Notes on imaginary duality'', Lecture notes."]},
        "basic_misc_url": {"has": ["Online, URL: \\url{https://example.org/slides.pdf}."]},
        "basic_book_etranslator": {"has": ["translated by M.~Quill, Vol. 8 of Fictional Studies in Advanced Mathematics"]},
        "basic_book_translated": {"has": ["（架空訳者訳，『架空代数入門』，空想出版，2006年）"]},

        # ---- 2. 日本語文献 ----
        "ja_article": {"has": ["青木一郎・石川花子 (2016) 「架空の環上の平坦加群について」，『空想数学』，第12巻，第2号，1--10頁．"], "label": "青木・石川16"},
        "ja_book": {"has": ["上田健 (2007) 『架空可換環論入門』，空想書房．"], "label": "上田07"},
        # 本家 6.6 では和文の incollection で書名が消える
        "ja_incollection": {"has": ["『第21回 架空数学若手研究集会 報告集』，101--158頁"], "label": "江藤25"},
        "ja_inproceedings": {"has": ["『空想科学（2020年10月号）』，14--20頁，空想社．"]},
        "ja_book_editors": {"has": ["加藤太郎・木村次郎（編）"], "label": "加藤・木村12"},
        "ja_others": {"has": ["久保三郎他 (2024)"], "label": "久保他24"},
        # 和文を含む著者リストでも欧文の著者の von 部を残す（#9）
        "ja_mixed_von": {"has": ["Hugo van~der Linde"], "label": "小林・Linde23"},

        # ---- 3. アクセント付き文字のラベル（#5） ----
        "label_utf8_umlaut": {"label": "Gür31"},
        "label_tex_umlaut": {"label": "G{\\\"u}r39"},
        "label_utf8_l_stroke": {"label": "Łaz34"},
        "label_tex_l_stroke": {"label": "{\\L}a{\\'z}57"},
        "label_cedilla": {"label": "Çet35"},
        "label_sharp_s": {"has": ["Jan Gro{\\ss}mann", "da{\\ss}"], "label": "Gro73"},
        "label_short_surname": {"label": "Oh53"},
        "label_apostrophe": {"label": "O'D55"},
        "label_corporate": {"label": "Fic54"},

        # ---- 4. 複合姓・von 部・others（#9） ----
        "label_compound_surname": {"label": "ABC05"},
        "label_von_single": {"has": ["Bas van~der Molen (1930)"], "label": "Mol30"},
        "label_von_etal": {"has": ["\\harvarditem[van~der Molen et~al.]"], "label": "MDE+31"},
        "label_others": {"has": ["Jory Smale, Jeni Doran et~al. (2022)"], "label": "SD+22"},
        "label_four_authors": {"label": "ABC+19"},
        "label_utf8_compound": {"label": "HŁ11"},
        "sort_utf8_fold": {"label": "Łuk01"},

        # ---- 5. 圧縮ラベルの衝突（#18） ----
        "collide_author_b": {"label": "Ber72a"},
        "collide_author_a": {"label": "Ber72b"},
        "collide_other_a": {"label": "Smi01a", "has": ["{Smirnova}{2001a}"]},
        "collide_other_b": {"label": "Smi01b", "has": ["{Smirnova}{2001b}"]},
        "collide_same_a": {"label": "Smi01c", "has": ["{Smithson}{2001a}"]},
        "collide_same_b": {"label": "Smi01d", "has": ["{Smithson}{2001b}"]},
        "collide_explicit": {"label": "Ber72"},
        "label_explicit_range": {"has": ["(1961--1967)", "Vol. 4, 8, 11, 17."], "label": "EGI"},

        # ---- 6. series・volume・number（#11、本家 6.6） ----
        "series_number_only": {"has": ["\\textit{Axiomatic stable fictional theory} in Mem. Fict. Math. Soc., No. 610 : Fict. Math. Soc."]},
        "series_volume": {"has": ["\\textit{Fictional Galois Theory}, Vol. 2 of Fictional Lectures in Mathematics : Imaginary Press."]},
        "series_only": {"has": ["\\textit{Local imaginary rings}, Interscience Fictional Tracts : Imaginary Publishers."]},
        "series_volume_incollection": {"has": ["in \\textit{Fictional Algebra and Geometry}, Vol. 31 of Contemp. Fict. Math., pp. 31--33 : Fict. Math. Soc."]},

        # ---- 7. 略語のピリオドの後のカンマ（#12） ----
        "abbr_series_pages": {"has": ["Vol. 166 of Progr. Fict. Math., pp. 1--118"], "not": ["Math. pp."]},
        "abbr_publisher_doi": {"has": [": Fict. Math. Soc., DOI:"], "not": ["Soc. DOI"]},

        # ---- 8. pages（#13、本家 6.6） ----
        "pages_article_number": {"has": ["Vol. 2, Art. 18."], "not": ["p. Art"]},
        "pages_paper_number": {"has": ["No. 1, Paper No.~14, 33 pp."], "not": ["pp. Paper"]},
        "pages_roman": {"has": ["pp. xi--xx."]},
        "pages_supplement": {"has": ["pp. S1--S20."]},
        "pages_single": {"has": ["Vol. 4, p.~5."]},
        "pages_book_count": {"has": ["\\textit{Book with a page count} : Imaginary Publishers."], "not": ["xiii+234"]},

        # ---- 9. booktitle の後ろ（#14） ----
        "booktitle_volume": {"has": ["\\textit{Proceedings of the Imaginary Conference}, Vol. 236 of Lecture Notes in Fict. Math., pp. 365--377"]},

        # ---- 10. year がない（#15） ----
        "no_year": {"has": ["Kaz Underhill ``Lectures on perfectoid fictional rings''"], "label": "Und"},
        "no_year_ja": {"has": ["佐々木五郎「年のない和文の講義録」"], "label": "佐々木"},

        # ---- 11. month（#16） ----
        "month_numeric": {"has": ["pp. 827--866, October."]},
        "month_zero_padded": {"has": ["pp. 901--902, March."]},
        "month_macro_jun": {"has": ["pp. 903--904, June."]},
        "month_string_jun": {"has": ["pp. 905--906, June."], "not": ["Jun."]},
        "month_phdthesis": {"has": ["University of Nowhere, URL:"], "not": [", 3,"]},

        # ---- 12. note と DOI・URL の順（#17） ----
        "note_after_doi": {"has": ["pp. 56--87, English translation: Fict. Math. Sbornik, 41, No. 1, 139--148 (1982), DOI:"]},
        "note_and_url": {"has": ["Version of 2020, URL: \\url{https://example.org/notes.pdf}."]},

        # ---- 13. 本家 6.3〜6.6 からの取り込み（#19） ----
        "sortname_first": {"label": "Zyl02"},
        "langid_japanese": {"has": ["「Langid makes this a Japanese-style entry」，『J. Test』．"]},
        "ja_one_char_given": {"has": ["中島啓 (2004) 『名が一文字の著者』，空想書房．"]},

        # ---- 14. 題名の書き方 ----
        "title_russian": {"has": ["``\\foreignlanguage{russian}{Проблема о проективных модулях над вымышленными кольцами}''"], "label": "VS76"},
        "title_nested_quotes": {"has": ["``A new proof that `{K}rull implies {Z}orn'\\,''"]},  # #41 ''' は ”’ と組まれる
        "title_math": {"has": ["``Algebraic $K$-theory of $p$-adic fictional rings''"]},
        "title_braces": {"has": ["Cohomological {C}ohen--{M}acaulayness in non-{N}oetherian rings"]},
        "many_authors": {"has": ["and Fay Moss (2019)"], "label": "HIJ+19"},

        # ---- 15. 区切りの組み合わせ（#12、#17） ----
        # bst は略語のピリオド（Co. や pp.）と文末のピリオドを区別できない。
        # 後ろにフィールドが続けば、どちらの場合もピリオドの後ろにカンマを付ける。
        "punct_publisher_edition": {"has": [": Imaginary Pub. Co., 2nd edition."], "not": ["Co. 2nd"]},
        "punct_note_abbr_doi": {"has": ["Paper No.~1850008, 15 pp., DOI:"], "not": ["pp. DOI", "pp, DOI"]},
        # 文末のピリオドで終わる note は「., DOI」になる。note の末尾に文末のピリオドを
        # 付けない、という書き方の決まりで避ける（README 参照）。動きを固定するためのテスト。
        "punct_note_sentence_doi": {"has": ["pp. 1--2, Translated from the Imaginary., DOI:"]},
        "punct_note_sentence_url": {"has": ["Lecture notes., URL: \\url{https://example.org/talbot.pdf}."]},
        "punct_title_period": {"has": ["``What is a fictional ring.'', \\textit{J. Test}."]},
        "punct_title_question": {"has": ["``What is a fictional ring?'', \\textit{J. Test}."]},
        "punct_booktitle_abbr": {"has": ["in \\textit{Proc. Fict. Conf.}, pp. 1--2 : Imaginary Pub. Inc."]},
        "punct_address_publisher_doi": {"has": ["St. Louis, Mo. : Fict. Univ. Press, DOI:"]},
        "punct_volume_note": {"has": ["Vol. 2, Erratum: ibid. 3 (2009)."]},
        # MR 番号（#33）：DOI・arXiv の後ろに出す。古い形式の括弧書きと先頭の MR は外す
        "mr_article_doi": {"has": ["{10.9999/jt.2010}}, MR\\href{https://mathscinet.ams.org/mathscinet-getitem?mr=2600001}{2600001}."]},
        "mr_book_old_format": {"has": ["mr=1251000}{1251000}."], "not": ["95h", "(95h"]},
        "mr_misc_arxiv": {"has": ["{1101.00001}, MR\\href{https://mathscinet.ams.org/mathscinet-getitem?mr=2800001}{2800001}."], "not": ["mr=MR"]},
        "mr_ja_article": {"has": ["，MR\\href{https://mathscinet.ams.org/mathscinet-getitem?mr=2900001}{2900001}．"]},
        # ---- 17. 叢書・引用符・和文の arXiv ----
        # incollection でも volume のない series と number を出す（#40）
        "series_only_incollection": {"has": ["\\textit{Advances in Fictional Algebra}, Trends in Fiction, pp. 159--170 : Imaginary Verlag."]},
        "series_number_incollection": {"has": ["\\textit{Topics in Fictional Geometry} in Fict. Lecture Notes, No. 12, pp. 1--20 : Imaginary Verlag."]},
        "ja_series_number_incollection": {"has": ["『第21回空想数学若手研究集会』，空想数学講究録，第189号，空想大学数学教室．"]},
        "title_nested_quotes_misc": {"has": ["`Fictional Paradox'\\,'', arXiv:"]},
        "title_nested_quotes_utf8": {"has": ["‘Imaginary Paradox’\\,'', "]},
        "ja_misc_arxiv": {"has": ["「架空のプレプリント」，arXiv:\\href{https://arxiv.org/abs/2001.00002}{2001.00002}．"]},
    },

    # 圧縮ラベルの文字の取り出し（#5、#9）
    "labels": {
        "a1": {"label": "Göd31"}, "a2": {"label": "Mül32"}, "a3": {"label": "Erd33"},
        "a4": {"label": "Łoś34"}, "a5": {"label": "Çel35"}, "a6": {"label": "Øks36"},
        "a7": {"label": "Nuñ37"}, "a8": {"label": "Sch38"}, "a9": {"label": "G{\\\"o}d39"},
        "a10": {"label": "Smi40"}, "a11": {"label": "ÖÜŁ41"}, "a12": {"label": "Wei42"},
        "a13": {"label": "Lê43"}, "a15": {"label": "Åst45"}, "a16": {"label": "Smi46"},
        "a17": {"label": "Żuk47"}, "a18": {"label": "Smy48"},
        "b1": {"label": "{\\\"O}{\\\"U}51"}, "b2": {"label": "Waa52"}, "b3": {"label": "Lu53"},
        "b4": {"label": "Wor54"}, "b5": {"label": "O'N55"}, "b6": {"label": "Šće56"},
        "b7": {"label": "\\L{}o\\'s57"},
        "c1": {"label": "{\\ss}ab61"}, "c2": {"label": "Li{\\'e}62"}, "c3": {"label": "{\\AA}st63"},
        "c4": {"label": "Šć64"},
        "d1": {"label": "\\\"Oz71"}, "d2": {"label": "\\\"{O}zt72"}, "d3": {"label": "Str73"},
        "d4": {"label": "G\\\"o74"}, "d5": {"label": "Ab\\ss{}75"},
        # #26: {\c C} のように空白を含むアクセントの書き方
        "e1": {"label": "{\\c C}el81"}, "e2": {"label": "{\\v S}or82"},
        "e3": {"label": "{\\c C}{\\v S}83"},
        # #32: UTF-8 の右引用符。ラベルは ’ のまま（O'N と揃えない）
        "f1": {"label": "O'N91"}, "f2": {"label": "O’N92"}, "f3": {"label": "Ozw93"},
    },
    # #30: 接尾辞が z を超えたら aa, ab と2文字に進む（圧縮ラベルと年の両方）。label の指定と自動ラベルの重なり
    "collisions": {
        "many_01": {"label": "Wan20a"}, "many_02": {"label": "Wan20b"}, "many_03": {"label": "Wan20c"}, "many_04": {"label": "Wan20d"},
        "many_05": {"label": "Wan20e"}, "many_06": {"label": "Wan20f"}, "many_07": {"label": "Wan20g"}, "many_08": {"label": "Wan20h"},
        "many_09": {"label": "Wan20i"}, "many_10": {"label": "Wan20j"}, "many_11": {"label": "Wan20k"}, "many_12": {"label": "Wan20l"},
        "many_13": {"label": "Wan20m"}, "many_14": {"label": "Wan20n"}, "many_15": {"label": "Wan20o"}, "many_16": {"label": "Wan20p"},
        "many_17": {"label": "Wan20q"}, "many_18": {"label": "Wan20r"}, "many_19": {"label": "Wan20s"}, "many_20": {"label": "Wan20t"},
        "many_21": {"label": "Wan20u"}, "many_22": {"label": "Wan20v"}, "many_23": {"label": "Wan20w"}, "many_24": {"label": "Wan20x"},
        "many_25": {"label": "Wan20y"}, "many_26": {"label": "Wan20z", "has": ["{Wangsted}{2020z}"]}, "many_27": {"label": "Wan20aa", "has": ["{Wangsted}{2020aa}"]}, "many_28": {"label": "Wan20ab", "has": ["{Wangsted}{2020ab}"]},
        "dup_explicit": {"label": "Ber72a"},
        "dup_auto_a": {"label": "Ber72a"},
        "dup_auto_b": {"label": "Ber72b"},
    },
}

# 意図して重ねている圧縮ラベル（重複のチェックから外す）
DUP_ALLOWED = {
    "collisions": ["Ber72a"],   # #30 label の指定と自動ラベルが重なる。警告で知らせる
}

# .blg に出るべき文字列（警告など）
BLG_HAS = {
    "collisions": ["Warning--amsrefs label Ber72a is used more than once"],
}
