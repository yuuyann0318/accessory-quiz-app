# -*- coding: utf-8 -*-
"""
💎 アクセサリー・クイズ図鑑

UIデザイン指針：
- デザイン4原則（近接・整列・反復・対比）に準拠
- 配色は「無彩色 + 2色」のシンプル構成
    ・無彩色: クリーム白、ウォームグレー、チャコール
    ・アクセント1（色相≒10°のローズテラコッタ）= メインCTA
    ・アクセント2（色相≒150°のセージグリーン）= 正解・安心
- リテラシー低めの層でも迷わない、やさしい情報設計
"""

from __future__ import annotations
import io
import re
import unicodedata
from typing import List, Optional, Tuple

import pandas as pd
import streamlit as st

from data.brand_database import BRAND_LINES
from data.quiz_engine import (
    build_price_stats,
    build_quizzable_pool,
    build_report_markdown,
    generate_quiz,
    search_lines,
)
from data.sample_sales import get_sample_sales


# =========================================================================
# 共通ユーティリティ
# =========================================================================
def _strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def _build_brand_tokens() -> list:
    tokens = set()
    for meta in BRAND_LINES.values():
        if meta.get("brand_ja"):
            tokens.add(meta["brand_ja"])
        if meta.get("brand_en"):
            en = meta["brand_en"]
            tokens.add(en)
            tokens.add(_strip_accents(en))
            first = en.split(" ")[0].split("&")[0].strip().rstrip(".,")
            if first and len(first) >= 4:
                tokens.add(first)
                tokens.add(_strip_accents(first))
    return sorted(tokens, key=len, reverse=True)


_BRAND_TOKENS = _build_brand_tokens()


def mask_brand_names(text: str) -> str:
    for tok in _BRAND_TOKENS:
        text = re.compile(re.escape(tok), re.IGNORECASE).sub("■■■", text)
    return text


# =========================================================================
# ページ設定
# =========================================================================
st.set_page_config(
    page_title="アクセサリー・クイズ図鑑",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        "About": "アクセサリーのブランドとラインを学べる、やさしい学習アプリです。",
    },
)


