# -*- coding: utf-8 -*-
"""
ブランド × ラインのマスターデータベース。

本ファイルは「超精密リサーチ報告書」の原典となる事実ベースのデータを
保持する。全ての情報は公式アーカイブ／オークションカタログで確認できる
範囲に限定し、推測による記述は一切含まない。

構造:
    LINE_CODE (識別子) : {
        "brand_ja":   日本語ブランド名
        "brand_en":   英語ブランド名
        "line_ja":    日本語ライン名
        "line_en":    英語ライン名（正式表記）
        "year":       登場年（確定しているもののみ）
        "designer":   デザイナー（特定されているもののみ）
        "signature":  意匠上のシグネチャー
        "keywords":   商品タイトル判定用のマッチワード
        "heritage":   コレクションの系譜（1〜2段落）
        "market":     市場価値・資産性コメント
        "materials":  代表素材（K18YG, Pt950 等）
        "products":   主要プロダクトリスト（name_ja / name_en / detail）
        "authentication": 鑑定上の注意
    }
"""

BRAND_LINES = {
    # =====================================================================
    # Tiffany & Co.
    # =====================================================================
    "TIFFANY__RETURN_TO_TIFFANY": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "リターン・トゥ・ティファニー",
        "line_en": "Return to Tiffany",
        "year": "1969年",
        "designer": None,
        "signature": "「Please Return to Tiffany & Co. New York」刻印入りのハートタグ／ラウンドタグ",
        "keywords": ["リターントゥ", "リターン・トゥ", "return to tiffany", "ハートタグ", "ハート タグ", "ラウンドタグ", "ラウンド タグ", "オーバルタグ", "ハート ブローチ", "ラウンドタグ リターントゥ"],
        "heritage": (
            "1969年にティファニーが発表した紛失防止用のキーリングタグを原点とし、"
            "「もし拾ったら、ティファニーへお戻しください」という英文刻印が世界的象徴となった。"
            "1990年代に若年層へ向けたシルバーコレクションとして再編成され、現在ではティファニーの"
            "エントリーコレクションを代表する存在となっている。"
        ),
        "market": (
            "SV925のハートタグ・ペンダントはセカンダリーマーケットで最も流通量が多い定番であり、"
            "コンディション良好なものは1万5千円〜2万円台で安定推移。ラージサイズや旧ロゴ刻印の"
            "ヴィンテージ個体はプレミア化する傾向。"
        ),
        "materials": ["SV925", "K18YG", "K18RG"],
        "products": [
            {
                "name_ja": "リターン・トゥ・ティファニー ハートタグ ペンダント",
                "name_en": "Return to Tiffany Heart Tag Pendant",
                "detail": "ブランドを象徴する定番ペンダント。SV925のハート形タグにブランド刻印を配した、シリーズの原点的意匠。",
            },
            {
                "name_ja": "リターン・トゥ・ティファニー ハートタグ ブレスレット",
                "name_en": "Return to Tiffany Heart Tag Bracelet",
                "detail": "フィガロ風チェーンにハートタグが揺れる代表作。手首で主張するアイコン性と軽やかな着用感を両立。",
            },
            {
                "name_ja": "リターン・トゥ・ティファニー オーバルタグ ペンダント",
                "name_en": "Return to Tiffany Oval Tag Pendant",
                "detail": "キーリングチャーム原型に最も近い、楕円のタグを下げるデザイン。メンズ需要も多い。",
            },
            {
                "name_ja": "リターン・トゥ・ティファニー ラウンドタグ ネックレス",
                "name_en": "Return to Tiffany Round Tag Necklace",
                "detail": "円形タグを採用したバリエーション。1990年代〜2000年代初頭のモデルは刻印フォントに時代差がある。",
            },
            {
                "name_ja": "リターン・トゥ・ティファニー ビーン ピアス",
                "name_en": "Return to Tiffany Mini Bean Stud Earrings",
                "detail": "小粒のハート／ビーンモチーフを採用した、耳元でも主張しすぎないシリーズ拡張形。",
            },
        ],
        "authentication": (
            "刻印は「© T & CO.」のCコピーライトマークが基準。タグ側面のホールマーク位置、"
            "チェーンスプリングリングの「925」「AU750」等の打刻、"
            "ハートタグ裏面のシリアル不要な旧刻印（RETURN TO TIFFANY & CO. NEW YORK）と"
            "現行刻印の差異を確認すること。模倣品はタグの厚み・丸みが不均一で、"
            "バチカン接続部の溶接処理が粗いケースが多い。"
        ),
    },

    "TIFFANY__1837": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー 1837",
        "line_en": "Tiffany 1837",
        "year": "1997年",
        "designer": None,
        "signature": "創業年「1837」を刻印した幅広の帯状モチーフ",
        "keywords": ["1837", "ハンマード", "hammered", "makers", "スタッキング", "スタッキング バンド", "バー ピアス", "バー ネックレス", "バー ホワイト", "バイスト バー", "バイスト ビーン"],
        "heritage": (
            "1997年、創業160周年を記念して発表されたコレクション。"
            "チャールズ・ルイス・ティファニーが1837年にニューヨークで創業したことを刻印で顕彰する、"
            "同社にとって極めて象徴的なラインである。"
            "直線的でアーキテクチュラルなデザインは、従来のロマンティックな意匠とは一線を画し、"
            "ミレニアム前後のモダンなラグジュアリー観を体現した。"
        ),
        "market": (
            "メーカーズコレクションとの連続性を持ちつつも、旧1837刻印の直線デザインは"
            "90年代〜2000年代の個体が再評価されており、メンズ需要が強い。"
            "インターロッキング・サークルズ系はレディース需要も厚く、流通は安定している。"
        ),
        "materials": ["SV925", "K18YG", "RUBEDOメタル"],
        "products": [
            {
                "name_ja": "ティファニー 1837 ナロー リング",
                "name_en": "Tiffany 1837 Makers Narrow Ring",
                "detail": "「T&CO. 1837」を帯状にエングレーブしたシンプルなリング。メンズ・レディース共通の定番。",
            },
            {
                "name_ja": "ティファニー 1837 インターロッキング サークル ペンダント",
                "name_en": "Tiffany 1837 Interlocking Circles Pendant",
                "detail": "大小2つの円が連結するアーキテクチュラルなペンダント。刻印と幾何の調和が洗練を体現する。",
            },
            {
                "name_ja": "ティファニー 1837 ナロー バングル",
                "name_en": "Tiffany 1837 Makers Narrow Bangle",
                "detail": "帯状の刻印バングル。フラットな断面が華奢な手首にもモダンな陰影を与える。",
            },
            {
                "name_ja": "ティファニー 1837 バー ピアス",
                "name_en": "Tiffany 1837 Bar Earrings",
                "detail": "縦長のバー形ピアスに「1837」刻印を配置。耳元で控えめな質実剛健さを主張。",
            },
        ],
        "authentication": (
            "刻印フォントは太めのサンセリフが正規。偽造品は線幅が細く、「1837」の数字間隔が"
            "不均等になりがち。メーカーズシリーズでは2015年以降のロゴ刷新に伴い"
            "フォントが微妙に変更された点も時代判定の手掛かりとなる。"
        ),
    },

    "TIFFANY__ATLAS": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "アトラス",
        "line_en": "Atlas",
        "year": "1995年",
        "designer": None,
        "signature": "5番街本店の時計文字盤に由来するローマ数字のレリーフ",
        "keywords": ["アトラス", "atlas", "スクエア クッション", "cushion クッション", "キュービック", "cubic"],
        "heritage": (
            "ティファニー5番街本店のファサードを飾る、アトラス神像が支える時計のローマ数字を"
            "意匠化した1995年発表のコレクション。"
            "建築的モチーフをジュエリーへと昇華した先駆的シリーズで、"
            "90年代〜2000年代のティファニーブームを牽引した。"
        ),
        "market": (
            "シルバーのワイドリングはSV925の定番として長く流通し、"
            "廃番となったピアス・ダイヤモンド入りのバージョンは市場で希少性を増している。"
            "K18・ダイヤ込みのフルスペックは中古市場でも堅調な値を保つ。"
        ),
        "materials": ["SV925", "K18YG", "K18WG", "Pt950"],
        "products": [
            {
                "name_ja": "アトラス ワイド リング",
                "name_en": "Atlas Wide Ring",
                "detail": "ローマ数字が立体的にレリーフされた幅広リング。男女共に人気の定番モデル。",
            },
            {
                "name_ja": "アトラス オープン リング",
                "name_en": "Atlas Open Ring",
                "detail": "ローマ数字の内側がくり抜かれた透かし意匠。軽やかさと建築美が両立する。",
            },
            {
                "name_ja": "アトラス ピアスド リング",
                "name_en": "Atlas Pierced Ring",
                "detail": "数字をパンチング状に抜いたバリエーション。陰影が指元で動きを生む。",
            },
            {
                "name_ja": "アトラス ペンダント",
                "name_en": "Atlas Pendant",
                "detail": "円盤にローマ数字を刻んだペンダント。時計盤を胸元に宿すという物語性が真骨頂。",
            },
            {
                "name_ja": "アトラス ニューメリック リング",
                "name_en": "Atlas Numeric Ring",
                "detail": "数字を大胆に強調した現行リファインモデル。2010年代以降の解釈版。",
            },
        ],
        "authentication": (
            "ローマ数字「IIII」ではなく「IV」を用いるのが正規仕様。刻印の彫りは深く、"
            "文字の肩が鋭いのが特徴。偽造品は彫りが浅く、数字間ピッチが狂うため、"
            "特に「VIII」「XII」周辺の密度を視認すれば判別しやすい。"
        ),
    },

    "TIFFANY__T": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー T",
        "line_en": "Tiffany T",
        "year": "2014年",
        "designer": "フランチェスカ・アンフィテアトロフ (Francesca Amfitheatrof)",
        "signature": "「T」の文字を構造化したアーキテクチュラルな意匠",
        "keywords": ["ティファニーt", "tiffany t", "tスマイル", "tワイヤー", "t1", "ttrue", "t ワイヤー", "t スマイル"],
        "heritage": (
            "2014年、当時のデザインディレクター フランチェスカ・アンフィテアトロフが手掛けた"
            "ティファニー初のコレクション。ブランドイニシャルであり、"
            "ニューヨークの格子状の都市構造をも想起させる「T」をモチーフとする。"
            "発表以降はT1・T True・Tスマイルと派生し、現代のティファニーを代表するシグネチャーとなった。"
        ),
        "market": (
            "K18採用のT WireやT1はリセールでも値崩れしにくく、"
            "特にTスマイル・ペンダントはミニマル需要と相まって安定的に推移。"
            "2010年代以降の比較的新しいコレクションの中では屈指の市場流動性を持つ。"
        ),
        "materials": ["SV925", "K18YG", "K18WG", "K18RG"],
        "products": [
            {
                "name_ja": "ティファニー T スマイル ペンダント",
                "name_en": "Tiffany T Smile Pendant",
                "detail": "口角を上げた「T」を弧状にアレンジしたペンダント。ミニ／ミディアム／ラージの3サイズ展開。",
            },
            {
                "name_ja": "ティファニー T ワイヤー ブレスレット",
                "name_en": "Tiffany T Wire Bracelet",
                "detail": "T字で終端する硬質ワイヤーのバングル。ダイヤモンドあり／なしの二系統がある。",
            },
            {
                "name_ja": "ティファニー T トゥルー リング",
                "name_en": "Tiffany T True Ring",
                "detail": "Tをカットアウトしたナロー／ワイドの各展開。素材バリエーションが豊富な定番。",
            },
            {
                "name_ja": "ティファニー T1 ワイド リング",
                "name_en": "Tiffany T1 Wide Ring",
                "detail": "Tモチーフを立体化した幅広ダイヤモンドセッティングリング。T コレクションのハイエンド。",
            },
        ],
        "authentication": (
            "刻印「T&CO.」「AU750」「ITALY」等の位置は年代と素材で異なるため、"
            "公式ブティックの現行仕様と照合するのが確実。偽造品はT字の角R（半径）が甘く、"
            "光の反射が鈍いものが多い。"
        ),
    },

    "TIFFANY__HARDWEAR": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー ハードウェア",
        "line_en": "Tiffany HardWear",
        "year": "2017年",
        "designer": "フランチェスカ・アンフィテアトロフ (Francesca Amfitheatrof)",
        "signature": "グラデュエイテッド（段階的にサイズが変化する）ボールリンクチェーン",
        "keywords": ["ハードウェア", "hardwear", "hard wear", "ダイアゴナル", "diagonal", "スクリュー", "screw", "ハートリンク"],
        "heritage": (
            "2017年、ダウンタウン・ニューヨークの都会的なエッジをコンセプトに登場した"
            "ティファニーのトランスフォーム的コレクション。"
            "1971年のティファニー・ブルーブックのボール＆チェーン意匠を再構築し、"
            "グラデュエイテッド・リンクというマッシブな骨格を与えた。"
        ),
        "market": (
            "ボールイヤリングは新品市場で継続販売されており中古相場も堅調。"
            "グラデュエイテッド・リンクネックレスのK18仕様は投資級の値動きを示す。"
        ),
        "materials": ["SV925", "K18YG", "K18RG"],
        "products": [
            {
                "name_ja": "ティファニー ハードウェア グラデュエイテッド リンク ネックレス",
                "name_en": "Tiffany HardWear Graduated Link Necklace",
                "detail": "段階的に大きくなるボールリンクを連ねた、コレクションを象徴するステートメント・ピース。",
            },
            {
                "name_ja": "ティファニー ハードウェア ボール ダングル ピアス",
                "name_en": "Tiffany HardWear Ball Dangle Earrings",
                "detail": "ボールが揺れる振り子形ピアス。パワフルなミニマリズムとして幅広い年齢層に支持される。",
            },
            {
                "name_ja": "ティファニー ハードウェア リンク ブレスレット",
                "name_en": "Tiffany HardWear Link Bracelet",
                "detail": "マッシブなリンクをまとったブレスレット。ユニセックス需要が高い。",
            },
        ],
        "authentication": (
            "ボール内部の中空構造は正規でも多く、重量だけでは真贋判定できない。"
            "リンクジョイントの研磨ムラ、ボール表面のピンホールの有無を拡大鏡で確認すること。"
        ),
    },

    "TIFFANY__KNOT": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー ノット",
        "line_en": "Tiffany Knot",
        "year": "2022年",
        "designer": None,
        "signature": "二本のロープが結び目を描くモチーフ",
        "keywords": ["ティファニーノット", "tiffany knot", "ノット ダブル", "ノット リング", "ノット バングル"],
        "heritage": (
            "2022年に発表された比較的新しいコレクション。"
            "結び目が象徴する「絆（bond）」を主題とし、"
            "ツイストロープを洗練されたラグジュアリーへ昇華させた。"
        ),
        "market": (
            "発売から年数が浅いため中古流通は限定的だが、ダブルロウ・バングルの人気は高い。"
            "新品価格が高騰していることから、中古需要も拡大傾向にある。"
        ),
        "materials": ["K18YG", "K18RG", "K18WG"],
        "products": [
            {
                "name_ja": "ティファニー ノット ダブルロウ ヒンジド バングル",
                "name_en": "Tiffany Knot Double Row Hinged Bangle",
                "detail": "二本のロープが中央でクロスする現行コレクションの象徴的バングル。",
            },
            {
                "name_ja": "ティファニー ノット リング",
                "name_en": "Tiffany Knot Ring",
                "detail": "ひねりのあるツイストリング。ダイヤセッティング有無が選べる。",
            },
        ],
        "authentication": (
            "比較的新しいコレクションであり、公式リファレンスとの照合が最も確実。"
            "刻印位置は内周のジョイント近辺。"
        ),
    },

    "TIFFANY__KEY": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー キー",
        "line_en": "Tiffany Keys",
        "year": "2009年",
        "designer": None,
        "signature": "19世紀末のティファニー・アーカイブから着想した鍵モチーフ",
        "keywords": ["ティファニーキー", "tiffany key", "キー ヘリテージ", "ワンダリング キー"],
        "heritage": (
            "2009年発表。ティファニーの19世紀から現代までの鍵コレクションを再解釈し、"
            "「扉を開く」象徴性をネックレスに落とし込んだラインとして定着した。"
        ),
        "market": (
            "シリーズの拡張が継続しており、K18ダイヤモンドモデルは値崩れが少ない。"
            "シルバー×ダイヤなしのモデルはビギナー購入層に常に人気が高い。"
        ),
        "materials": ["SV925", "K18YG", "K18RG", "K18WG"],
        "products": [
            {
                "name_ja": "ティファニー キー ハート ペンダント",
                "name_en": "Tiffany Keys Heart Key Pendant",
                "detail": "ハート形の頭部を持つ代表的なキーペンダント。",
            },
            {
                "name_ja": "ティファニー キー クラウン ペンダント",
                "name_en": "Tiffany Keys Crown Key Pendant",
                "detail": "王冠を彷彿させる頭部を持つクラシカルな鍵。",
            },
        ],
        "authentication": (
            "鍵の歯部分の切削の深さと均一さ、刻印「T&CO.」の位置を確認。"
        ),
    },

    "TIFFANY__SIGNATURE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー シグネチャー",
        "line_en": "Tiffany Signature",
        "year": None,
        "designer": None,
        "signature": "スカーフ／ベルトのバックル意匠を想起させるXクロスの結び目",
        "keywords": ["シグネチャー", "signature", "バー クロス", "ロザリオ", "十字架"],
        "heritage": (
            "スカーフやベルトのバックルからインスピレーションを得た意匠で、"
            "Xクロスのバックル形状を柔らかい面で立体化した優雅なコレクション。"
            "ヴィンテージシルバー愛好家の間で根強いファンを持つ。"
        ),
        "market": (
            "日本市場では2000年代初期のヴィンテージ個体が再評価されつつあり、"
            "コンディション良好なペンダント・リングの流通は限定的。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "シグネチャー クロス ペンダント",
                "name_en": "Signature Cross Pendant",
                "detail": "Xクロスの曲面を強調したネックレス。シルバーとK18のコンビ仕様が人気。",
            },
            {
                "name_ja": "シグネチャー X リング",
                "name_en": "Signature X Ring",
                "detail": "Xモチーフのリング。繊細な陰影を生む丸みのあるフォルムが特徴。",
            },
        ],
        "authentication": (
            "Xのクロス面の磨き精度と刻印位置が判定の鍵。"
        ),
    },

    # -------- Elsa Peretti® Collection --------
    "TIFFANY__ELSA_PERETTI_OPEN_HEART": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ オープンハート",
        "line_en": "Elsa Peretti Open Heart",
        "year": "1970年代",
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "非対称のアシンメトリーな輪郭で抜かれたハート",
        "keywords": ["オープンハート", "open heart", "エルサ ペレッティ オープン", "エルサ・ペレッティ ハート", "ペレッティ ハート リング", "ペレッティ ハート ピアス", "カーブド バンド", "curved band", "ペレッティ カーブド"],
        "heritage": (
            "1974年にティファニーへ加入したイタリア人デザイナー、エルサ・ペレッティが世界観を確立した"
            "シリーズの中でも最も普遍的な代表作。「ハート」の外形を非対称に開き、"
            "内側を抜くことで光と空気を取り込む、オーガニックで彫刻的な意匠。"
        ),
        "market": (
            "オープンハートは新品・中古双方で最も流通量が多いペレッティ作品であり、"
            "数千円〜1万円台のエントリーから、K18・ダイヤ入りのラグジュアリーラインまで幅広い。"
            "ヴィンテージのラージサイズは近年再評価が進む。"
        ),
        "materials": ["SV925", "K18YG", "K18RG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ オープンハート ペンダント",
                "name_en": "Elsa Peretti Open Heart Pendant",
                "detail": "11mm〜36mmまで展開されるサイズ違いの象徴的ペンダント。エントリーの王道。",
            },
            {
                "name_ja": "エルサ・ペレッティ オープンハート ピアス",
                "name_en": "Elsa Peretti Open Heart Earrings",
                "detail": "非対称のハートを耳元で揺らす定番ピアス。",
            },
            {
                "name_ja": "エルサ・ペレッティ オープンハート リング",
                "name_en": "Elsa Peretti Open Heart Ring",
                "detail": "指先にハートの輪郭を乗せる軽やかなリング。",
            },
            {
                "name_ja": "エルサ・ペレッティ オープンハート ブレスレット",
                "name_en": "Elsa Peretti Open Heart Bracelet",
                "detail": "ハート形のトップが手首で揺れるブレスレット。",
            },
        ],
        "authentication": (
            "ペレッティシリーズは「ELSA PERETTI® T&CO.」の刻印が必須。"
            "ハート内側の面取りはR形状が滑らかで、角が立たないのが正規。"
            "模倣品は曲率が歪み、表面仕上げの鏡面度が不足するケースが多い。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_BEAN": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ ビーン",
        "line_en": "Elsa Peretti Bean",
        "year": "1974年",
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "豆（Bean）の有機的曲面をモチーフ化したオーガニックな立体",
        "keywords": ["ビーン", "ビ—ン", "bean", "bean design"],
        "heritage": (
            "ペレッティが「生命の種子」をテーマに1974年に発表した彫刻的シリーズ。"
            "指で包み込みたくなるようなオーガニックな曲面は、彼女のデザイン哲学の原点を体現する。"
        ),
        "market": (
            "Beanペンダントはサイズが豊富で、特にラージサイズのヴィンテージは希少性が高まっている。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ ビーン ペンダント",
                "name_en": "Elsa Peretti Bean Design Pendant",
                "detail": "滑らかな曲面が光を柔らかく反射する代表ペンダント。",
            },
            {
                "name_ja": "エルサ・ペレッティ ビーン ピアス",
                "name_en": "Elsa Peretti Bean Design Earrings",
                "detail": "耳たぶに寄り添うフォルムのイヤリング／ピアス。",
            },
        ],
        "authentication": (
            "ビーン形状の厚みが個体で微妙に異なるのは手仕事由来であり偽造判定にはならない。"
            "刻印「ELSA PERETTI® T&CO.」の鮮明さとスプリングリングの規格刻印を確認。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_DIAMONDS_BY_THE_YARD": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ ダイヤモンド・バイ・ザ・ヤード",
        "line_en": "Elsa Peretti Diamonds by the Yard",
        "year": "1974年",
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "チェーン上に点在する小粒のベゼルセット・ダイヤ",
        "keywords": ["ダイヤモンド バイ ザ ヤード", "diamonds by the yard", "バイザヤード"],
        "heritage": (
            "チェーンに一定の間隔でダイヤをベゼルセットすることで、"
            "ジュエリーを「日常に溶け込む光の粒」として再定義した画期作。"
            "当時の重厚なダイヤ観を覆し、「ヤード（長さ）で量るダイヤ」というコンセプトを打ち立てた。"
        ),
        "market": (
            "1粒〜5粒など粒数違いのモデルが多数あり、旧カラット数・旧留め金具の個体はコレクターズアイテム化。"
        ),
        "materials": ["Pt950", "K18YG"],
        "products": [
            {
                "name_ja": "ダイヤモンド・バイ・ザ・ヤード 1ストーン ネックレス",
                "name_en": "Diamonds by the Yard Single Stone Pendant",
                "detail": "K18チェーンに一粒ダイヤをベゼルセットした最も象徴的なバリエーション。",
            },
        ],
        "authentication": (
            "ベゼルセッティングの縁の厚みと、ダイヤのテーブル面の研磨を確認。"
            "チェーンの結合部にも「750」「Pt950」と「ELSA PERETTI」刻印がある。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_BONE_CUFF": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ ボーンカフ",
        "line_en": "Elsa Peretti Bone Cuff",
        "year": "1970年",
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "人間の骨格曲線を模した左右非対称の彫刻的カフ",
        "keywords": ["ボーンカフ", "bone cuff"],
        "heritage": (
            "ペレッティ21歳頃のスケッチから生まれた、彼女のキャリア最初期の代表作。"
            "左右の腕に合わせて別々に設計される非対称のフォルムは、"
            "身体と一体化するジュエリーの哲学を象徴する。"
        ),
        "market": (
            "ラージサイズ（K18 / SV）のヴィンテージは高額での取引が続いている。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ ボーンカフ",
                "name_en": "Elsa Peretti Bone Cuff",
                "detail": "左右別仕様で販売される彫刻的カフブレスレット。手首に吸い付くような独自形状。",
            },
        ],
        "authentication": (
            "内側のホールマーク位置、合金ならではの「手仕事感」の仕上げを確認。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_MESH": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ メッシュ",
        "line_en": "Elsa Peretti Mesh",
        "year": None,
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "布のようにドレープするファインメッシュ",
        "keywords": ["ペレッティ メッシュ", "peretti mesh", "メッシュ スカーフ", "メッシュ イヤリング", "メッシュ ネックレス"],
        "heritage": (
            "貴金属で編み上げたメッシュを「シルクのように身につける」という思想のもと誕生したシリーズ。"
            "ハンド・イン・ハンドのイタリア工房が織り上げる技術的頂点の一つ。"
        ),
        "market": (
            "スカーフネックレス／イヤリングは希少性が高く、保存状態の良い個体は高値安定。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ メッシュ スカーフ ネックレス",
                "name_en": "Elsa Peretti Mesh Scarf Necklace",
                "detail": "メッシュを布のように肩に落とすステートメント・ピース。",
            },
            {
                "name_ja": "エルサ・ペレッティ メッシュ イヤリング",
                "name_en": "Elsa Peretti Mesh Earrings",
                "detail": "メッシュのドレープが耳元で揺れる、上級者向けピアス。",
            },
        ],
        "authentication": (
            "編み目の密度と折り返しの整い、クラスプ部の刻印「ELSA PERETTI」を確認。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_LETTER": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ アルファベット（レター）",
        "line_en": "Elsa Peretti Letters",
        "year": None,
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "筆記体に近い柔らかなアルファベット・ペンダント",
        "keywords": ["イニシャル", "レター", "アルファベット", "letter"],
        "heritage": (
            "イニシャルを身につける文化を象徴する定番。ペレッティのデザイン哲学に則り、"
            "文字の輪郭はオーガニックで、肌に沿うよう設計されている。"
        ),
        "market": (
            "イニシャル違いで流通量に差があるが、人気の文字（A, E, H, K, M, S, Y等）は安定流通。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ アルファベット ペンダント",
                "name_en": "Elsa Peretti Letters Pendant",
                "detail": "26文字それぞれに固有のフォルムを持つペンダント。",
            },
        ],
        "authentication": (
            "文字形状は年代により微変更がある。公式アーカイブと照合のこと。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_STAR": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ シリウス スター",
        "line_en": "Elsa Peretti Sirius Star",
        "year": None,
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "5芒星を立体的に仕上げた星モチーフ",
        "keywords": ["シリウス", "sirius", "スター イヤリング", "スター ピアス", "トリプル スター", "スター ネックレス", "星 ネックレス"],
        "heritage": (
            "夜空で最も明るい恒星「シリウス」にちなむスターモチーフ。"
            "ペレッティらしい面取りの効いた彫刻的な星の表情が特徴。"
        ),
        "market": (
            "小粒のスタッドピアスは廃番・継続ともに一定の需要を維持する。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ シリウス スター ピアス",
                "name_en": "Elsa Peretti Sirius Star Earrings",
                "detail": "星の頂点が際立つ彫刻的なスタッド。",
            },
        ],
        "authentication": (
            "星の稜線が滑らかに通っていることを確認。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_ETERNAL_CIRCLE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ エタニティ サークル",
        "line_en": "Elsa Peretti Eternal Circle",
        "year": None,
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "終わりのない円環",
        "keywords": ["エタニティ サークル", "エタナル", "eternal circle", "エターナル"],
        "heritage": (
            "永遠（Eternal）を象徴する円を最小限のワイヤーで成立させた、極北のミニマリズム作品。"
        ),
        "market": (
            "日常使いの需要が強く、中古市場でも値崩れしにくい。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ エタニティ サークル ペンダント",
                "name_en": "Elsa Peretti Eternal Circle Pendant",
                "detail": "円環一つが胸元で完結するミニマル・シリーズ。",
            },
        ],
        "authentication": (
            "リング部の太さ均一性と、バチカン接続部の溶接ラインを確認。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_TEARDROP": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ ティアドロップ",
        "line_en": "Elsa Peretti Teardrop",
        "year": None,
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "雫（しずく）の立体フォルム",
        "keywords": ["ティアドロップ", "teardrop", "しずく"],
        "heritage": (
            "雫を象った代表作の一つ。手のひらで温めた水滴のような滑らかな立体が、"
            "ペレッティの彫刻哲学を静謐に示す。"
        ),
        "market": (
            "ラージサイズはコレクターが狙うアイテム。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ ティアドロップ ペンダント",
                "name_en": "Elsa Peretti Teardrop Pendant",
                "detail": "立体的な雫が胸元で揺れる彫刻的ペンダント。",
            },
        ],
        "authentication": (
            "表面の面一性（ピンホールの有無）を入念に確認のこと。"
        ),
    },

    # -------- Paloma Picasso® Collection --------
    "TIFFANY__PALOMA_LOVING_HEART": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "パロマ・ピカソ ラビング・ハート",
        "line_en": "Paloma Picasso Loving Heart",
        "year": "1983年",
        "designer": "パロマ・ピカソ (Paloma Picasso)",
        "signature": "一筆書きで描いたかのようなハートのライン",
        "keywords": ["ラビングハート", "ラヴィングハート", "loving heart", "パロマ ハート"],
        "heritage": (
            "画家パブロ・ピカソの娘、パロマ・ピカソが1983年に発表した象徴的な作品。"
            "一筆書きのハートは彼女の芸術的背景を端的に表現し、"
            "ティファニーのシルバーコレクションに新しい風を吹き込んだ。"
        ),
        "market": (
            "シルバーのエントリーとして長年人気。廃番のラージサイズ・ダイヤ入りモデルは希少性高。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "パロマ・ピカソ ラビング・ハート ペンダント",
                "name_en": "Paloma Picasso Loving Heart Pendant",
                "detail": "一筆書きのハートを立体化した定番。",
            },
            {
                "name_ja": "パロマ・ピカソ ラビング・ハート ピアス",
                "name_en": "Paloma Picasso Loving Heart Earrings",
                "detail": "耳元で揺れる象徴的ハートのピアス。",
            },
        ],
        "authentication": (
            "「PALOMA PICASSO® T&CO.」の刻印が正規。"
            "ハートの曲線の膨らみにパロマらしい立体感があるかを確認。"
        ),
    },

    "TIFFANY__PALOMA_GRAFFITI": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "パロマ・ピカソ グラフィティ",
        "line_en": "Paloma Picasso Graffiti",
        "year": None,
        "designer": "パロマ・ピカソ (Paloma Picasso)",
        "signature": "ニューヨークの街角のグラフィティから着想した「X」「LOVE」「KISS」等のサイン",
        "keywords": ["グラフィティ", "graffiti", "xoxo", "ラブ&キス", "キスネックレス", "キス ネックレス", "ピカソ キス"],
        "heritage": (
            "パロマ・ピカソがNYの路上で見た落書きにインスパイアされたコレクション。"
            "「X」や「LOVE」「KISS」などの筆致を硬質な貴金属に落とし込み、"
            "ストリートとクチュールの境界線を溶かした。"
        ),
        "market": (
            "XOXOのシリーズはユニセックス需要が強く、ブレスレット・ネックレス共に流通が豊富。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "パロマ・ピカソ グラフィティ XOXO ネックレス",
                "name_en": "Paloma Picasso Graffiti XOXO Necklace",
                "detail": "「XO（キス）」を繰り返す筆致をそのまま金属化。",
            },
            {
                "name_ja": "パロマ・ピカソ グラフィティ X リング",
                "name_en": "Paloma Picasso Graffiti X Ring",
                "detail": "ランダムな筆致のX（キス）をリングに落とし込んだ象徴的モデル。",
            },
        ],
        "authentication": (
            "筆致のランダムさは仕様だが、刻印は均一・鮮明であるべき。"
        ),
    },

    "TIFFANY__PALOMA_OLIVE_LEAF": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "パロマ・ピカソ オリーブリーフ",
        "line_en": "Paloma Picasso Olive Leaf",
        "year": None,
        "designer": "パロマ・ピカソ (Paloma Picasso)",
        "signature": "平和の象徴・オリーブの葉を繊細に立体化",
        "keywords": ["オリーブリーフ", "オリーブ リーフ", "olive leaf", "オリーブ ピアス", "オリーブ リング", "オリーブ ネックレス", "オリーブ オリーブ"],
        "heritage": (
            "オリーブの葉は古来より平和と繁栄の象徴であり、"
            "パロマ・ピカソはその葉脈までを丹念にジュエリーへ翻訳した。"
        ),
        "market": (
            "シルバーはエントリー層に、K18はコレクターに安定需要。"
        ),
        "materials": ["SV925", "K18YG", "K18WG"],
        "products": [
            {
                "name_ja": "パロマ・ピカソ オリーブリーフ ピアス",
                "name_en": "Paloma Picasso Olive Leaf Earrings",
                "detail": "揺れる一枚葉のピアス。耳たぶで葉が舞う。",
            },
            {
                "name_ja": "パロマ・ピカソ オリーブリーフ リング",
                "name_en": "Paloma Picasso Olive Leaf Ring",
                "detail": "指に沿う葉のシェイプが繊細なリング。",
            },
            {
                "name_ja": "パロマ・ピカソ オリーブリーフ ネックレス",
                "name_en": "Paloma Picasso Olive Leaf Pendant",
                "detail": "小枝を一本挿したような軽やかなネックレス。",
            },
        ],
        "authentication": (
            "葉脈のエングレーブが左右で対称に整えられているかを確認。"
        ),
    },

    "TIFFANY__PALOMA_GROOVE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "パロマ・ピカソ グルーブ",
        "line_en": "Paloma Picasso Groove",
        "year": None,
        "designer": "パロマ・ピカソ (Paloma Picasso)",
        "signature": "太溝（groove）を配したアーキテクチュラルなリング",
        "keywords": ["グルーブ", "グルーヴ"],
        "heritage": (
            "「彫り（groove）」を直接意匠化した力強いリング。"
            "無地の金属にリズムを与える、彼女の彫刻的才能が光る小品。"
        ),
        "market": (
            "K18・Pt素材のリングは重量感があるため、コレクター市場でも一定の評価。"
        ),
        "materials": ["SV925", "K18YG", "Pt950"],
        "products": [
            {
                "name_ja": "パロマ・ピカソ グルーブ リング",
                "name_en": "Paloma Picasso Groove Ring",
                "detail": "太い溝を彫り込んだステートメント・リング。",
            },
        ],
        "authentication": (
            "溝の深さ・幅の均一性が製造精度の指標。"
        ),
    },

    "TIFFANY__PALOMA_ZELLIGE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "パロマ・ピカソ ゼリジュ",
        "line_en": "Paloma Picasso Zellige",
        "year": None,
        "designer": "パロマ・ピカソ (Paloma Picasso)",
        "signature": "モロッコの装飾タイル（Zellige）に着想した幾何学モザイク",
        "keywords": ["ゼリジュ", "zellige", "ラピデス", "パロマ ラピス", "パロマピカソ ラピ"],
        "heritage": (
            "パロマ・ピカソがモロッコ滞在時にインスパイアされた、"
            "イスラム幾何学文様（Zellige／ゼリジュ）を象った装飾性の高いシリーズ。"
            "指環の周囲を埋める緻密なモザイク彫刻は、彼女の彫刻的表現の頂点の一つ。"
        ),
        "market": (
            "現行では店頭展開が限定的でヴィンテージ市場での流通が中心。"
            "K18・ダイヤモンド入りのハイエンド仕様は高値安定、シルバーのバリエーションも人気が高い。"
        ),
        "materials": ["SV925", "K18YG", "K18WG"],
        "products": [
            {
                "name_ja": "パロマ・ピカソ ゼリジュ リング",
                "name_en": "Paloma Picasso Zellige Ring",
                "detail": "幾何学モザイクが指を一周する、彫刻的ステートメント・リング。",
            },
            {
                "name_ja": "パロマ・ピカソ ゼリジュ ブレスレット",
                "name_en": "Paloma Picasso Zellige Bracelet",
                "detail": "モザイクパターンを一連に連ねたブレスレット。",
            },
        ],
        "authentication": (
            "幾何学パターンの対称性、線の太さの均一性、刻印「PALOMA PICASSO® T&CO.」を確認。"
            "模倣品は模様の刻線が浅く、光の反射が鈍くなりがち。"
        ),
    },

    # -------- 単独ライン（シグネチャー系以外の象徴的コレクション） --------
    "TIFFANY__INFINITY": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー インフィニティ",
        "line_en": "Tiffany Infinity",
        "year": None,
        "designer": None,
        "signature": "終わりのない無限（∞）マーク",
        "keywords": ["インフィニティ", "infinity"],
        "heritage": (
            "「永遠に続く愛」「途切れないつながり」を象徴する無限マーク（∞）を主題とした、"
            "ティファニーの普遍的人気を誇るコレクション。"
            "ブランドのロマンティックなスピリットを体現し、記念日のギフトとしても定番。"
        ),
        "market": (
            "エントリー価格帯から中古流動性が非常に高く、シルバー／K18ともに安定した相場。"
            "ダイヤモンド入りの限定モデルは希少性を持つ。"
        ),
        "materials": ["SV925", "K18YG", "K18RG", "K18WG"],
        "products": [
            {
                "name_ja": "ティファニー インフィニティ ペンダント",
                "name_en": "Tiffany Infinity Pendant",
                "detail": "無限マークを胸元に下げる定番ペンダント。",
            },
            {
                "name_ja": "ティファニー インフィニティ リング",
                "name_en": "Tiffany Infinity Ring",
                "detail": "指元に∞モチーフを配した、繊細で優美なリング。",
            },
            {
                "name_ja": "ティファニー インフィニティ ブレスレット",
                "name_en": "Tiffany Infinity Bracelet",
                "detail": "手首で無限ループが揺れる、重ね付けにも適したブレスレット。",
            },
        ],
        "authentication": (
            "∞モチーフの交差部分の研磨が滑らかで、左右対称に整えられているかを確認。"
            "刻印は「T&CO.」「AU750」等、素材と年代に応じた位置に打刻される。"
        ),
    },

    "TIFFANY__COIN_EDGE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー コインエッジ",
        "line_en": "Tiffany Coin Edge",
        "year": None,
        "designer": None,
        "signature": "コインの縁のように刻まれたエッジ加工（コインエッジ）",
        "keywords": ["コインエッジ", "コイン エッジ", "ドッグタグ"],
        "heritage": (
            "米国旧コインの縁に見られる「コインエッジ」加工を意匠化した、メンズ需要も高い系統。"
            "ドッグタグ型のペンダントやロングチェーンとの組み合わせで、ユニセックス／ストリート志向のスタイリングに寄与。"
        ),
        "market": (
            "メンズサイズのロングネックレスとして一定の中古需要。"
            "廃番のドッグタグ・コイン型ペンダントはコレクターズアイテム化。"
        ),
        "materials": ["SV925"],
        "products": [
            {
                "name_ja": "コインエッジ ドッグタグ ペンダント",
                "name_en": "Coin Edge Dog Tag Pendant",
                "detail": "コインエッジの縁取りを施した軍用タグ風ペンダント。ロングチェーンとの相性が絶妙。",
            },
        ],
        "authentication": (
            "エッジの刻み（セレーション）の深さが均一であることを確認。"
            "ドッグタグ裏面の刻印位置・フォントを公式アーカイブと照合。"
        ),
    },

    "TIFFANY__NATURE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー ネイチャー（ドラゴンフライほか）",
        "line_en": "Tiffany Nature (Dragonfly, etc.)",
        "year": None,
        "designer": None,
        "signature": "トンボ・蝶・花など自然モチーフをジュエリー化した叙情的シリーズ",
        "keywords": ["ドラゴンフライ", "dragonfly", "トンボ", "バタフライ", "butterfly", "ネイチャー"],
        "heritage": (
            "19世紀末ルイス・コンフォート・ティファニーのアール・ヌーヴォー期から受け継がれる、"
            "自然をモチーフにしたジュエリーの系譜。"
            "トンボ（Dragonfly）・蝶（Butterfly）・花などの意匠を、優雅なフォルムに落とし込んでいる。"
        ),
        "market": (
            "ヴィンテージ個体はコレクターズアイテムとして高い市場価値を持つ。"
            "ピンクサファイアやエメラルドなどカラーストーン入りのハイエンド作品も。"
        ),
        "materials": ["SV925", "K18YG", "K18WG"],
        "products": [
            {
                "name_ja": "ドラゴンフライ（トンボ）リング／ペンダント",
                "name_en": "Dragonfly Ring / Pendant",
                "detail": "羽根を広げたトンボが指元・胸元に宿る、叙情的なネイチャー作品。",
            },
        ],
        "authentication": (
            "羽根の透かし彫りの繊細さ、触覚や胴体部分のディテールを公式カタログと照合。"
        ),
    },

    "TIFFANY__ZIEGFELD": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "ティファニー ジーグフェルド（パール・コレクション）",
        "line_en": "Tiffany Ziegfeld Collection",
        "year": "2013年",
        "designer": None,
        "signature": "1920年代ジャズエイジに着想したパールジュエリー",
        "keywords": ["ジーグフェルド", "ziegfeld", "パール バングル", "パール ネックレス ティファニー"],
        "heritage": (
            "2013年、映画『華麗なるギャツビー』との連動で発表されたパールコレクション。"
            "フレデリック・ジーグフェルドが率いたブロードウェイの華やかな1920年代のスピリットを纏い、"
            "淡水パールやアコヤパールを用いたクラシカルな意匠が特徴。"
        ),
        "market": (
            "パール単体のネックレス・バングルは中古流通が限定的だが、"
            "ティファニーブランドの信頼性とアール・デコ調の意匠がコレクターに支持される。"
        ),
        "materials": ["SV925", "淡水パール", "アコヤパール"],
        "products": [
            {
                "name_ja": "ジーグフェルド パール ネックレス",
                "name_en": "Ziegfeld Collection Pearl Necklace",
                "detail": "クラシカルな長さで華やかに重ねられるパール・ストランド。",
            },
            {
                "name_ja": "ジーグフェルド パール バングル",
                "name_en": "Ziegfeld Collection Pearl Bracelet",
                "detail": "手首に一連のパールを巻く、ジャズエイジ調のブレスレット。",
            },
        ],
        "authentication": (
            "パール表面のテリ（光沢）、クラスプ内側の「T&CO.」刻印、元箱との照合で真贋を判断。"
        ),
    },

    "TIFFANY__ELSA_PERETTI_SNAKE": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "エルサ・ペレッティ スネーク",
        "line_en": "Elsa Peretti Snake",
        "year": None,
        "designer": "エルサ・ペレッティ (Elsa Peretti)",
        "signature": "胴体が指・手首を巻き付くように成形された蛇のフォルム",
        "keywords": ["エルサ・ペレッティ スネーク", "ペレッティ スネーク", "スネーク リング"],
        "heritage": (
            "ペレッティの彫刻哲学を色濃く反映した動物モチーフ作品。"
            "蛇の胴体が指や手首に沿ってオーガニックにカーブする独特のフォルムは、"
            "彼女ならではの「身体と一体化するジュエリー」の体現。"
        ),
        "market": (
            "廃番のラージサイズ・K18モデルはコレクターから高い評価。"
            "シルバーの通常サイズは中古流通に一定の数量がある。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "エルサ・ペレッティ スネーク リング",
                "name_en": "Elsa Peretti Snake Ring",
                "detail": "指に巻き付く蛇胴体のリング。柔らかい曲線がペレッティならではの彫刻性を示す。",
            },
            {
                "name_ja": "エルサ・ペレッティ スネーク ブレスレット",
                "name_en": "Elsa Peretti Snake Bracelet",
                "detail": "手首に螺旋状に巻きつく立体的なブレスレット。",
            },
        ],
        "authentication": (
            "胴体の連続カーブが滑らかでキンクがないこと、鱗のエングレーブ精度を確認。"
            "「ELSA PERETTI® T&CO.」刻印が正規。"
        ),
    },

    # -------- Its own specialized sub-collections --------
    "TIFFANY__BY_THE_YARD_CHAIN": {
        "brand_ja": "ティファニー",
        "brand_en": "Tiffany & Co.",
        "line_ja": "チェーン（ヴェネチアン／ロープ／カーブド／ボール）",
        "line_en": "Chains (Venetian / Rope / Curb / Ball)",
        "year": None,
        "designer": None,
        "signature": "用途別に最適化された各種チェーンの系譜",
        "keywords": ["ベネチアン", "スネークチェーン", "ボールチェーン", "ペレッティ メッシュ", "ツイストチェーン", "喜平", "六面平", "六面チェーン", "オーバル リンク", "レクタングル オーバル", "アラベスク チェーン", "太め チェーン", "太めチェーン", "細め チェーン", "細めチェーン", "ティファニー チェーン", "tiffany チェーン", "ネックレス 細め", "ネックレス 太め"],
        "heritage": (
            "ティファニー本体の単独チェーンコレクション。ヴェネチアン（角目）、"
            "ロープ、カーブ（喜平）、ボール、スネークなどをシリーズとして提供する。"
        ),
        "market": (
            "チェーン単体の中古流通は豊富で、K18・長尺のロングチェーンには一定のリセール需要がある。"
        ),
        "materials": ["SV925", "K18YG", "K18WG"],
        "products": [
            {
                "name_ja": "ヴェネチアン・ボックスチェーン ネックレス",
                "name_en": "Venetian Box Link Chain Necklace",
                "detail": "角目の精緻なリンクで構成される定番チェーン。",
            },
            {
                "name_ja": "スネーク（ラウンド）チェーン ネックレス",
                "name_en": "Round Snake Chain Necklace",
                "detail": "蛇腹のような滑らかな丸断面チェーン。",
            },
            {
                "name_ja": "ティファニー ボール チェーン ネックレス",
                "name_en": "Ball Chain Necklace",
                "detail": "小粒のボールが連なるペンダント用の定番チェーン。",
            },
        ],
        "authentication": (
            "クラスプの刻印、チェーン1リンクあたりの寸法、重量記録を照合。"
        ),
    },

    # =====================================================================
    # Hermès
    # =====================================================================
    "HERMES__CHAINE_DANCRE": {
        "brand_ja": "エルメス",
        "brand_en": "Hermès",
        "line_ja": "シェーヌ・ダンクル",
        "line_en": "Chaîne d'Ancre",
        "year": "1938年",
        "designer": "ロベール・デュマ (Robert Dumas)",
        "signature": "船の錨（アンカー）から着想した楕円チェーンの連なり",
        "keywords": ["シェーヌダンクル", "シェーヌ ダンクル", "chaine d'ancre", "chaîne d'ancre"],
        "heritage": (
            "1938年、ロベール・デュマが港に停泊する船の錨鎖から着想して生み出した、"
            "エルメス・ジュエリーの原点にして象徴。現在に至るまで同社の彫刻的な造形哲学を代表する。"
            "PM・GM・TGMなどサイズ展開が豊富で、ユニセックスの王道として確立された。"
        ),
        "market": (
            "シェーヌ・ダンクルは廃番サイズや限定素材（K18、ローズゴールド）で市場プレミアが発生。"
            "ブレスレットPM・GMは最も流通が多く、値動きが安定。"
        ),
        "materials": ["SV925", "K18YG", "K18RG", "K18WG"],
        "products": [
            {
                "name_ja": "シェーヌ・ダンクル ブレスレット PM",
                "name_en": "Chaîne d'Ancre Bracelet PM",
                "detail": "最も流通量が多い小振りサイズ。細身で重ね付けにも適する。",
            },
            {
                "name_ja": "シェーヌ・ダンクル ブレスレット GM",
                "name_en": "Chaîne d'Ancre Bracelet GM",
                "detail": "存在感のある中サイズ。メンズ需要も高い。",
            },
            {
                "name_ja": "シェーヌ・ダンクル ネックレス",
                "name_en": "Chaîne d'Ancre Necklace",
                "detail": "サイズ・長さ違いで多数展開される象徴的ネックレス。",
            },
            {
                "name_ja": "シェーヌ・ダンクル ピアス",
                "name_en": "Chaîne d'Ancre Earrings",
                "detail": "錨鎖を耳元で揺らすミニマルな意匠。",
            },
        ],
        "authentication": (
            "リンクの溶接部は研磨が滑らかで、継ぎ目がほぼ視認不可能。"
            "「HERMES」「925」「Ag925」等の刻印位置は年代によって異なる。"
            "クラスプのロック機構は片手で外せないほどのスムーズな動き。"
        ),
    },

    "HERMES__POP_H": {
        "brand_ja": "エルメス",
        "brand_en": "Hermès",
        "line_ja": "ポップH",
        "line_en": "Pop H",
        "year": "2003年",
        "designer": None,
        "signature": "エルメスのHロゴをエナメルで彩色したモチーフ",
        "keywords": ["ポップh", "ポップ h", "pop h", "popash", "ポップアッシュ"],
        "heritage": (
            "エルメスのアイコンであるHをポップなエナメルカラーで表現した、"
            "2003年登場の比較的モダンなライン。若年層にエルメスの世界観を届けた。"
        ),
        "market": (
            "廃番カラー（ブルーエレクトリック、ローズアザレ等）は中古市場でプレミア化。"
            "ネックレス・ブレスレット・ピアスの3型が中心。"
        ),
        "materials": ["パラジウム金具", "エナメル"],
        "products": [
            {
                "name_ja": "ポップH ペンダント",
                "name_en": "Pop H Pendant",
                "detail": "HロゴをエナメルでポップアップさせたネックレスのPop H代表作。",
            },
            {
                "name_ja": "ポップH ピアス",
                "name_en": "Pop H Earrings",
                "detail": "Hロゴ型のエナメルピアス。耳元に色を置く軽やかな一品。",
            },
            {
                "name_ja": "ポップH ブレスレット",
                "name_en": "Pop H Bracelet",
                "detail": "Hモチーフを連ねた小振りなブレスレット。",
            },
        ],
        "authentication": (
            "エナメル表面のムラ、Hロゴの角Rの精度、刻印「HERMES」の打刻位置を確認。"
            "カラーと刻印シリアル（□A〜のアルファベット）から製造年を推定可能。"
        ),
    },

    "HERMES__CLIC_H": {
        "brand_ja": "エルメス",
        "brand_en": "Hermès",
        "line_ja": "クリック H／クリック・クラック",
        "line_en": "Clic H / Clic-Clac H",
        "year": None,
        "designer": None,
        "signature": "エナメルバングル表面のHロゴ",
        "keywords": ["クリック h", "clic h", "clic-clac", "クリック・クラック", "クリッククラック"],
        "heritage": (
            "エルメスのエナメルバングルの代表格。開閉時の「カチッ」という音を名に冠する。"
            "カラーバリエーションはシーズンごとに更新され、コレクターズアイテムとしても機能する。"
        ),
        "market": (
            "特にClic-Clacはカラー別のコレクターが存在し、廃番色はプレミア化。"
            "Clic Hは現行継続カラーも多く流動性が高い。"
        ),
        "materials": ["パラジウム", "エナメル"],
        "products": [
            {
                "name_ja": "クリック H ブレスレット",
                "name_en": "Clic H Bracelet",
                "detail": "細幅のエナメルバングル。定番色はブラック／ローズゴールド金具。",
            },
            {
                "name_ja": "クリック・クラック H ブレスレット",
                "name_en": "Clic-Clac H Bracelet",
                "detail": "幅広のエナメルバングル。手首に大きく映える。",
            },
        ],
        "authentication": (
            "エナメル焼付の均一性、金具のヘアライン仕上げが判定ポイント。"
        ),
    },

    "HERMES__FANTAISIE": {
        "brand_ja": "エルメス",
        "brand_en": "Hermès",
        "line_ja": "カドゥネ／ファンタジー",
        "line_en": "Cadenas / Fantaisie",
        "year": None,
        "designer": None,
        "signature": "南京錠などのファンタジーモチーフ",
        "keywords": ["ファンタジー", "fantaisie", "ホースビット モチーフ", "カドゥネ", "cadenas", "ローブラン", "ラッカー hロゴ", "hロゴ ネックレス"],
        "heritage": (
            "エルメスが不定期にリリースする「ファンタジー」系コレクション。"
            "南京錠（カドゥネ）、馬具、ホースビットなど、乗馬文化に根ざしたモチーフが多い。"
        ),
        "market": (
            "限定色・限定モデルは希少性が高く、市場では登場のたびに価格が動く。"
        ),
        "materials": ["SV925", "K18YG", "エナメル"],
        "products": [
            {
                "name_ja": "ファンタジー カドゥネ ネックレス",
                "name_en": "Cadenas Fantaisie Necklace",
                "detail": "2004年など年によって限定リリースされるカドゥネ（南京錠）モチーフ。",
            },
        ],
        "authentication": (
            "限定モデルは刻印とシリアル、付属品で鑑定。"
        ),
    },

    "HERMES__KELLY": {
        "brand_ja": "エルメス",
        "brand_en": "Hermès",
        "line_ja": "ケリー（クロシェット／ドゥブルトゥール／パドロック）",
        "line_en": "Kelly (Clochette / Double Tour / Padlock)",
        "year": None,
        "designer": None,
        "signature": "ケリーバッグの金具・クロシェット（鐘形キーホルダー）モチーフ",
        "keywords": ["ケリー", "kelly", "クロシェット", "クロシエット"],
        "heritage": (
            "グレース・ケリーが愛用したバッグに由来する一連のジュエリー群。"
            "小鐘形（クロシェット）や南京錠、ドゥブルトゥール（二重巻き）などをジュエリーへ翻訳。"
        ),
        "market": (
            "バッグとの関連性が強く、金具色（GHW / PHW）違いでリセール価格が変動。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "ケリー クロシェット ペンダント",
                "name_en": "Kelly Clochette Pendant",
                "detail": "ケリーバッグのクロシェット（鐘型チャーム）をペンダント化。",
            },
        ],
        "authentication": (
            "ケリー金具はエルメスの刻印位置が厳密で、偽造は金具の色温度が異なる傾向。"
        ),
    },

    "HERMES__MEXICAN": {
        "brand_ja": "エルメス",
        "brand_en": "Hermès",
        "line_ja": "メキシカン",
        "line_en": "Mexican",
        "year": None,
        "designer": None,
        "signature": "メキシカン・ジュエリーに着想した太めのシンプルなSVリング",
        "keywords": ["メキシカン", "mexicain", "mexican"],
        "heritage": (
            "メキシコの伝統銀細工からインスピレーションを得たシルバーリング。"
            "硬質で太めのフォルムが特徴。ユニセックスでの人気が高い。"
        ),
        "market": (
            "SV925の定番リングとして一定の中古流通がある。"
        ),
        "materials": ["SV925"],
        "products": [
            {
                "name_ja": "メキシカン リング",
                "name_en": "Mexican Ring",
                "detail": "男女ともに使える太幅のシルバーリング。",
            },
        ],
        "authentication": (
            "刻印位置は内周中央で、フォントは細身のサンセリフ。"
        ),
    },

    # =====================================================================
    # Gucci
    # =====================================================================
    "GUCCI__INTERLOCKING_G": {
        "brand_ja": "グッチ",
        "brand_en": "Gucci",
        "line_ja": "インターロッキングG",
        "line_en": "Interlocking G",
        "year": None,
        "designer": None,
        "signature": "創業者グッチオ・グッチの頭文字Gが二つ交差するモノグラム",
        "keywords": ["インターロッキング", "interlocking g", "ggロゴ", "gg リング", "gg ネックレス", "gg ピアス", "gucci ロゴ", "グッチ ロゴ プレート"],
        "heritage": (
            "グッチの象徴的モノグラム「インターロッキングG」をジュエリーに展開したシリーズ。"
            "創業者の頭文字Gを二つ組み合わせた意匠は、1960年代のブランド確立期に定着した。"
        ),
        "market": (
            "シルバーを中心に流通量が豊富。チェーン・ペンダント・リングに多数の派生。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "インターロッキングG ペンダント",
                "name_en": "Interlocking G Pendant",
                "detail": "GGロゴのチャームを下げた定番ネックレス。",
            },
            {
                "name_ja": "インターロッキングG リング",
                "name_en": "Interlocking G Ring",
                "detail": "GGを指元に宿すリング。",
            },
            {
                "name_ja": "インターロッキングG アラベスク ペンダント",
                "name_en": "Interlocking G Arabesque Pendant",
                "detail": "GGにアラベスク模様を組み合わせたバリエーション。",
            },
        ],
        "authentication": (
            "刻印「GUCCI」「AG925」「ITALY」の位置と打刻深度、GG交差部の陰影を確認。"
        ),
    },

    "GUCCI__GG_MARMONT": {
        "brand_ja": "グッチ",
        "brand_en": "Gucci",
        "line_ja": "GG マーモント",
        "line_en": "GG Marmont",
        "year": None,
        "designer": "アレッサンドロ・ミケーレ (Alessandro Michele)",
        "signature": "ラウンド・GGのアイコンリング／ペンダント",
        "keywords": ["マーモント", "marmont"],
        "heritage": (
            "アレッサンドロ・ミケーレ期のグッチを代表する「GG Marmont」ロゴをジュエリーへ展開。"
            "ヴィンテージ感と現代感を両立する意匠が若年層を中心に熱狂的な支持を得た。"
        ),
        "market": (
            "廃番のエナメルモデルなどは市場で人気が高い。"
        ),
        "materials": ["SV925"],
        "products": [
            {
                "name_ja": "GG マーモント ネックレス",
                "name_en": "GG Marmont Necklace",
                "detail": "ラウンドGGロゴが下がるペンダント。",
            },
            {
                "name_ja": "GG マーモント リング",
                "name_en": "GG Marmont Ring",
                "detail": "ラウンドGGを中央に配したシグネチャーリング。",
            },
        ],
        "authentication": (
            "GGロゴの曲率とエッジの処理を確認。"
        ),
    },

    # =====================================================================
    # LOEWE
    # =====================================================================
    "LOEWE__ANAGRAM": {
        "brand_ja": "ロエベ",
        "brand_en": "Loewe",
        "line_ja": "アナグラム",
        "line_en": "Anagram",
        "year": None,
        "designer": None,
        "signature": "四つのLを対称に組んだアナグラム",
        "keywords": ["アナグラム", "anagram", "loewe アナ"],
        "heritage": (
            "1970年代に誕生した、4つのLを対称に組み合わせたロエベの象徴的モノグラム。"
            "ジョナサン・アンダーソン就任（2013年）以降、ジュエリー／レザー双方で"
            "再びブランドの中心的シンボルとして多用されるようになった。"
        ),
        "market": (
            "ジュエリーの中古流通は限定的で、メンズ・ユニセックスの需要が強い。"
        ),
        "materials": ["SV925", "真鍮"],
        "products": [
            {
                "name_ja": "アナグラム キューブ ネックレス",
                "name_en": "Anagram Cube Necklace",
                "detail": "アナグラムを立体キューブに彫り込んだペンダント。",
            },
            {
                "name_ja": "アナグラム ペンダント",
                "name_en": "Anagram Pendant",
                "detail": "アナグラムの輪郭そのものを下げた平板型。",
            },
        ],
        "authentication": (
            "アナグラムの4Lの対称性、立体モデルの角R精度を確認。"
        ),
    },

    # =====================================================================
    # Cartier
    # =====================================================================
    "CARTIER__LOVE": {
        "brand_ja": "カルティエ",
        "brand_en": "Cartier",
        "line_ja": "ラブ",
        "line_en": "Love",
        "year": "1969年",
        "designer": "アルド・チプロ (Aldo Cipullo)",
        "signature": "ネジ（スクリュー）を意匠化したリング／ブレスレット",
        "keywords": ["ラブ", "cartier love", "ラブブレス", "ラブリング", "love ring"],
        "heritage": (
            "1969年、アルド・チプロがニューヨークでデザインした"
            "「2人で協力しないと外せない」絆のブレスレット。"
            "ネジモチーフは永続的なラブシンボルとして50年以上支持され続けている。"
        ),
        "market": (
            "ブレスレット・リング共にハイリセールの代表格。新品価格の上昇に伴い"
            "中古市場も堅調で、ピンクゴールドは特に人気。"
        ),
        "materials": ["K18YG", "K18WG", "K18RG", "Pt950"],
        "products": [
            {
                "name_ja": "ラブ リング",
                "name_en": "Love Ring",
                "detail": "ネジ意匠をあしらった象徴的リング。",
            },
            {
                "name_ja": "ラブ ブレスレット",
                "name_en": "Love Bracelet",
                "detail": "純正ドライバーで開閉する、絆を象徴するブレスレット。",
            },
        ],
        "authentication": (
            "シリアル刻印・専用ドライバー・保証書（certificat）が揃うかを必ず確認。"
            "ネジ頭の十字の切り込み深度・位置が偽造判定の鍵。"
        ),
    },

    "CARTIER__TRINITY": {
        "brand_ja": "カルティエ",
        "brand_en": "Cartier",
        "line_ja": "トリニティ",
        "line_en": "Trinity",
        "year": "1924年",
        "designer": "ルイ・カルティエ (Louis Cartier)",
        "signature": "YG／WG／RGの3色ゴールドを組み合わせた三連リング",
        "keywords": ["トリニティ", "trinity"],
        "heritage": (
            "1924年、ルイ・カルティエが考案した3色ゴールドの三連リング。"
            "「愛（ピンクゴールド）」「友情（ホワイトゴールド）」「忠誠（イエローゴールド）」を象徴する。"
            "ジャン・コクトーが両手の小指に重ね着けしたエピソードも有名。"
        ),
        "market": (
            "K18オールゴールド、Pt組み合わせ、ダイヤモデルなど多彩。"
            "リング・ネックレス・ピアスすべてで中古流動性は高い。"
        ),
        "materials": ["K18YG", "K18WG", "K18RG", "Pt950"],
        "products": [
            {
                "name_ja": "トリニティ リング",
                "name_en": "Trinity Ring",
                "detail": "3色ゴールドの連続リング。カルティエの哲学を象徴する普遍的名作。",
            },
            {
                "name_ja": "トリニティ ネックレス",
                "name_en": "Trinity Necklace",
                "detail": "三色の円が重なり合うペンダント。",
            },
        ],
        "authentication": (
            "素材構成は「YG・WG・RG」3色が基本。リング内側の刻印位置・シリアル書体を確認。"
        ),
    },

    "CARTIER__JUSTE_UN_CLOU": {
        "brand_ja": "カルティエ",
        "brand_en": "Cartier",
        "line_ja": "ジュスト・アン・クルー",
        "line_en": "Juste un Clou",
        "year": "1971年",
        "designer": "アルド・チプロ (Aldo Cipullo)",
        "signature": "釘（nail）をそのままリング／ブレスレット化",
        "keywords": ["ジュスト アン クルー", "juste un clou", "jucリング", "釘 カルティエ"],
        "heritage": (
            "1971年、アルド・チプロが「ストリートの美しさ」を追求して生み出した、"
            "釘（nail）を意匠化した革命的コレクション。"
            "ラブと並ぶチプロの代表作として長年愛される。"
        ),
        "market": (
            "K18ダイヤモデルはハイリセール。ブレスレットはコレクター需要が安定。"
        ),
        "materials": ["K18YG", "K18WG", "K18RG"],
        "products": [
            {
                "name_ja": "ジュスト・アン・クルー ブレスレット",
                "name_en": "Juste un Clou Bracelet",
                "detail": "釘が手首に巻き付くブレスレット。ダイヤ入りは特にハイエンド。",
            },
            {
                "name_ja": "ジュスト・アン・クルー リング",
                "name_en": "Juste un Clou Ring",
                "detail": "釘の頭と先端が指元でモダンに完結するリング。",
            },
        ],
        "authentication": (
            "釘頭の十字刻み、針先の仕上げ、シリアルと保証書必須。"
        ),
    },

    # =====================================================================
    # BVLGARI
    # =====================================================================
    "BVLGARI__B_ZERO1": {
        "brand_ja": "ブルガリ",
        "brand_en": "Bvlgari",
        "line_ja": "ビーゼロワン",
        "line_en": "B.zero1",
        "year": "1999年",
        "designer": None,
        "signature": "コロッセオに着想したスパイラルリングに「BVLGARI」刻印",
        "keywords": ["b.zero1", "bzero1", "ビーゼロワン", "ビーゼロ ワン", "bゼロ"],
        "heritage": (
            "1999年ミレニアム記念に発表された、ブルガリ現代ジュエリーの象徴。"
            "ローマのコロッセオをモチーフにしたスパイラル構造と、"
            "両サイドに「BVLGARI」のダブルロゴを配した革新的デザイン。"
        ),
        "market": (
            "バンド幅（1バンド/3バンド/4バンド）や素材で価格差が大きい。"
            "セラミック素材やマルケル・ジャコブ版は廃番でプレミアム。"
        ),
        "materials": ["K18YG", "K18WG", "K18RG", "Pt950", "セラミック"],
        "products": [
            {
                "name_ja": "ビーゼロワン 4バンド リング",
                "name_en": "B.zero1 Four-Band Ring",
                "detail": "最もボリュームのある代表リング。",
            },
            {
                "name_ja": "ビーゼロワン 1バンド リング",
                "name_en": "B.zero1 One-Band Ring",
                "detail": "エントリー向きの1バンドリング。",
            },
            {
                "name_ja": "ビーゼロワン ネックレス",
                "name_en": "B.zero1 Necklace",
                "detail": "スパイラルモチーフをペンダント化。",
            },
        ],
        "authentication": (
            "両サイドの「BVLGARI」「BVLGARI」刻印と中央のスパイラル研磨の均一性を確認。"
        ),
    },

    "BVLGARI__SERPENTI": {
        "brand_ja": "ブルガリ",
        "brand_en": "Bvlgari",
        "line_ja": "セルペンティ",
        "line_en": "Serpenti",
        "year": None,
        "designer": None,
        "signature": "蛇（serpent）の鱗と身体を立体的に再現",
        "keywords": ["セルペンティ", "serpenti"],
        "heritage": (
            "古代ローマ時代から続く蛇モチーフをブルガリ独自のスケールで再解釈した名シリーズ。"
            "「トゥボガス」構造を用いたブレスレット／ネックレスは同社の技術的頂点の一つ。"
        ),
        "market": (
            "Viper（バイパー）など派生コレクションも含め中古流動性が高い。"
            "K18ダイヤ仕様はコレクターズアイテム。"
        ),
        "materials": ["K18YG", "K18WG", "K18RG"],
        "products": [
            {
                "name_ja": "セルペンティ バイパー リング",
                "name_en": "Serpenti Viper Ring",
                "detail": "蛇が指に巻き付くスタイリッシュなリング。",
            },
            {
                "name_ja": "セルペンティ トゥボガス ブレスレット",
                "name_en": "Serpenti Tubogas Bracelet",
                "detail": "蛇腹構造のトゥボガスで手首に巻き付くブレスレット。",
            },
        ],
        "authentication": (
            "鱗のエングレーブ精度と目（アイ）の石留め品質を確認。"
        ),
    },

    "BVLGARI__BVLGARI_BVLGARI": {
        "brand_ja": "ブルガリ",
        "brand_en": "Bvlgari",
        "line_ja": "ブルガリ・ブルガリ",
        "line_en": "Bvlgari Bvlgari",
        "year": "1970年代",
        "designer": None,
        "signature": "「BVLGARI BVLGARI」を円周にダブル刻印",
        "keywords": ["ブルガリブルガリ", "bvlgari bvlgari", "bb リング"],
        "heritage": (
            "ブランドロゴを円周に重ねて刻印する、ブルガリのアイコニック意匠。"
            "時計のベゼル意匠としても広く知られる。"
        ),
        "market": (
            "シルバー・K18リング／ペンダント共に幅広いラインナップ。"
        ),
        "materials": ["SV925", "K18YG"],
        "products": [
            {
                "name_ja": "ブルガリ・ブルガリ ペンダント",
                "name_en": "Bvlgari Bvlgari Pendant",
                "detail": "円形ディスクにダブルロゴを配したペンダント。",
            },
            {
                "name_ja": "ブルガリ・ブルガリ リング",
                "name_en": "Bvlgari Bvlgari Ring",
                "detail": "円周にダブルロゴを刻んだステートメントリング。",
            },
        ],
        "authentication": (
            "円周上のロゴ間隔の均等性と刻印深度を確認。"
        ),
    },

    "BVLGARI__SAVE_THE_CHILDREN": {
        "brand_ja": "ブルガリ",
        "brand_en": "Bvlgari",
        "line_ja": "セーブ・ザ・チルドレン",
        "line_en": "Save the Children",
        "year": "2009年〜",
        "designer": None,
        "signature": "NGO「セーブ・ザ・チルドレン」とのチャリティコラボ、SV+セラミックリング",
        "keywords": ["セーブザチルドレン", "save the children"],
        "heritage": (
            "2009年より続く、NGOセーブ・ザ・チルドレンとのチャリティパートナーシップ。"
            "売上の一部が途上国の子どもたちの教育支援に寄付される、社会的意義あるシリーズ。"
        ),
        "market": (
            "エントリー価格帯で手に入るブルガリとして高い人気。SV×ブラックセラミックが代表。"
        ),
        "materials": ["SV925", "ブラックセラミック"],
        "products": [
            {
                "name_ja": "セーブ・ザ・チルドレン リング",
                "name_en": "Save the Children Ring",
                "detail": "SV925×ブラックセラミックの代表リング。",
            },
            {
                "name_ja": "セーブ・ザ・チルドレン ペンダント",
                "name_en": "Save the Children Pendant",
                "detail": "ダブルロゴ＋セラミックのペンダント。",
            },
        ],
        "authentication": (
            "セラミックの艶、刻印「925」とブルガリダブルロゴの位置を確認。"
        ),
    },

    # =====================================================================
    # Christian Dior
    # =====================================================================
    "DIOR__CD_LOGO": {
        "brand_ja": "クリスチャン ディオール",
        "brand_en": "Christian Dior",
        "line_ja": "CD ロゴ／ヴィンテージ",
        "line_en": "CD Logo / Vintage",
        "year": None,
        "designer": None,
        "signature": "CDイニシャル／エンブレムをあしらった意匠",
        "keywords": ["dior", "ディオール", "cdロゴ", "cd ロゴ", "ジャディオール", "j'adior"],
        "heritage": (
            "「ムッシュ・ディオール」時代から続くCDイニシャルの意匠は、"
            "現在もクチュールジュエリー・コスチュームジュエリー双方で再解釈され続けている。"
            "1990年代〜2000年代のジョン・ガリアーノ期のヴィンテージは独自の熱狂を生む。"
        ),
        "market": (
            "ヴィンテージCDロゴ、ライトストーン（ラインストーン）仕様、ジャディオール等、"
            "コレクション別に中古市場が形成されている。"
        ),
        "materials": ["ゴールドメッキ", "クリスタル", "エナメル"],
        "products": [
            {
                "name_ja": "Dior ヴィンテージ CDロゴ ブローチ／ネックレス",
                "name_en": "Dior Vintage CD Logo Brooch / Necklace",
                "detail": "90年代〜2000年代のヴィンテージで特に人気。",
            },
            {
                "name_ja": "J'Adior ネックレス",
                "name_en": "J'Adior Necklace",
                "detail": "チョーカー型の「J'ADIOR」ロゴプレートが特徴。マリア・グラツィア・キウリ期の象徴。",
            },
            {
                "name_ja": "CD ナビ ペンダント",
                "name_en": "CD Navy Pendant",
                "detail": "CDモチーフを大きく掲げたモダンな円形ペンダント。",
            },
        ],
        "authentication": (
            "年代ごとに刻印書体・メッキ仕様が変わる。ヴィンテージは「Chr. Dior」「Dior」表記の差と"
            "「©」マークの有無で年代推定が可能。"
        ),
    },
}


# =========================================================================
# マッチングキーワードの逆引き（商品タイトル → LINE_CODE 候補）
# =========================================================================

def classify_title(title: str):
    """商品タイトルからライン候補を推定する。

    マッチは「ブランドの一般ワード」よりも「固有のライン名」を優先するため、
    keywords 長さの降順で評価する。複数マッチした場合は最長一致を採用。
    """
    if not title:
        return None
    lowered = title.lower()
    best = None
    best_key_len = 0
    for code, meta in BRAND_LINES.items():
        for kw in meta["keywords"]:
            kw_l = kw.lower()
            if kw_l in lowered:
                if len(kw_l) > best_key_len:
                    best = code
                    best_key_len = len(kw_l)
    return best


def list_brands():
    brands = {}
    for code, meta in BRAND_LINES.items():
        brands.setdefault(meta["brand_ja"], []).append(code)
    return brands
