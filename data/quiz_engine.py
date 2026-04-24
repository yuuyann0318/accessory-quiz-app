# -*- coding: utf-8 -*-
"""
クイズ問題の生成とレポートの組み立てを担うモジュール。
"""

from __future__ import annotations
import html
import random
import unicodedata
from urllib.parse import quote_plus
from typing import Dict, List, Optional, Tuple

from .brand_database import BRAND_LINES, classify_title


def _normalize(s: str) -> str:
    """アクセント記号を除去し小文字化した、検索比較用の正規化文字列。"""
    if not s:
        return ""
    s = s.lower()
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


# =========================================================================
# URLビルダー
# =========================================================================

def google_image_url(query: str) -> str:
    """Google画像検索URL（画像タブ直行）。"""
    return f"https://www.google.com/search?tbm=isch&q={quote_plus(query)}"


def google_search_url(query: str) -> str:
    return f"https://www.google.com/search?q={quote_plus(query)}"


def mercari_search_url(query: str) -> str:
    return f"https://jp.mercari.com/search?keyword={quote_plus(query)}"


# =========================================================================
# 価格統計
# =========================================================================

def build_price_stats(sales: List[Tuple[str, int]]) -> Dict[str, Dict]:
    """販売データからライン別の価格統計を集計。

    戻り値: { LINE_CODE: {"count": n, "avg": x, "min": y, "max": z, "prices": [...]} }
    """
    bucket: Dict[str, List[int]] = {}
    unclassified: List[Tuple[str, int]] = []
    for title, price in sales:
        code = classify_title(title)
        if code:
            bucket.setdefault(code, []).append(price)
        else:
            unclassified.append((title, price))

    stats = {}
    for code, prices in bucket.items():
        stats[code] = {
            "count": len(prices),
            "avg": int(sum(prices) / len(prices)) if prices else 0,
            "min": min(prices),
            "max": max(prices),
            "prices": sorted(prices),
        }
    return stats, unclassified


# =========================================================================
# クイズ問題の生成
# =========================================================================

def build_quizzable_pool(sales: List[Tuple[str, int]]) -> List[Dict]:
    """クイズに利用できる販売データだけをラベル付けして抽出。

    ライン当て／ブランド当てで同じプールを利用する（出題側で分岐）。
    """
    pool = []
    for title, price in sales:
        code = classify_title(title)
        if not code:
            continue
        meta = BRAND_LINES[code]
        pool.append({
            "title": title,
            "price": price,
            "code": code,
            "brand_ja": meta["brand_ja"],
            "line_ja": meta["line_ja"],
        })
    return pool


def generate_quiz(pool: List[Dict], mode: str = "line",
                  asked_codes: Optional[set] = None,
                  num_choices: int = 4,
                  rng: Optional[random.Random] = None) -> Optional[Dict]:
    """クイズ問題を1問生成する。

    mode="line"  : 選択肢はライン名（同ブランド内で迷わせる）
    mode="brand" : 選択肢はブランド名
    """
    if not pool:
        return None
    rng = rng or random
    asked_codes = asked_codes or set()

    # 出題済みコードを避ける（全部出題済みなら避けずに選ぶ）
    candidates = [q for q in pool if q["code"] not in asked_codes]
    if not candidates:
        candidates = pool

    question = rng.choice(candidates)
    code = question["code"]
    meta = BRAND_LINES[code]

    if mode == "brand":
        correct = meta["brand_ja"]
        all_brands = sorted({m["brand_ja"] for m in BRAND_LINES.values()})
        distractors = [b for b in all_brands if b != correct]
        rng.shuffle(distractors)
        choices = [correct] + distractors[: max(0, num_choices - 1)]
    else:
        correct = meta["line_ja"]
        same_brand_lines = [m["line_ja"] for c, m in BRAND_LINES.items()
                            if m["brand_ja"] == meta["brand_ja"] and m["line_ja"] != correct]
        rng.shuffle(same_brand_lines)
        distractors = same_brand_lines[:]

        # 同ブランドで足りない場合は他ブランドからも補充
        if len(distractors) < num_choices - 1:
            other = [m["line_ja"] for c, m in BRAND_LINES.items() if m["line_ja"] != correct
                     and m["line_ja"] not in distractors]
            rng.shuffle(other)
            distractors += other
        distractors = distractors[: max(0, num_choices - 1)]
        choices = [correct] + distractors

    rng.shuffle(choices)

    return {
        "code": code,
        "title": question["title"],
        "price": question["price"],
        "brand_ja": meta["brand_ja"],
        "line_ja": meta["line_ja"],
        "choices": choices,
        "correct": correct,
        "mode": mode,
    }


# =========================================================================
# レポートの組み立て
# =========================================================================