# =========================================================================
# グローバルCSS（デザインシステム）
# =========================================================================
def render_css():
    st.markdown("""
<style>
/* -------- デザイントークン -------- */
:root {
    /* 無彩色（ベース） */
    --bg-body:        #FAF8F5;
    --bg-surface:     #FFFFFF;
    --bg-muted:       #F2EEE8;
    --bg-subtle:      #F7F4EF;
    --border-subtle:  #E4DED5;
    --border-soft:    #EFEAE2;
    --text-strong:    #2A2622;
    --text-body:      #4A433D;
    --text-muted:     #8A827A;
    --text-hint:      #B4AEA5;

    /* アクセント1：ローズテラコッタ（暖色、色相≒10°） */
    --accent-1:       #C78873;
    --accent-1-strong:#B47661;
    --accent-1-soft:  #F5E6DF;
    --accent-1-ink:   #7A4A3C;

    /* アクセント2：セージグリーン（寒色、色相≒150°） */
    --accent-2:       #7D9A7C;
    --accent-2-strong:#658562;
    --accent-2-soft:  #E5EDDF;
    --accent-2-ink:   #3D5A3D;

    /* 半径・影 */
    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 20px;
    --shadow-sm: 0 1px 2px rgba(42, 38, 34, 0.05);
    --shadow-md: 0 4px 14px rgba(42, 38, 34, 0.06);
}

/* -------- 全体 -------- */
html, body, [class*="css"] {
    font-family: "Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP",
                 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    color: var(--text-body);
}
.stApp { background: var(--bg-body); }
.main .block-container {
    padding-top: 1.2rem;
    padding-bottom: 4rem;
    max-width: 1100px;
}

/* 見出し */
h1, h2, h3, h4 {
    color: var(--text-strong);
    letter-spacing: -0.01em;
    font-feature-settings: "palt";
}
h1 { font-weight: 700; }
h2 { font-weight: 700; margin-top: 1.4em; }
h3 { font-weight: 600; }

/* 段落 */
p { color: var(--text-body); line-height: 1.8; }

/* リンク */
a { color: var(--accent-1-strong); text-decoration: none; border-bottom: 1px dotted var(--accent-1); }
a:hover { color: var(--accent-1); }

/* -------- ヒーロー -------- */
.hero {
    background: linear-gradient(135deg, var(--accent-1-soft) 0%, #FDF7F3 100%);
    border: 1px solid var(--border-soft);
    border-radius: var(--radius-lg);
    padding: 32px 36px;
    margin-bottom: 24px;
}
.hero__eyebrow {
    display: inline-block;
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--accent-1-ink);
    background: white;
    padding: 4px 12px;
    border-radius: 999px;
    letter-spacing: 0.08em;
    margin-bottom: 10px;
}
.hero__title {
    font-size: 2rem;
    font-weight: 700;
    color: var(--text-strong);
    margin: 0 0 8px 0;
    letter-spacing: -0.02em;
}
.hero__title .emoji { margin-right: 8px; }
.hero__lead {
    font-size: 1rem;
    color: var(--text-body);
    margin: 0 0 20px 0;
    line-height: 1.7;
}

/* ステップカード */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 8px; }
.step {
    background: var(--bg-surface);
    border: 1px solid var(--border-soft);
    border-radius: var(--radius-md);
    padding: 14px 16px;
    display: flex; align-items: center; gap: 12px;
}
.step__num {
    flex-shrink: 0;
    width: 28px; height: 28px;
    border-radius: 999px;
    background: var(--accent-1);
    color: white;
    font-weight: 700;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.85rem;
}
.step__text { font-size: 0.85rem; color: var(--text-body); line-height: 1.5; }

/* -------- タブ -------- */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: var(--bg-muted);
    padding: 6px;
    border-radius: var(--radius-md);
    border: 1px solid var(--border-soft);
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 10px;
    padding: 10px 18px;
    color: var(--text-muted);
    font-weight: 600;
    font-size: 0.92rem;
    border: none;
}
.stTabs [aria-selected="true"] {
    background: var(--bg-surface) !important;
    color: var(--text-strong) !important;
    box-shadow: var(--shadow-sm);
}
.stTabs [data-baseweb="tab-panel"] { padding-top: 20px; }

/* -------- カード（汎用） -------- */
.card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 24px 28px;
    box-shadow: var(--shadow-sm);
    margin-bottom: 16px;
}
.card--soft { background: var(--bg-subtle); box-shadow: none; }

/* セクションラベル */
.section-label {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    color: var(--accent-2-ink);
    background: var(--accent-2-soft);
    padding: 4px 10px;
    border-radius: 6px;
    letter-spacing: 0.08em;
    margin-bottom: 10px;
    text-transform: uppercase;
}

/* -------- クイズ問題カード -------- */
.quiz-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-left: 5px solid var(--accent-2);
    border-radius: var(--radius-md);
    padding: 24px 28px;
    margin: 12px 0 20px 0;
    box-shadow: var(--shadow-sm);
}
.quiz-card__label {
    font-size: 0.75rem; font-weight: 700;
    color: var(--accent-2-ink);
    letter-spacing: 0.1em;
    margin-bottom: 8px;
}
.quiz-card__title {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text-strong);
    line-height: 1.65;
    margin: 0;
    word-break: break-word;
}
.quiz-card__price {
    display: inline-block;
    margin-top: 14px;
    padding: 6px 14px;
    background: var(--accent-1-soft);
    color: var(--accent-1-ink);
    border-radius: 999px;
    font-weight: 700;
    font-size: 0.9rem;
}

.quiz-prompt {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--text-strong);
    text-align: center;
    margin: 18px 0 14px 0;
}

/* -------- ボタン（Streamlit上書き） -------- */
.stButton > button {
    background: var(--bg-surface);
    color: var(--text-strong);
    border: 1.5px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 14px 18px;
    font-weight: 600;
    font-size: 0.98rem;
    min-height: 56px;
    transition: all 0.15s ease;
    box-shadow: var(--shadow-sm);
    line-height: 1.4;
}
.stButton > button:hover:not(:disabled) {
    border-color: var(--accent-1);
    background: var(--accent-1-soft);
    color: var(--accent-1-ink);
    transform: translateY(-1px);
    box-shadow: var(--shadow-md);
}
.stButton > button:focus:not(:disabled) {
    outline: 3px solid var(--accent-1-soft);
    outline-offset: 1px;
}
.stButton > button:disabled {
    opacity: 0.85;
    cursor: not-allowed;
}
/* プライマリボタン（WCAG AA確保のため --accent-1-strong を使用） */
.stButton > button[kind="primary"] {
    background: var(--accent-1-strong);
    color: white;
    border-color: var(--accent-1-strong);
    font-weight: 700;
}
.stButton > button[kind="primary"]:hover:not(:disabled) {
    background: #9A6651;
    color: white;
    border-color: #9A6651;
    transform: translateY(-1px);
}

/* -------- 結果バナー -------- */
.result-banner {
    border-radius: var(--radius-md);
    padding: 18px 22px;
    margin: 14px 0 4px 0;
    display: flex; align-items: center; gap: 14px;
}
.result-banner--correct {
    background: var(--accent-2-soft);
    border: 1px solid var(--accent-2);
    color: var(--accent-2-ink);
}
.result-banner--wrong {
    background: #FCEDE7;
    border: 1px solid #E8B3A3;
    color: #8C4838;
}
.result-banner__icon {
    font-size: 1.8rem;
    flex-shrink: 0;
}
.result-banner__text { flex: 1; }
.result-banner__headline { font-size: 1.1rem; font-weight: 700; margin: 0 0 4px 0; }
.result-banner__answer { font-size: 0.95rem; margin: 0; }
.result-banner__answer b { color: inherit; }

/* -------- スコア表示（サイドバー） -------- */
.score-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 18px 20px;
    text-align: center;
    box-shadow: var(--shadow-sm);
}
.score-card__label {
    font-size: 0.75rem; font-weight: 700;
    color: var(--text-muted);
    letter-spacing: 0.1em;
    margin-bottom: 6px;
}
.score-card__value {
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--text-strong);
    line-height: 1;
}
.score-card__divider { color: var(--text-hint); }
.score-card__rate {
    font-size: 1rem;
    font-weight: 700;
    color: var(--accent-2);
    margin-top: 4px;
}

/* -------- 検索サジェスト -------- */
.suggest-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0 12px 0; }
.suggest-label {
    font-size: 0.8rem; color: var(--text-muted); margin-right: 4px;
    display: inline-flex; align-items: center;
}

/* -------- コレクション図鑑カード -------- */
.catalog-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 12px;
    margin: 8px 0 16px 0;
}
.line-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 16px 18px;
    transition: all 0.15s ease;
}
.line-card:hover { border-color: var(--accent-1); box-shadow: var(--shadow-md); }
.line-card__line {
    font-size: 1rem; font-weight: 700; color: var(--text-strong);
    margin: 0 0 4px 0;
}
.line-card__en { font-size: 0.8rem; color: var(--text-muted); margin: 0 0 8px 0; }
.line-card__meta { font-size: 0.78rem; color: var(--text-muted); }

/* ブランドセクション見出し */
.brand-section {
    display: flex; align-items: baseline; gap: 12px;
    margin: 24px 0 14px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-soft);
}
.brand-section__name {
    font-size: 1.3rem; font-weight: 700; color: var(--text-strong); margin: 0;
}
.brand-section__count {
    font-size: 0.8rem; color: var(--text-muted);
    background: var(--bg-muted); padding: 3px 10px; border-radius: 999px;
}

/* -------- データカード -------- */
.metric-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 18px 20px;
    text-align: left;
    box-shadow: var(--shadow-sm);
}
.metric-card__label {
    font-size: 0.78rem; font-weight: 700;
    color: var(--text-muted);
    letter-spacing: 0.06em;
    margin-bottom: 6px;
}
.metric-card__value {
    font-size: 1.8rem; font-weight: 700; color: var(--text-strong);
    line-height: 1; margin-bottom: 4px;
}
.metric-card__hint { font-size: 0.8rem; color: var(--text-muted); }

/* -------- フッター -------- */
.footer {
    margin-top: 48px;
    padding: 18px;
    text-align: center;
    font-size: 0.78rem;
    color: var(--text-muted);
    line-height: 1.7;
}

/* エクスパンダ調整 */
div[data-testid="stExpander"] {
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    background: var(--bg-surface);
    box-shadow: none;
}
div[data-testid="stExpander"] summary { font-weight: 600; color: var(--text-strong); }

/* ラジオ・スライダー */
.stRadio [role="radiogroup"] { gap: 6px; }
.stSlider { padding-top: 4px; }

/* file_uploader */
[data-testid="stFileUploader"] section {
    background: var(--bg-subtle);
    border: 1.5px dashed var(--border-subtle);
    border-radius: var(--radius-md);
}

/* テキスト入力 */
.stTextInput input {
    border: 1.5px solid var(--border-subtle) !important;
    border-radius: var(--radius-md) !important;
    padding: 12px 16px !important;
    font-size: 1rem !important;
}
.stTextInput input:focus {
    border-color: var(--accent-1) !important;
    box-shadow: 0 0 0 3px var(--accent-1-soft) !important;
}

/* サイドバー */
[data-testid="stSidebar"] {
    background: var(--bg-subtle);
    border-right: 1px solid var(--border-soft);
}
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
    color: var(--text-strong);
}

/* -------- レポートHTMLテーブル（生HTMLで出力／ReactのDOM管理外） -------- */
.report-table-wrap {
    width: 100%;
    overflow-x: auto;
    margin: 12px 0 20px 0;
}
.report-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    border: 1px solid var(--border-soft);
    border-radius: var(--radius-md);
    overflow: hidden;
    background: var(--bg-surface);
    font-size: 0.9rem;
}
.report-table thead th {
    background: var(--bg-muted);
    color: var(--text-strong);
    font-weight: 700;
    font-size: 0.82rem;
    padding: 12px 14px;
    text-align: left;
    border-bottom: 1px solid var(--border-subtle);
    letter-spacing: 0.02em;
}
.report-table thead th.col-link { text-align: center; width: 88px; }
.report-table thead th.col-name { width: 30%; }
.report-table thead th.col-detail { width: auto; }
.report-table tbody td {
    padding: 12px 14px;
    border-bottom: 1px solid var(--border-soft);
    font-size: 0.9rem;
    vertical-align: top;
    line-height: 1.65;
    color: var(--text-body);
}
.report-table tbody tr:last-child td { border-bottom: none; }
.report-table tbody tr:hover td { background: var(--bg-subtle); }
.report-table td.col-link { text-align: center; white-space: nowrap; }
.report-table td.col-link a {
    display: inline-block;
    padding: 6px 10px;
    background: var(--accent-1-soft);
    color: var(--accent-1-ink);
    border: 1px solid transparent;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 700;
    text-decoration: none;
    transition: all 0.15s ease;
}
.report-table td.col-link a:hover {
    background: var(--accent-1);
    color: white;
    border-color: var(--accent-1);
}
.report-table td.col-name strong {
    color: var(--text-strong);
    font-weight: 700;
    display: block;
    line-height: 1.45;
}
.report-table td.col-name .en {
    display: block;
    margin-top: 3px;
    font-size: 0.78rem;
    color: var(--text-muted);
    font-style: italic;
}
@media (max-width: 768px) {
    .report-table { font-size: 0.85rem; }
    .report-table thead th, .report-table tbody td { padding: 10px 8px; }
    .report-table thead th.col-link, .report-table td.col-link { width: 56px; padding: 8px 4px; }
    .report-table td.col-link a { padding: 4px 6px; font-size: 0.72rem; }
}

/* Streamlit の default タグ（価格ラベル等）微調整 */
.stAlert { border-radius: var(--radius-md); }

/* モバイル */
@media (max-width: 768px) {
    .steps { grid-template-columns: 1fr; }
    .hero { padding: 22px 20px; }
    .hero__title { font-size: 1.5rem; }
    .main .block-container { padding-left: 1rem; padding-right: 1rem; }
}
</style>
""", unsafe_allow_html=True)


# =========================================================================
# CSVローダー（変更なし）
# =========================================================================
MERCARI_TITLE_CANDIDATES = ["タイトル", "title", "商品名"]
MERCARI_PRICE_CANDIDATES = ["商品代金", "販売金額", "価格", "売上金額", "price"]


def parse_price(val) -> Optional[int]:
    if val is None:
        return None
    try:
        if isinstance(val, (int, float)):
            return int(val)
        s = str(val).replace(",", "").replace("¥", "").replace("円", "").strip()
        if not s or s == "-":
            return None
        return int(float(s))
    except (ValueError, TypeError):
        return None


def read_mercari_csv(file_bytes: bytes) -> Tuple[List[Tuple[str, int]], str]:
    errors = []
    for enc in ("utf-8-sig", "utf-8", "cp932", "shift_jis"):
        try:
            df = pd.read_csv(io.BytesIO(file_bytes), encoding=enc)
            title_col = next((c for c in df.columns if c.strip() in MERCARI_TITLE_CANDIDATES), None)
            price_col = next((c for c in df.columns if c.strip() in MERCARI_PRICE_CANDIDATES), None)
            if title_col is None or price_col is None:
                if len(df.columns) >= 2:
                    title_col = df.columns[0]
                    price_col = df.columns[1]
                else:
                    raise ValueError("タイトル列／価格列が見つかりません")
            rows = []
            for _, row in df.iterrows():
                t = row[title_col]
                p = parse_price(row[price_col])
                if isinstance(t, str) and p is not None:
                    rows.append((t.strip(), p))
            if rows:
                return rows, enc
        except Exception as e:  # noqa: BLE001
            errors.append(f"{enc}: {e}")
            continue
    raise ValueError("CSVを読み込めませんでした。詳細: " + " / ".join(errors))