def build_report_markdown(code: str, price_stats: Optional[Dict] = None) -> str:
    """超精密リサーチ報告書のMarkdown全文を組み立てる。"""
    meta = BRAND_LINES[code]
    brand = meta["brand_ja"]
    brand_en = meta["brand_en"]
    line = meta["line_ja"]
    line_en = meta["line_en"]

    # ヘッダ
    md = f"## 🔍 超精密リサーチ報告書：{brand}／{line}\n\n"
    md += f"**Brand:** {brand_en} ／ **Collection:** {line_en}\n\n"

    meta_bits = []
    if meta.get("year"):
        meta_bits.append(f"**登場年:** {meta['year']}")
    if meta.get("designer"):
        meta_bits.append(f"**デザイナー:** {meta['designer']}")
    if meta.get("signature"):
        meta_bits.append(f"**シグネチャー意匠:** {meta['signature']}")
    if meta_bits:
        md += "\n".join(meta_bits) + "\n\n"

    # 1. 系譜と資産価値
    md += "### 1. コレクションの系譜と資産価値\n\n"
    md += f"> {meta['heritage']}\n>\n> {meta['market']}\n\n"

    if meta.get("materials"):
        md += f"**主要素材:** {' / '.join(meta['materials'])}\n\n"

    # 2. マルチリンクカタログ（HTMLテーブル。セル内テキスト・URLは
    # html.escape() で完全エスケープし、属性境界の誤解釈を防ぐ。
    # `Chaîne d'Ancre` の `'` や `B.zero1` の `.` が HTML パーサで
    # 属性値を乱すことがあった問題への根本対策）
    md += "### 2. 主要プロダクト・マルチリンクカタログ\n\n"
    md += '<div class="report-table-wrap"><table class="report-table">\n'
    md += '<thead><tr>'
    md += '<th class="col-name">正式な商品名</th>'
    md += '<th class="col-link">画像検索</th>'
    md += '<th class="col-link">出品検索</th>'
    md += '<th class="col-detail">意匠・特徴の専門的解説</th>'
    md += '</tr></thead><tbody>\n'
    for p in meta["products"]:
        name_ja = html.escape(p["name_ja"], quote=True)
        name_en = html.escape(p.get("name_en", ""), quote=True)
        detail = html.escape(p.get("detail", ""), quote=True)
        q = f"{brand} {p['name_ja']}"
        g_url = html.escape(google_image_url(q), quote=True)
        m_url = html.escape(mercari_search_url(q), quote=True)
        name_cell = f'<strong>{name_ja}</strong>'
        if name_en:
            name_cell += f'<br><span class="en">{name_en}</span>'
        md += '<tr>'
        md += f'<td class="col-name">{name_cell}</td>'
        md += f'<td class="col-link"><a href="{g_url}" target="_blank" rel="noopener">🖼️ 画像</a></td>'
        md += f'<td class="col-link"><a href="{m_url}" target="_blank" rel="noopener">💰 出品</a></td>'
        md += f'<td class="col-detail">{detail}</td>'
        md += '</tr>\n'
    md += '</tbody></table></div>\n\n'

    # 3. ハルシネーション・チェック
    md += "### 3. ハルシネーション・チェック・レポート\n\n"
    confirmed_bits = []
    if meta.get("year"):
        confirmed_bits.append(f"登場年: {meta['year']}")
    if meta.get("designer"):
        confirmed_bits.append(f"デザイナー: {meta['designer']}")
    if meta.get("materials"):
        confirmed_bits.append("主要素材: " + " / ".join(meta["materials"]))
    if confirmed_bits:
        md += "- **確認済み事実:** " + "／".join(confirmed_bits) + "\n"
    if meta.get("authentication"):
        md += f"- **鑑定上の注意:** {meta['authentication']}\n"
    md += "\n"

    # 4. 販売データ（あれば）
    if price_stats and code in price_stats:
        s = price_stats[code]
        md += "### 4. 参考：提供メルカリ販売データでの実勢\n\n"
        md += (f"- 販売件数: **{s['count']}件**　"
               f"／ 平均価格: **¥{s['avg']:,}**　"
               f"／ 最低: ¥{s['min']:,}　"
               f"／ 最高: ¥{s['max']:,}\n\n")

    # 5. ワンタップ総合リンク
    md += "### 5. 総合検索リンク\n\n"
    combined_q = f"{brand} {line}"
    md += f"- [🖼️ Google画像検索：{combined_q}]({google_image_url(combined_q)})\n"
    md += f"- [🌐 Google総合検索：{combined_q}]({google_search_url(combined_q)})\n"
    md += f"- [💰 メルカリ出品一覧：{combined_q}]({mercari_search_url(combined_q)})\n"

    return md


def search_lines(keyword: str) -> List[str]:
    """キーワードにマッチするLINE_CODEリストを返す（アクセント無視・大文字小文字無視）。"""
    if not keyword or not keyword.strip():
        return []
    kw = _normalize(keyword.strip())
    hit = []
    for code, meta in BRAND_LINES.items():
        haystacks = [
            meta["brand_ja"], meta["brand_en"],
            meta["line_ja"], meta["line_en"],
        ] + list(meta.get("keywords", []))
        for h in haystacks:
            if h and kw in _normalize(h):
                hit.append(code)
                break
    return hit