# =========================================================================
# セッションステート
# =========================================================================
def init_state():
    defaults = {
        "sales_data": None,
        "sales_source": "サンプル販売データ",
        "quiz_mode": "line",
        "num_choices": 4,
        "current_quiz": None,
        "answered": False,
        "user_answer": None,
        "score": 0,
        "total": 0,
        "asked_codes": set(),
        "avoid_repeat": True,
        "search_input": "",
        "pending_search_kw": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
    if st.session_state.sales_data is None:
        st.session_state.sales_data = get_sample_sales()


init_state()
render_css()


# =========================================================================
# サイドバー（設定 + スコア）
# =========================================================================
with st.sidebar:
    st.markdown("### 💎 メニュー")

    # スコアカード
    score, total = st.session_state.score, st.session_state.total
    rate = int(score / total * 100) if total else 0
    st.markdown(f"""
<div class="score-card">
    <div class="score-card__label">🎯 あなたのスコア</div>
    <div class="score-card__value">{score}<span class="score-card__divider"> / </span>{total}</div>
    <div class="score-card__rate">正解率 {rate}%</div>
</div>
""", unsafe_allow_html=True)

    st.write("")
    if st.button("🔄 スコアをリセット", use_container_width=True, key="btn_reset_score"):
        st.session_state.score = 0
        st.session_state.total = 0
        st.session_state.asked_codes = set()
        st.session_state.current_quiz = None
        st.session_state.answered = False
        st.rerun()

    st.markdown("---")

    with st.expander("🎛️ クイズ設定", expanded=False):
        mode_label = st.radio(
            "どちらを当てる？",
            ["🏷️ ライン名を当てる（上級）", "🎩 ブランドを当てる（やさしい）"],
            index=0,
            key="radio_mode",
        )
        st.session_state.quiz_mode = "line" if "ライン" in mode_label else "brand"
        st.session_state.num_choices = st.slider("選択肢の数", 3, 6, 4, key="slider_choices")
        st.session_state.avoid_repeat = st.checkbox(
            "同じ問題が続けて出ないようにする",
            value=True, key="chk_avoid_repeat",
        )

    with st.expander("📂 新しい販売データを追加する", expanded=False):
        st.caption(
            "メルカリの「販売済みCSV」をドロップするだけ！"
            "文字コードは自動判別（UTF-8／UTF-8 BOM／Shift_JIS／CP932）。"
        )
        uploaded = st.file_uploader(
            "CSVファイルを選択",
            type=["csv"],
            label_visibility="collapsed",
            key="uploader",
        )
        if uploaded is not None:
            try:
                rows, enc = read_mercari_csv(uploaded.read())
                st.session_state.sales_data = rows
                st.session_state.sales_source = f"{uploaded.name}"
                st.success(f"✅ 読込成功：{len(rows)}件")
            except Exception as e:
                st.error(f"❌ 読み込み失敗: {e}")

        if st.button("↺ サンプルに戻す", use_container_width=True, key="btn_reset_data"):
            st.session_state.sales_data = get_sample_sales()
            st.session_state.sales_source = "サンプル販売データ"
            st.session_state.current_quiz = None
            st.session_state.answered = False
            st.rerun()

        st.caption(
            f"現在のデータ：**{st.session_state.sales_source}**　"
            f"({len(st.session_state.sales_data)}件)"
        )

    st.markdown("---")
    st.caption(
        "💡 **使い方のヒント**\n\n"
        "まずは [🎮 クイズで遊ぶ] から！正解すると、そのブランドの"
        "くわしい解説が読めます。"
    )


# =========================================================================
# ヒーローヘッダー
# =========================================================================
st.markdown(f"""
<div class="hero">
    <span class="hero__eyebrow">ACCESSORY QUIZ STUDIO</span>
    <h1 class="hero__title"><span class="emoji">💎</span>アクセサリー・クイズ図鑑</h1>
    <p class="hero__lead">
        メルカリの出品タイトルから、ブランドとコレクションの名前をあてる学習アプリです。<br>
        正解すると、そのアクセサリーのくわしい解説が読めます。くり返し遊んで、名品を見分ける目を育てましょう。
    </p>
    <div class="steps">
        <div class="step">
            <div class="step__num">1</div>
            <div class="step__text">出題された商品タイトルを見ます</div>
        </div>
        <div class="step">
            <div class="step__num">2</div>
            <div class="step__text">あてはまる選択肢をタップします</div>
        </div>
        <div class="step">
            <div class="step__num">3</div>
            <div class="step__text">解説を読んで、知識を深めます</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================================
# 共通：価格統計の準備
# =========================================================================
price_stats, unclassified = build_price_stats(st.session_state.sales_data)


# =========================================================================
# タブ
# =========================================================================
tab_quiz, tab_search, tab_catalog, tab_data = st.tabs([
    "🎮 クイズで遊ぶ",
    "🔎 ブランドを調べる",
    "📖 コレクション図鑑",
    "📊 売れた実績を見る",
])


# =========================================================================
# 🎮 クイズタブ
# =========================================================================
with tab_quiz:
    pool = build_quizzable_pool(st.session_state.sales_data)

    if not pool:
        st.warning("⚠️ 今のデータからはクイズを作れませんでした。別のCSVを読み込んでください。")
    else:
        # 開始状態（未出題）
        if st.session_state.current_quiz is None:
            st.markdown("""
<div class="card" style="text-align:center; padding: 40px 28px;">
    <div style="font-size:3rem; margin-bottom:12px;">🎮</div>
    <h2 style="margin: 0 0 8px 0;">準備はいいですか？</h2>
    <p style="color:var(--text-muted); margin: 0 0 8px 0;">
        ボタンを押すと、クイズがはじまります。
    </p>
</div>
""", unsafe_allow_html=True)
            col_a, col_b, col_c = st.columns([1, 2, 1])
            with col_b:
                if st.button("▶ はじめる", type="primary", use_container_width=True,
                             key="btn_start_quiz"):
                    asked = st.session_state.asked_codes if st.session_state.avoid_repeat else set()
                    q = generate_quiz(pool, mode=st.session_state.quiz_mode,
                                      asked_codes=asked,
                                      num_choices=st.session_state.num_choices)
                    st.session_state.current_quiz = q
                    st.session_state.answered = False
                    st.session_state.user_answer = None
                    st.rerun()

        else:
            q = st.session_state.current_quiz

            # 問題カード
            display_title = q["title"]
            if q["mode"] == "brand":
                display_title = mask_brand_names(display_title)

            st.markdown(f"""
<div class="quiz-card">
    <div class="quiz-card__label">📦 メルカリ出品タイトル</div>
    <p class="quiz-card__title">{display_title}</p>
    <div class="quiz-card__price">💰 ¥{q['price']:,}</div>
</div>
""", unsafe_allow_html=True)

            # プロンプト
            if q["mode"] == "line":
                prompt_text = "🎯 この商品の「ライン名」はどれ？"
            else:
                prompt_text = "🎯 この商品の「ブランド」はどれ？"
            st.markdown(f"<div class='quiz-prompt'>{prompt_text}</div>", unsafe_allow_html=True)

            # 選択肢ボタン
            cols = st.columns(2)
            for i, choice in enumerate(q["choices"]):
                col = cols[i % 2]
                label = choice
                if st.session_state.answered:
                    if choice == q["correct"]:
                        label = f"✅  {choice}"
                    elif choice == st.session_state.user_answer:
                        label = f"❌  {choice}"
                    else:
                        label = f"　　{choice}"
                if col.button(
                    label,
                    key=f"ch_{i}_{q['code']}",
                    use_container_width=True,
                    disabled=st.session_state.answered,
                ):
                    st.session_state.user_answer = choice
                    st.session_state.answered = True
                    st.session_state.total += 1
                    st.session_state.asked_codes.add(q["code"])
                    if choice == q["correct"]:
                        st.session_state.score += 1
                    st.rerun()

            # 結果 + レポート
            if st.session_state.answered:
                if st.session_state.user_answer == q["correct"]:
                    st.markdown(f"""
<div class="result-banner result-banner--correct">
    <div class="result-banner__icon">🎉</div>
    <div class="result-banner__text">
        <p class="result-banner__headline">正解です！</p>
        <p class="result-banner__answer"><b>{q['brand_ja']}</b>  ／  <b>{q['line_ja']}</b></p>
    </div>
</div>
""", unsafe_allow_html=True)
                else:
                    st.markdown(f"""
<div class="result-banner result-banner--wrong">
    <div class="result-banner__icon">💭</div>
    <div class="result-banner__text">
        <p class="result-banner__headline">ざんねん、もう一度！</p>
        <p class="result-banner__answer">
            あなたの答え：<b>{st.session_state.user_answer}</b><br>
            正解は：<b>{q['brand_ja']} ／ {q['line_ja']}</b> でした。
        </p>
    </div>
</div>
""", unsafe_allow_html=True)

                # 次の問題 ボタン
                col_n1, col_n2, col_n3 = st.columns([1, 2, 1])
                with col_n2:
                    if st.button("▶ 次の問題へ", type="primary",
                                 use_container_width=True, key="btn_next_quiz_answered"):
                        asked = st.session_state.asked_codes if st.session_state.avoid_repeat else set()
                        q_new = generate_quiz(pool, mode=st.session_state.quiz_mode,
                                              asked_codes=asked,
                                              num_choices=st.session_state.num_choices)
                        st.session_state.current_quiz = q_new
                        st.session_state.answered = False
                        st.session_state.user_answer = None
                        st.rerun()

                # 詳細レポート（折りたたみ）
                st.markdown("")
                with st.expander("🔍 くわしい解説を読む（超精密リサーチ報告書）", expanded=False):
                    st.markdown(
                        build_report_markdown(q["code"], price_stats),
                        unsafe_allow_html=True,
                    )


# =========================================================================
# 🔎 検索タブ
# =========================================================================
with tab_search:
    st.markdown("<span class='section-label'>🔎 SEARCH</span>", unsafe_allow_html=True)
    st.markdown("### ブランドやコレクションの名前で調べる")
    st.caption("知りたいブランド名・ライン名・キーワードを入れてください。ひらがな・カタカナ・英語どれでもOK。")

    # サジェストボタンで予約された値があれば、widget 生成前に反映（Streamlit作法）
    if st.session_state.pending_search_kw is not None:
        st.session_state.search_input = st.session_state.pending_search_kw
        st.session_state.pending_search_kw = None

    # 検索バー
    kw = st.text_input(
        "検索ワード",
        placeholder="例）アトラス、ラブ、シェーヌ、b.zero1、ペレッティ …",
        label_visibility="collapsed",
        key="search_input",
    )

    # サンプルキーワード
    st.markdown("<div class='suggest-label'>💡 おすすめキーワード</div>", unsafe_allow_html=True)
    suggest_cols = st.columns(6)
    suggestions = ["アトラス", "リターン", "ペレッティ", "シェーヌ", "ラブ", "b.zero1"]
    for i, s in enumerate(suggestions):
        if suggest_cols[i].button(s, key=f"sug_{i}", use_container_width=True):
            st.session_state.pending_search_kw = s
            st.rerun()

    st.markdown("")

    # 結果表示
    if kw and kw.strip():
        hits = search_lines(kw)
        if not hits:
            st.markdown(f"""
<div class="card" style="text-align:center;">
    <div style="font-size:2rem; margin-bottom:8px;">🔍</div>
    <p style="margin:0; color:var(--text-muted);">
        「<b>{kw}</b>」に一致するコレクションは見つかりませんでした。<br>
        別のキーワードで試してみてください。
    </p>
</div>
""", unsafe_allow_html=True)
        else:
            st.markdown(
                f"<p style='color:var(--text-muted);'>✨ <b>{len(hits)}件</b>見つかりました</p>",
                unsafe_allow_html=True,
            )
            for code in hits:
                meta = BRAND_LINES[code]
                header = f"💠 {meta['brand_ja']} ／ {meta['line_ja']}"
                with st.expander(header, expanded=(len(hits) == 1)):
                    st.markdown(
                        build_report_markdown(code, price_stats),
                        unsafe_allow_html=True,
                    )
    else:
        st.info("🔍 上の検索ボックスに、知りたいブランド名やライン名を入力してください。")


# =========================================================================
# 📖 コレクション図鑑タブ
# =========================================================================
with tab_catalog:
    st.markdown("<span class='section-label'>📖 CATALOG</span>", unsafe_allow_html=True)
    st.markdown("### コレクション図鑑")
    st.caption(f"全 {len(BRAND_LINES)} ラインを、ブランドごとに一覧できます。見たいラインをタップすると、くわしい解説が開きます。")

    # ブランド別に整理
    by_brand = {}
    for code, meta in BRAND_LINES.items():
        by_brand.setdefault(meta["brand_ja"], []).append(code)

    brand_order = ["ティファニー", "エルメス", "カルティエ", "ブルガリ", "グッチ",
                   "クリスチャン ディオール", "ロエベ"]
    ordered_brands = [b for b in brand_order if b in by_brand]
    ordered_brands += [b for b in by_brand.keys() if b not in ordered_brands]

    for brand in ordered_brands:
        codes = by_brand[brand]
        st.markdown(f"""
<div class="brand-section">
    <h3 class="brand-section__name">{brand}</h3>
    <span class="brand-section__count">{len(codes)}ライン</span>
</div>
""", unsafe_allow_html=True)

        for code in codes:
            meta = BRAND_LINES[code]
            year = meta.get("year") or ""
            desig = meta.get("designer") or ""
            sales_line = ""
            if code in price_stats:
                s = price_stats[code]
                sales_line = f"🛒 販売 {s['count']}件（平均 ¥{s['avg']:,}）"
            subhead_parts = [f"🏷️ {meta['line_en']}"]
            if year:
                subhead_parts.append(f"📅 {year}")
            if desig:
                subhead_parts.append(f"✍️ {desig}")
            if sales_line:
                subhead_parts.append(sales_line)
            subhead = "　".join(subhead_parts)

            # expander ラベルは日本語のみにする（line_en に含まれる
            # 特殊文字 —「B.zero1」の `.` や「Chaîne d'Ancre」の `'` —
            # が Streamlit の Markdown ラベルパーサで衝突して
            # React の NotFoundError (removeChild) を誘発していたため）
            header = f"✦  {meta['line_ja']}"
            with st.expander(header, expanded=False):
                st.caption(subhead)
                st.markdown(
                    build_report_markdown(code, price_stats),
                    unsafe_allow_html=True,
                )


# =========================================================================
# 📊 データビュータブ
# =========================================================================
with tab_data:
    st.markdown("<span class='section-label'>📊 DATA</span>", unsafe_allow_html=True)
    st.markdown("### 売れた実績を見る")
    st.caption("今使っている販売データを分析しています。ライン別にいくつ売れたか、平均価格はいくらか、が一目で分かります。")

    total_sales = len(st.session_state.sales_data)
    classified = sum(s["count"] for s in price_stats.values())
    unclassified_n = total_sales - classified
    rate = int(classified / total_sales * 100) if total_sales else 0

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
<div class="metric-card">
    <div class="metric-card__label">🧾 全販売件数</div>
    <div class="metric-card__value">{total_sales:,}</div>
    <div class="metric-card__hint">このデータに含まれる商品の数</div>
</div>
""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
<div class="metric-card">
    <div class="metric-card__label">🏷️ ライン判定済み</div>
    <div class="metric-card__value">{classified:,}</div>
    <div class="metric-card__hint">ブランド・ラインが特定できた数（{rate}%）</div>
</div>
""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
<div class="metric-card">
    <div class="metric-card__label">❓ 判定不可</div>
    <div class="metric-card__value">{unclassified_n:,}</div>
    <div class="metric-card__hint">タイトルだけではライン特定できなかった数</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("")

    if price_stats:
        rows = []
        for code, s in price_stats.items():
            meta = BRAND_LINES[code]
            rows.append({
                "ブランド": meta["brand_ja"],
                "ライン": meta["line_ja"],
                "件数": s["count"],
                "平均価格": s["avg"],
                "最低": s["min"],
                "最高": s["max"],
            })
        df = pd.DataFrame(rows).sort_values(["件数", "平均価格"], ascending=[False, False])

        col_g1, col_g2 = st.columns(2)
        with col_g1:
            st.markdown("#### 🥇 販売件数トップ10")
            top10 = df.head(10).copy()
            top10["表示"] = top10["ブランド"] + " ／ " + top10["ライン"]
            st.bar_chart(
                top10.set_index("表示")["件数"],
                height=320, use_container_width=True,
            )

        with col_g2:
            st.markdown("#### 💰 平均価格トップ10")
            top_price = df.sort_values("平均価格", ascending=False).head(10).copy()
            top_price["表示"] = top_price["ブランド"] + " ／ " + top_price["ライン"]
            st.bar_chart(
                top_price.set_index("表示")["平均価格"],
                height=320, use_container_width=True,
            )

        st.markdown("#### 🗂️ ライン別サマリー")
        st.dataframe(
            df.style.format({"平均価格": "¥{:,}", "最低": "¥{:,}", "最高": "¥{:,}"}),
            use_container_width=True, hide_index=True,
        )

    if unclassified:
        with st.expander(f"❓ 判定できなかった商品（参考） — {len(unclassified)}件", expanded=False):
            st.caption(
                "これらは、タイトルにブランド・ライン特定のキーワードが含まれなかった商品です。"
                "「喜平チェーン」などの一般名詞のみの商品が多く、クイズの対象からは外れます。"
            )
            unc_df = pd.DataFrame(unclassified, columns=["タイトル", "価格"])
            st.dataframe(
                unc_df.style.format({"価格": "¥{:,}"}),
                use_container_width=True, hide_index=True, height=320,
            )


# =========================================================================
# フッター
# =========================================================================
st.markdown(f"""
<div class="footer">
    💎 アクセサリー・クイズ図鑑　｜　登録コレクション: <b>{len(BRAND_LINES)}</b>ライン<br>
    ※ 本アプリの情報は公式アーカイブ／オークションカタログで確認できる範囲に限定しています。<br>
    二次流通品の真贋判定は必ず専門家にご相談ください。
</div>
""", unsafe_allow_html=True)
