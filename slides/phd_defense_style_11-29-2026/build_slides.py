#!/usr/bin/env python3
"""Build 18-slide Stanford PhD-defense-style deck (13 main + 5 backup) for the-difficulty-confound."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT_PPTX = HERE / "the-difficulty-confound-slides-11-29-2026.pptx"

CRIMSON = RGBColor(0x8C, 0x15, 0x15)
DARK_CRIMSON = RGBColor(0x85, 0x20, 0x0C)
CARD_TINT = RGBColor(0xFD, 0xEA, 0xEA)
CARD_GRAY = RGBColor(0xF8, 0xF9, 0xFA)
BORDER_GRAY = RGBColor(0xD1, 0xD5, 0xDB)
BLACK = RGBColor(0x00, 0x00, 0x00)
CHARCOAL = RGBColor(0x1F, 0x29, 0x37)
SLATE = RGBColor(0x59, 0x59, 0x59)
MUTED = RGBColor(0x5F, 0x63, 0x68)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ROW_ALT = RGBColor(0xF5, 0xF6, 0xF8)

CRIMSON_HEX = "#8C1515"
SLATE_HEX = "#6B7280"
DARK_HEX = "#1F2937"
TINT_HEX = "#FDEAEA"

FONT = "Arial"
SRC_COMMIT = "fa1b81f3"
REPO_URL = "github.com/brando90/the-difficulty-confound"


def style_run(run, size: float, color: RGBColor, bold: bool = False, italic: bool = False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic


def add_tb(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    paragraphs: list[tuple[str, float, RGBColor, bool, PP_ALIGN]],
    fill: RGBColor | None = None,
    border: RGBColor | None = None,
    rounded: bool = False,
    valign=MSO_ANCHOR.TOP,
    margin=(0.06, 0.06, 0.04, 0.04),
):
    if rounded or fill is not None or border is not None:
        shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
        box = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
        box.shadow.inherit = False
        if rounded:
            box.adjustments[0] = 0.06
        if fill is not None:
            box.fill.solid()
            box.fill.fore_color.rgb = fill
        else:
            box.fill.background()
        if border is not None:
            box.line.color.rgb = border
            box.line.width = Pt(1.0)
        else:
            box.line.fill.background()
    else:
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))

    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin[0])
    tf.margin_right = Inches(margin[1])
    tf.margin_top = Inches(margin[2])
    tf.margin_bottom = Inches(margin[3])

    for idx, (text, sz, col, bld, align) in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(2)
        run = p.add_run()
        run.text = text
        style_run(run, sz, col, bold=bld)
    return box


def add_rich_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    title: str,
    bullets: list[tuple[str, str]],
    tint: bool = False,
    title_color: RGBColor = CRIMSON,
    body_size: float = 10.5,
    title_size: float = 13.0,
    space_after: float = 4.0,
):
    fill = CARD_TINT if tint else CARD_GRAY
    border = CRIMSON if tint else BORDER_GRAY
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.shadow.inherit = False
    box.adjustments[0] = 0.04
    box.fill.solid()
    box.fill.fore_color.rgb = fill
    box.line.color.rgb = border
    box.line.width = Pt(1.1 if tint else 0.9)

    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.14)
    tf.margin_right = Inches(0.14)
    tf.margin_top = Inches(0.11)
    tf.margin_bottom = Inches(0.08)

    p0 = tf.paragraphs[0]
    p0.alignment = PP_ALIGN.LEFT
    p0.space_after = Pt(5)
    r0 = p0.add_run()
    r0.text = title
    style_run(r0, title_size, title_color, bold=True)

    for lead, rest in bullets:
        p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(space_after)
        if lead:
            rl = p.add_run()
            rl.text = lead
            style_run(rl, body_size, CHARCOAL, bold=True)
        if rest:
            rr = p.add_run()
            rr.text = rest
            style_run(rr, body_size, CHARCOAL, bold=False)
    return box


def add_chrome(
    slide,
    tag: str,
    headline: str,
    subtitle: str,
    takeaway: str,
    source: str,
    slide_num: int,
    notes: str,
    backup: bool = False,
    takeaway_y: float = 4.38,
    headline_size: float = 21.5,
):
    tag_w = 1.78 if backup else 2.55
    tag_x = 9.66 - tag_w
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(tag_x), Inches(0.13), Inches(tag_w), Inches(0.25))
    pill.shadow.inherit = False
    pill.adjustments[0] = 0.25
    pill.fill.solid()
    pill.fill.fore_color.rgb = CRIMSON
    pill.line.fill.background()
    ptf = pill.text_frame
    ptf.margin_left = Inches(0.04)
    ptf.margin_right = Inches(0.04)
    ptf.margin_top = Inches(0.01)
    ptf.margin_bottom = Inches(0.01)
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pr = pp.add_run()
    pr.text = tag
    style_run(pr, 8.8, WHITE, bold=True)

    add_tb(
        slide,
        0.33,
        0.28,
        9.33,
        0.84,
        [(headline, headline_size, BLACK, True, PP_ALIGN.LEFT)],
        margin=(0.0, 0.0, 0.0, 0.0),
    )
    add_tb(
        slide,
        0.33,
        1.12,
        9.33,
        0.38,
        [(subtitle, 12.5, SLATE, False, PP_ALIGN.LEFT)],
        margin=(0.0, 0.0, 0.0, 0.0),
    )
    if takeaway:
        add_tb(
            slide,
            0.33,
            takeaway_y,
            9.33,
            0.52,
            [(takeaway, 14.0, CRIMSON, True, PP_ALIGN.LEFT)],
            margin=(0.0, 0.0, 0.02, 0.0),
        )
    add_tb(
        slide,
        0.33,
        4.98,
        8.92,
        0.48,
        [(source, 8.5, MUTED, False, PP_ALIGN.LEFT)],
        margin=(0.0, 0.0, 0.0, 0.0),
    )
    add_tb(
        slide,
        9.28,
        5.14,
        0.44,
        0.30,
        [(str(slide_num), 10.5, MUTED, False, PP_ALIGN.RIGHT)],
        margin=(0.0, 0.0, 0.0, 0.0),
    )
    slide.notes_slide.notes_text_frame.text = notes


def set_cell_border(cell, color_hex="E5E7EB", sz="6"):
    tcPr = cell._tc.get_or_add_tcPr()
    for side in ("lnL", "lnR", "lnT", "lnB"):
        for old in tcPr.findall(qn(f"a:{side}")):
            tcPr.remove(old)
        ln = parse_xml(
            f'<a:{side} xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" w="{int(sz)*1270}" cap="flat" cmpd="sng" algn="ctr">'
            f'<a:solidFill><a:srgbClr val="{color_hex}"/></a:solidFill>'
            f"</a:{side}>"
        )
        tcPr.append(ln)


def add_styled_table(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    headers: list[str],
    rows: list[list[str]],
    col_widths: list[float],
    font_size: float = 9.5,
    header_size: float = 10.0,
    highlight_col: int | None = None,
):
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    for ci, cw in enumerate(col_widths):
        tbl.columns[ci].width = Inches(cw)

    for ci, h in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = CRIMSON
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        cell.margin_top = Inches(0.05)
        cell.margin_bottom = Inches(0.05)
        set_cell_border(cell, "8C1515", "6")
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h
        style_run(r, header_size, WHITE, bold=True)

    for ri, row in enumerate(rows, 1):
        bg = WHITE if ri % 2 == 1 else ROW_ALT
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            set_cell_border(cell, "E5E7EB", "5")
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            is_bold = ci == 0 or (highlight_col is not None and ci == highlight_col)
            col = CRIMSON if (highlight_col is not None and ci == highlight_col) else CHARCOAL
            style_run(r, font_size, col, bold=is_bold)
    return tbl_shape


def _save_chart_s3_reversals():
    fig, ax = plt.subplots(figsize=(5.8, 3.25), dpi=300)
    labels = [
        "Archive Expt 11 · Transformer\n(q_pre = 0.90: 2-carry − 1-carry)",
        "Archive Expt 11 · Transformer\n(q_pre = 0.10: 1-carry − 2-carry)",
        "Expt 06 · Carry-Matched MLP\n(q = 0.90: 2-carry − 1-carry)",
        "Expt 06 · Carry-Matched MLP\n(q = 0.10: 1-carry − 2-carry)",
        "Expt 03 · Answer-Matched MLP\n(q = 0.90: 2-carry − 0-carry)",
        "Expt 03 · Answer-Matched MLP\n(q = 0.10: 0-carry − 2-carry)",
    ]
    vals = [15.70, 15.67, 17.74, 22.35, 24.58, 25.30]
    lo = [12.89, 12.13, 14.62, 20.60, 22.88, 23.14]
    hi = [18.17, 19.10, 21.12, 24.00, 26.19, 27.26]
    err_lo = [v - l for v, l in zip(vals, lo)]
    err_hi = [h - v for v, h in zip(vals, hi)]
    cols = [CRIMSON_HEX if "0.90" in s else SLATE_HEX for s in labels]
    y = np.arange(len(labels))
    ax.barh(y, vals, xerr=[err_lo, err_hi], height=0.58, color=cols, capsize=3.5, error_kw={"lw": 1.2, "ecolor": "#111827"})
    ax.axvline(10.0, color=CRIMSON_HEX, ls="--", lw=1.1, label="Pre-registered 10 pp threshold")
    for yi, v, l, h in zip(y, vals, lo, hi):
        ax.text(h + 0.6, yi, f"{v:.2f} [{l:.2f}, {h:.2f}]", va="center", fontsize=8.0, fontweight="bold", color="#111827")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.0)
    ax.set_xlim(0, 41.0)
    ax.set_xlabel("Favored minus unfavored test accuracy lead (pp, higher = stronger reversal)", fontsize=8.6)
    ax.set_title("Exact-Sum Accuracy Leads Reverse Across 5 Model Widths (8 Seeds)", fontsize=10.0, fontweight="bold", pad=18)
    ax.grid(True, axis="x", alpha=0.35, ls=":")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=1, fontsize=7.8, frameon=True, facecolor="white")
    fig.tight_layout()
    fig.savefig(ASSETS / "chart_s3_reversals.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _save_chart_s5_forecasts():
    fig, ax = plt.subplots(figsize=(5.8, 3.25), dpi=300)
    labels = [
        "Archive Expt 11 · Transformer\nOnline MDL (heterogeneous)",
        "Expt 08 · MLP RLVR\nPost-RL loss (heterogeneous)",
        "Expt 07 · Carry-Matched\nOnline MDL (heterogeneous)",
        "Expt 07 · Carry-Matched\nFinal loss (heterogeneous)",
        "Expt 05 · MLP Supervised\nFinal loss (heterogeneous)",
        "Expt 06 · Carry-Matched\nFinal loss (shared warmup)",
        "Expt 04 · Answer-Matched\nFinal loss (shared warmup)",
    ]
    vals = [18.84, 39.87, 56.93, 36.22, 47.20, 1.94, 3.48]
    lo = [5.88, 36.20, 55.01, 32.45, 42.88, -3.10, 1.12]
    hi = [34.16, 50.17, 58.67, 40.51, 53.08, 6.50, 6.24]
    cols = [SLATE_HEX if "shared" in s else CRIMSON_HEX for s in labels]
    y = np.arange(len(labels))
    ax.barh(y, vals, xerr=[[v - l for v, l in zip(vals, lo)], [h - v for v, h in zip(vals, hi)]], height=0.58, color=cols, capsize=3.5, error_kw={"lw": 1.2, "ecolor": "#111827"})
    ax.axvline(10.0, color="#111827", ls="--", lw=1.1, zorder=2, label="Pre-registered 10% practical line")
    ax.axvline(0.0, color="#9CA3AF", lw=0.8, zorder=2)
    for yi, v, l, h in zip(y, vals, lo, hi):
        ax.text(max(h, v) + 1.0, yi, f"{v:.2f}% [{l:.2f}, {h:.2f}]", va="center", fontsize=8.0, fontweight="bold", color="#111827", bbox=dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.92), zorder=5)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.9)
    ax.set_xlim(-8, 79)
    ax.set_xlabel("Relative held-out RMSE reduction: (base − probe) / base (%, higher = better)", fontsize=8.4)
    ax.set_title("Starting-Difficulty Probe Gain Requires Heterogeneous History (192 Targets, 8 Seeds)", fontsize=9.3, fontweight="bold", pad=18)
    ax.grid(True, axis="x", alpha=0.35, ls=":")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=1, fontsize=7.8, frameon=True, facecolor="white")
    fig.tight_layout()
    fig.savefig(ASSETS / "chart_s5_forecasts.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _save_chart_s7_exp13gpu():
    fig, ax1 = plt.subplots(figsize=(5.7, 3.15), dpi=300)
    sizes = ["S (3.2M)", "M (25M)", "L (85M)"]
    x = np.arange(len(sizes))
    mk_law = [4.75, 2.66, 1.83]
    e_law = [0.799, 0.466, 0.361]
    e_mf = [1.18, 1.01, 1.15]
    w = 0.28
    b1 = ax1.bar(x - w / 2, mk_law, width=w, color=CRIMSON_HEX, label="Law complexity multiplier M_K (n=128 vs 8, left axis)")
    ax1.set_ylabel("Complexity multiplier M_K (ratio, lower = cheaper)", fontsize=8.6, color=CRIMSON_HEX)
    ax1.set_ylim(0, 6.4)
    ax1.set_xticks(x)
    ax1.set_xticklabels(sizes, fontsize=9.0, fontweight="bold")
    ax1.grid(True, axis="y", alpha=0.35, ls=":")
    ax1.set_axisbelow(True)
    for bar, v in zip(b1, mk_law):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.14, f"{v:.2f}×", ha="center", fontsize=8.5, fontweight="bold", color=CRIMSON_HEX)

    ax2 = ax1.twinx()
    ax2.plot(x + w / 2, e_law, "o-", color=SLATE_HEX, lw=2.0, ms=7, label="Fitted-law elasticity ratio E = e_α/e_K (right axis)")
    ax2.plot(x + w / 2, e_mf, "s--", color="#111827", lw=1.6, ms=6, label="Model-free crossing E_mf (S at 2ε*, M/L at ε*)")
    ax2.axhline(1.0, color="#9CA3AF", ls=":", lw=1.0)
    ax2.set_ylabel("Elasticity ratio E = e_α / e_K (>1 alignment dominates)", fontsize=8.4, color="#111827")
    ax2.set_ylim(0, 1.78)
    ax1.set_xlim(-0.52, 2.58)
    for xi, el, em in zip(x + w / 2, e_law, e_mf):
        ax2.text(xi, el - 0.11, f"{el:.2f}", ha="center", fontsize=8.0, color=SLATE_HEX, fontweight="bold")
        ax2.text(xi, em + 0.06, f"{em:.2f}", ha="center", fontsize=8.0, color="#111827", fontweight="bold")
    ax1.set_title("Exp 13-GPU: Scale Cuts M_K (G6) While Fitted vs Crossing E Diverge", fontsize=9.6, fontweight="bold", pad=8)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=7.0, frameon=True, facecolor="white")
    fig.tight_layout()
    fig.savefig(ASSETS / "chart_s7_exp13gpu.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _save_chart_s8_exp24():
    fig, ax = plt.subplots(figsize=(5.7, 3.15), dpi=300)
    levels = ["copy20\n(80% shared)", "copy50\n(50% shared)", "family\n(0% shared)", "disjoint\n(separate vocab)"]
    e_a = [0.188, 0.514, 0.564, 0.522]
    e_k = [0.203, 0.465, 0.577, 0.598]
    E_vals = [0.925, 1.10, 0.977, 0.872]
    x = np.arange(len(levels))
    w = 0.34
    ax.bar(x - w / 2, e_a, width=w, color=CRIMSON_HEX, label="Target-share elasticity e_α (alignment cost)")
    ax.bar(x + w / 2, e_k, width=w, color=SLATE_HEX, label="Complexity elasticity e_K (complexity cost)")
    for xi, va, vk, ev in zip(x, e_a, e_k, E_vals):
        ax.text(xi - w / 2, va + 0.015, f"{va:.3f}", ha="center", fontsize=8.0, fontweight="bold", color=CRIMSON_HEX)
        ax.text(xi + w / 2, vk + 0.015, f"{vk:.3f}", ha="center", fontsize=8.0, fontweight="bold", color=SLATE_HEX)
        ax.text(xi, max(va, vk) + 0.065, f"E={ev:.2f}", ha="center", fontsize=8.3, fontweight="bold", bbox=dict(boxstyle="round,pad=0.2", fc=TINT_HEX, ec=CRIMSON_HEX, lw=0.8))
    ax.set_xticks(x)
    ax.set_xticklabels(levels, fontsize=8.6)
    ax.set_ylim(0, 0.78)
    ax.set_ylabel("Tobit data-bill elasticity (pooled S+M, 3 seeds)", fontsize=8.6)
    ax.set_title("Exp 24: Similarity Cliff at copy20 Cuts e_α and e_K Together (918 Runs)", fontsize=9.6, fontweight="bold", pad=6)
    ax.grid(True, axis="y", alpha=0.35, ls=":")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white")
    fig.tight_layout()
    fig.savefig(ASSETS / "chart_s8_exp24.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _save_chart_s9_exp25():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.85, 3.15), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    conditions = ["hmm\n(disjoint)", "masked\n(no grad)", "iid\n(word soup)"]
    vals = [0.365, 0.438, 0.453]
    lo = [0.329, 0.391, 0.427]
    hi = [0.402, 0.458, 0.473]
    cols = [CRIMSON_HEX, DARK_HEX, SLATE_HEX]
    x1 = np.arange(len(conditions))
    ax1.bar(x1, vals, yerr=[[v - l for v, l in zip(vals, lo)], [h - v for v, h in zip(vals, hi)]], width=0.55, color=cols, capsize=4, error_kw={"lw": 1.2, "ecolor": "#111827"})
    ax1.axhline(1.0, color=CRIMSON_HEX, ls="--", lw=1.1, label="Pure token-limited (1.0)")
    for xi, v, h in zip(x1, vals, hi):
        ax1.text(xi, h + 0.03, f"{v:.3f}", ha="center", fontsize=8.3, fontweight="bold", color="#111827")
    ax1.set_xticks(x1)
    ax1.set_xticklabels(conditions, fontsize=8.0)
    ax1.set_ylim(0, 1.15)
    ax1.set_ylabel("Tuned-LR elasticity e_α (lower = cheaper dilution)", fontsize=8.0)
    ax1.set_title("Even Masked Dilution < 1", fontsize=9.0, fontweight="bold")
    ax1.grid(True, axis="y", alpha=0.35, ls=":")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", fontsize=7.0, frameon=True, facecolor="white")

    regimes = ["α ≥ 0.2\n(step-limited)", "α ≤ 0.2\n(share-limited)"]
    hvals = [0.101, 0.540]
    hlo = [0.0101, 0.511]
    hhi = [0.165, 0.592]
    x2 = np.arange(len(regimes))
    ax2.bar(x2, hvals, yerr=[[v - l for v, l in zip(hvals, hlo)], [h - v for v, h in zip(hvals, hhi)]], width=0.52, color=[SLATE_HEX, CRIMSON_HEX], capsize=4, error_kw={"lw": 1.2, "ecolor": "#111827"})
    for xi, v, h in zip(x2, hvals, hhi):
        ax2.text(xi, h + 0.03, f"{v:.3f}", ha="center", fontsize=8.5, fontweight="bold", color="#111827")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(regimes, fontsize=8.0)
    ax2.set_ylim(0, 0.72)
    ax2.set_ylabel("Hinge slope e_α (hmm, 95% CI)", fontsize=8.0)
    ax2.set_title("Slope Steepens Below α = 0.2", fontsize=9.0, fontweight="bold")
    ax2.grid(True, axis="y", alpha=0.35, ls=":")
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    fig.suptitle("Exp 25: 2,880 Runs on SNAP H200 (95% Two-Stage Bootstrap, 20,000 Draws)", fontsize=9.4, fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(ASSETS / "chart_s9_exp25.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def _save_chart_s11_g1():
    fig, ax = plt.subplots(figsize=(5.7, 3.15), dpi=300)
    conds = ["Base\nQwen2.5-0.5B", "F (format-only)\n5e-6", "E (easy-only)\n5e-6", "H (hard-only)\n5e-6", "E (easy-only)\n2e-5", "H (hard-only)\n2e-5"]
    means = [28.73, 8.57, 42.86, 43.79, 41.01, 39.14]
    t_cis = [0.0, 0.50, 2.45, 0.85, 5.69, 2.56]
    cols = ["#9CA3AF", DARK_HEX, SLATE_HEX, CRIMSON_HEX, SLATE_HEX, CRIMSON_HEX]
    x = np.arange(len(conds))
    ax.bar(x, means, yerr=t_cis, width=0.58, color=cols, capsize=4, error_kw={"lw": 1.2, "ecolor": "#111827"})
    ax.axhline(28.73, color="#6B7280", ls="--", lw=1.0, label="Base model (28.73%)")
    for xi, m, ci in zip(x, means, t_cis):
        lbl = f"{m:.2f}%" if ci == 0 else f"{m:.2f}%\n(±{ci:.2f})"
        ax.text(xi, m + ci + 1.1, lbl, ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#111827")
    ax.set_xticks(x)
    ax.set_xticklabels(conds, fontsize=7.8)
    ax.set_ylim(0, 55)
    ax.set_ylabel("GSM8K test accuracy (%, higher = better)", fontsize=8.6)
    ax.set_title("GPU g1 3-Seed Re-Grade (Qwen2.5-0.5B, 10M Tokens, ±95% Seed t-CI)", fontsize=9.4, fontweight="bold", pad=18)
    ax.grid(True, axis="y", alpha=0.35, ls=":")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=1, fontsize=7.8, frameon=True, facecolor="white")
    fig.tight_layout()
    fig.savefig(ASSETS / "chart_s11_g1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def generate_charts():
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "DejaVu Sans"],
            "axes.edgecolor": "#374151",
            "axes.linewidth": 0.9,
        }
    )
    _save_chart_s3_reversals()
    _save_chart_s5_forecasts()
    _save_chart_s7_exp13gpu()
    _save_chart_s8_exp24()
    _save_chart_s9_exp25()
    _save_chart_s11_g1()


def build_slide_1(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.shapes.add_picture(str(ASSETS / "stanford_emblem.png"), Inches(0.00), Inches(0.12), Inches(0.75), Inches(0.75))
    slide.shapes.add_picture(str(ASSETS / "stanford_wordmark.png"), Inches(0.75), Inches(0.12), Inches(4.20), Inches(0.81))
    slide.shapes.add_picture(str(ASSETS / "stair_logo.png"), Inches(8.88), Inches(0.00), Inches(1.12), Inches(1.12))

    add_tb(
        slide,
        0.35,
        1.15,
        9.30,
        1.55,
        [
            ("The Difficulty Confound:", 28.0, DARK_CRIMSON, True, PP_ALIGN.CENTER),
            ("Training Exposure, Complexity, and Shared Structure", 26.5, DARK_CRIMSON, True, PP_ALIGN.CENTER),
        ],
        valign=MSO_ANCHOR.MIDDLE,
    )
    add_tb(
        slide,
        0.50,
        2.85,
        9.00,
        0.95,
        [
            ("Brando Miranda", 18.0, MUTED, True, PP_ALIGN.CENTER),
            ("Stanford Trustworthy AI Research (STAIR) Lab · November 29, 2026", 15.5, MUTED, False, PP_ALIGN.CENTER),
        ],
    )
    add_tb(
        slide,
        0.20,
        4.04,
        9.60,
        0.58,
        [
            ("Transactions on Machine Learning Research (TMLR) Addition Draft (Archive Expts 01–11)", 10.8, DARK_CRIMSON, True, PP_ALIGN.CENTER),
            ("& Follow-Up Complexity-vs-Alignment / Graphics Processing Unit (GPU) Series (Expts 11–25, GPU g1)", 10.6, DARK_CRIMSON, True, PP_ALIGN.CENTER),
        ],
    )
    add_tb(
        slide,
        0.50,
        4.88,
        9.00,
        0.45,
        [(f"{REPO_URL} · main @ {SRC_COMMIT} (11-29-2026)", 10.5, MUTED, False, PP_ALIGN.CENTER)],
    )
    add_tb(slide, 9.28, 5.14, 0.44, 0.30, [("1", 10.5, MUTED, False, PP_ALIGN.RIGHT)], margin=(0.0, 0.0, 0.0, 0.0))
    slide.notes_slide.notes_text_frame.text = (
        "Title slide. The Difficulty Confound: Training Exposure, Complexity, and Shared Structure. "
        "Date: 11-29-2026 (main @ fa1b81f3). Covers two research tracks plus early GPU pilots: "
        "(1) Archived exact 3-digit addition series (experiments/archive/01_* through 11_*) and Transactions on Machine Learning Research (TMLR) manuscript draft "
        "(paper_latex_and_notes/tmlr/main.tex — note TMLR draft marks coauthors and affiliation provisional/unconfirmed; "
        "COLLABORATION_ONBOARDING.md notes collaborator Laolu Oguneye); "
        "(2) Complexity-versus-alignment and shared-structure series (16 studies: experiments/11_* through 25_* including 22b, plus archive/16_*); "
        "(3) Real large language model (LLM) GPU plans (experiments/gpu/, g1 pilot + 3-seed re-grade complete; 40M-token main tier ready)."
    )


def build_slide_2(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 1 · WHY IT MATTERS",
        "Benchmark difficulty confounds task demand\nwith training history",
        "① Why it matters → ② Addition reversals & probes → ③ Complexity vs. alignment → ④ Similarity, step floor & LLMs",
        "Observed failure alone never establishes intrinsic difficulty without knowing what the model practiced.",
        f"Source: README.md, experiments/README.md, paper_latex_and_notes/tmlr/01_introduction.tex ({REPO_URL}, main @ {SRC_COMMIT}). LLM = large language model.",
        2,
        "Part 1 — Why it matters. Core hypothesis (README.md, TMLR Sec. 1): a measured benchmark score mixes intrinsic task demand "
        "with the learner's training history. Across 11 archived 3-digit addition studies (Archive 01–11) and 16 complexity-versus-alignment "
        "/ shared-structure studies (Expts 11–25 including 22b and archive/16) plus GPU plans g1–g3, we hold the evaluation skill and test items fixed while "
        "manipulating training exposure, computable complexity K, target share alpha, and non-target similarity.",
    )
    add_tb(
        slide,
        0.33,
        1.68,
        4.50,
        2.45,
        [
            ("Controlled research program on one repo", 13.0, BLACK, True, PP_ALIGN.CENTER),
            ("28 Studies", 38.0, CRIMSON, True, PP_ALIGN.CENTER),
            ("11 addition (Archive 01–11) + 16 complexity/structure (11–25 incl. 22b, archive/16) + GPU g1", 10.0, SLATE, False, PP_ALIGN.CENTER),
        ],
        fill=CARD_TINT,
        border=CRIMSON,
        rounded=True,
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0.14, 0.14, 0.12, 0.12),
    )
    add_tb(
        slide,
        5.16,
        1.68,
        4.50,
        2.45,
        [
            ("Evaluation items and exact checker stay fixed", 13.0, BLACK, True, PP_ALIGN.CENTER),
            ("0 Overlap", 38.0, SLATE, True, PP_ALIGN.CENTER),
            ("Disjoint test sets + swapped operands excluded; pre-registered gates retained even on failure", 10.5, SLATE, False, PP_ALIGN.CENTER),
        ],
        fill=CARD_GRAY,
        border=BORDER_GRAY,
        rounded=True,
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0.14, 0.14, 0.12, 0.12),
    )


def build_slide_3(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 2 · PHENOMENON",
        "Controlled training exposure reverses addition\ndifficulty rankings across widths and architectures",
        "Lead = favored minus unfavored test accuracy (pp); whiskers = 95% 8-seed block bootstrap CI (20,000 draws).",
        "The exact same test items flip between 'easy' and 'hard' solely from training mixture.",
        f"Sources: Archive Expts 03, 06, 10, 11 RESULTS_*.md ({REPO_URL}, main @ {SRC_COMMIT}). pp = percentage points; CI = confidence interval; MLP = multilayer perceptron; TV = total variation.",
        3,
        "Part 2 — Ranking reversal. Archive Expt 03 (200 trajectories, answer-matched 9:1 no-carry vs two-carry): leads of 25.30 [23.14, 27.26] pp "
        "and 24.58 [22.88, 26.19] pp across all 5 widths (residual carry main effect 0.36 [-0.60, 1.40] pp). Archive Expt 06 (50%/50% per-column "
        "carry-marginal matched, input-digit TV cut >11x from 0.443 to 0.0398): isolated single carries lead by 22.35 [20.60, 24.00] pp "
        "at q=0.10, cascading two-carry leads by 17.74 [14.62, 21.12] pp at q=0.90. Archive Expt 11 (causal transformers, T_pre=300 shorter pretraining horizon): "
        "15.67 [12.13, 19.10] pp and 15.70 [12.89, 18.17] pp across all 5 widths (vs Expt 10 saturation at 1,500 steps: pooled 2.84 / 0.87 pp, NOT_ESTABLISHED).",
    )
    slide.shapes.add_picture(str(ASSETS / "chart_s3_reversals.png"), Inches(0.33), Inches(1.62), Inches(5.85), Inches(2.68))
    add_rich_card(
        slide,
        6.35,
        1.62,
        3.31,
        2.68,
        "What it shows & caveats",
        [
            ("Answer-matched (Expt 03): ", "identical answer histograms still yield 25.30 / 24.58 pp reversals across 5 MLP widths."),
            ("Carry-marginal matched (Expt 06): ", "fixing 50% ones / 50% tens carries (input-digit TV 0.0398) keeps 22.35 / 17.74 pp compositional reversals."),
            ("Transformers (Archive 10 vs 11): ", "Expt 10 saturates (>99.8% at w≥64, all 5 gates NOT_ESTABLISHED); shorter pretraining T_pre=300 restores 15.67 / 15.70 pp reversals."),
        ],
        body_size=9.4,
        title_size=12.4,
        space_after=4.5,
    )


def build_slide_4(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 2 · PHENOMENON",
        "Exposure reverses online MDL and RLVR\nin MLPs—yet transformer limits remain",
        "Heterogeneous pretraining (q_pre in {0.1..0.9}); online minimum description length (MDL) and 0/1 RLVR (q_post = 0.50).",
        "In MLPs, training history governs learning cost and RL gain without hurting mastered controls; causal transformers diverge on online MDL.",
        f"Sources: Archive Expts 05, 07, 08, 11 RESULTS_*.md ({REPO_URL}, main @ {SRC_COMMIT}). RLVR = reinforcement learning (RL) with verifiable rewards; LOO-GRPO = leave-one-out Group Relative Policy Optimization; NE = NOT_ESTABLISHED.",
        4,
        "Slide 4 details. Archive Expt 05 (MLP supervised): recovers 87.55% [83.60, 90.72] of two-carry gap, control +1.09 [+0.33, +1.89] pp (SUPPORTED; repair gate -0.82% NOT_ESTABLISHED). "
        "Archive Expt 07 (MLP carry-matched, Voita & Titov 2020 prequential online MDL): unfavored-minus-favored online MDL reverses (0.4423 [0.4043, 0.4824] vs 0.1773 [0.1525, 0.2016] bits/item; "
        "Gate 2a SUPPORTED), recovery 104.29% [101.45, 107.53], control +5.13 [+4.13, +6.38] pp, but Gate 4 NOT_ESTABLISHED because pooled target accuracy is 81.09% "
        "[79.51, 82.88] < 85% (width 32 at 27.80%). Archive Expt 08 (MLP pure 0/1 RLVR, LOO-GRPO G=16): RL gain U = Acc_1000 - Acc_0 reverses (+29.07 / +32.70 pp, Gate 3 SUPPORTED), "
        "recovers 78.23% [72.58, 84.23], control +6.45 [+4.69, +7.91] pp (Gate 4 SUPPORTED). Archive Expt 11 (causal transformer T_pre=300): Gate 2a online MDL reversal NOT_ESTABLISHED "
        "(0.0666 vs -0.0006 bits/item); Gate 4 recovery 201.55% and control +15.94 pp, but initial-gap lower bound 12.13 < 15.0 pp minimum -> NOT_ESTABLISHED.",
    )
    add_styled_table(
        slide,
        0.33,
        1.64,
        9.33,
        2.62,
        ["Study & Learner", "Metric & Contrast (95% 8-Seed CI)", "Control Δ (Post − Pre, ≥ −5 pp)", "Prospective Gate Verdict"],
        [
            [
                "Archive Expt 05 · MLP Supervised\n(heterogeneous q_pre)",
                "Two-carry recovery 87.55% [83.60, 90.72]\n(56.54% → 90.70%)",
                "+1.09 [+0.33, +1.89] pp\n(95.55% → 96.64%)",
                "Remediation: SUPPORTED\n(repair gate −0.82% NE)",
            ],
            [
                "Archive Expt 07 · MLP Carry-Matched\n(online prequential MDL)",
                "Online MDL (unfav − fav): 0.4423 vs 0.1773 bits/item\nRecovery 104.29% [101.45, 107.53]",
                "+5.13 [+4.13, +6.38] pp\n(79.11% → 84.24%)",
                "Gate 2a MDL: SUPPORTED\nGate 4: NOT_ESTABLISHED (81.09% < 85%)",
            ],
            [
                "Archive Expt 08 · MLP 0/1 RLVR\n(LOO-GRPO, G = 16)",
                "RL gain U = Acc_T − Acc_0 (unfav − fav): 29.07 / 32.70 pp\nRecovery 78.23% [72.58, 84.23]",
                "+6.45 [+4.69, +7.91] pp\n(77.81% → 84.26%)",
                "Gate 3 & Gate 4: SUPPORTED\n(additive RL law −15.78% NE)",
            ],
            [
                "Archive Expt 11 · Causal Transformer\n(T_pre = 300, 5 widths)",
                "Online MDL (unfav − fav): 0.0666 vs −0.0006 bits/item\nRecovery 201.55% [181.21, 234.28]",
                "+15.94 [+14.18, +17.80] pp\n(83.99% → 99.93%)",
                "Gate 2a & Gate 4: NOT_ESTABLISHED\n(reverse MDL null; CI lo 12.13 < 15 pp)",
            ],
        ],
        [2.12, 2.88, 1.80, 2.53],
        font_size=8.6,
        header_size=9.3,
        highlight_col=3,
    )


def build_slide_5(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 2 · FORECASTING",
        "Starting-loss probes cut forecast error\nonly when checkpoints have distinct histories",
        "Relative RMSE reduction (%) adding probed starting difficulty D_m0 vs baseline law (8 seeds, 192 held-out targets).",
        "A difficulty probe measures checkpoint-specific state: it adds 19%–57% under varied history, vs <4% after shared warmup.",
        f"Sources: Archive Expts 03–09, 11 RESULTS_*.md ({REPO_URL}, main @ {SRC_COMMIT}). RMSE = root mean squared error; CI = confidence interval.",
        5,
        "Slide 5 — Predictive laws and structural repairs. Under shared q=0.50 warmup, stable_difficulty adds only 3.48% [1.12, 6.24] (Expt 04) "
        "and 1.94% [-3.10, 6.50] (Expt 06), both NOT_ESTABLISHED (<10%). Under heterogeneous pretraining, stable_difficulty cuts held-out RMSE by "
        "47.20% [42.88, 53.08] (Expt 05), 36.22% [32.45, 40.51] loss and 56.93% [55.01, 58.67] online MDL (Expt 07), 39.87% [36.20, 50.17] post-RLVR loss (Expt 08), "
        "and 18.84% [5.88, 34.16] transformer online MDL (Archive Expt 11; final loss 0.99% NOT_ESTABLISHED). Structural repairs: Expt 04 monotone ridge cuts Expt 04 fresh-seed "
        "unconstrained blow-up 1.94e12 -> 0.4835 bits (100.00%, SUPPORTED; repairing Expt 03's 292.79-bit failure); Expt 09 headroom-bounded U_hat = (1-Acc_0)(1-exp(-r)) cuts "
        "overshoot 17.62 -> 4.63 pp (73.72% [70.43, 77.26], 128 -> 0 invalid forecasts, SUPPORTED), while inner probes (8.10%) and rollout learning-signal density rho(G) beyond G (0.96%) remain NOT_ESTABLISHED.",
    )
    slide.shapes.add_picture(str(ASSETS / "chart_s5_forecasts.png"), Inches(0.33), Inches(1.62), Inches(5.85), Inches(2.68))
    add_rich_card(
        slide,
        6.35,
        1.62,
        3.31,
        2.68,
        "Structural repairs & failed gates",
        [
            ("Expt 04 monotone ridge: ", "repairs unconstrained blow-up (1.94e12 → 0.4835 bits; 100.00% [99.90, 100.00], 0/192 invalid; SUPPORTED)."),
            ("Expt 09 headroom bound: ", "replaces Expt 08 additive RL gain law (−15.78% pooled) with U_hat = (1−Acc_0)(1−e^−r): 73.72% [70.43, 77.26] RMSE cut, 128 → 0 invalid (SUPPORTED)."),
            ("Limits retained: ", "Expt 09 inner probes (8.10%) & rollout learning-signal density ρ(G) (0.96%) and Archive Expt 11 final loss (0.99%) are NOT_ESTABLISHED."),
        ],
        body_size=9.1,
        title_size=12.2,
        space_after=4.0,
    )


def build_slide_6(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 3 · COMPLEXITY VS ALIGNMENT",
        "Next series crosses computable complexity K\nwith hand-set target alignment α",
        "Moving beyond 3-digit addition: measuring data-bill ratio E = e_α / e_K across exact descriptions.",
        "Where E > 1 alignment dominates the data bill; where E < 1 intrinsic complexity K dominates; proposed proxies fail before real data.",
        f"Sources: experiments/ideas/complexity_vs_alignment/README.md, Expts 14 & 15 RESULTS_*.md ({REPO_URL}, main @ {SRC_COMMIT}). DFA = deterministic finite automaton; DSL = domain-specific language; HMM = hidden Markov model; CPU = central processing unit; LSTM = long short-term memory.",
        6,
        "Slide 6 — Complexity vs alignment framework and proxy check. Excess loss eps = L_target - L* (exact Bayes entropy floor L*). "
        "Data bill T*(K, alpha) = tokens to cross eps*. We fit M_K_coef (complexity shifts coefficient), M_K_exp (shifts exponent), and M_K_both "
        "and measure E = e_alpha / e_K. Crucially, two proxy checks failed before scaling to real data: Expt 14 found Task2Vec norm does NOT track exact K "
        "(DFA Spearman -0.36 [-0.56, -0.16], partial +0.02; DSL +0.19, partial -0.07; Gates 1–5 NOT_ESTABLISHED) and instead tracks probe head easiness "
        "(-0.96 with loss); Expt 15 found measured alpha_hat_c stays nearly flat on DFA (0.699 to 0.700; rho down to -0.158, Gates 1 & 4b NOT_ESTABLISHED; "
        "G2–G3 vacuous/refit SUPPORTED; G4a soft relevance +11.2% RMSE cut SUPPORTED).",
    )
    cards = [
        (
            0.33,
            "1 · Exact Complexity K",
            "Computable description lengths (not universal K): minimal DFA states via Hopcroft (DFA Expt 11, 19–21), shortest DSL program (Expt 12), HMM hidden states & bits (Expts 13, 17, 23–25), and 8-digit carry length (Expt 16).",
        ),
        (
            3.56,
            "2 · Hand-Set Alignment α",
            "Vary target fraction α ∈ [0.01, 1] against distractors (same family, copied states, word soup, or disjoint vocab) and compare fitted-law vs. model-free bills T* to reach excess loss ε*.",
        ),
        (
            6.79,
            "3 · Elasticity Ratio E = e_α / e_K",
            "Compare data-bill slope in 1/α (e_α) vs. K (e_K): E > 1 means target share dominates; E < 1 means complexity dominates. DFA Expt 11 CPU LSTM & Expt 19 transformer stalled on large DFAs.",
        ),
    ]
    for idx, (cx, title, body) in enumerate(cards):
        add_rich_card(slide, cx, 1.56, 2.86, 1.58, title, [("", body)], tint=(idx == 2), body_size=9.0, title_size=11.4, space_after=1.5)
        if idx < 2:
            add_tb(slide, cx + 2.86, 2.15, 0.36, 0.40, [("→", 18.0, CRIMSON, True, PP_ALIGN.CENTER)], margin=(0, 0, 0, 0))

    add_rich_card(
        slide,
        0.33,
        3.23,
        9.33,
        1.07,
        "Why proxy metrics failed validation before real data (Expts 14 & 15)",
        [
            ("Task2Vec norm ≠ K (Expt 14): ", "DFA Spearman −0.36 [−0.56, −0.16] (partial +0.02); DSL +0.19 (partial −0.07); tracks head fit (−0.96); Gates 1–5 NOT_ESTABLISHED."),
            ("Measured α_hat_c ≠ true α (Expt 15): ", "combined α_hat_c moves 0.699 → 0.700 on DFA (ρ down to −0.158; G1 & G4b NOT_ESTABLISHED); soft relevance cuts RMSE 11.2% (G4a SUPPORTED)."),
        ],
        body_size=8.6,
        title_size=10.6,
        space_after=2.0,
    )


def build_slide_7(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 3 · COMPLEXITY VS ALIGNMENT",
        "Scale shrinks complexity cost (G6), while\ncensoring-aware crossing puts E ≈ 1 (Exp 13-GPU)",
        "Exp 13-GPU: 360 transformer runs (S 3.2M / M 25M / L 85M, 5 HMM levels, 4 α, 3 seeds, ε* = 0.02 bits/token).",
        "Bigger transformers pay less for complexity (M_K drops 4.75→1.83), and Tobit crossing times show neither dial dominates (E ≈ 1).",
        f"Sources: Expt 13-GPU RESULTS_ginc_hmm_gpu.md, AT1346_censoring_reanalysis/README.md, Expt 16 RESULTS_carry_crossed.md ({REPO_URL}, main @ {SRC_COMMIT}). HMM = hidden Markov model.",
        7,
        "Slide 7 — Exp 13-GPU & Exp 16b. Exp 13-GPU (360 runs on Stanford Network Analysis Project [SNAP] A100/H200): G1 SUPPORTED (model-free M_K 7.57 [7.16, 8.39], two-stage [6.48, 8.63]), "
        "G5 SUPPORTED (r_alpha early 0.927 vs late 0.437), G6 SUPPORTED (M_K(L)/M_K(S) = 0.386 [0.33, 0.493]). G2 (14% overall, fails held-out n=32: 0.581 vs 0.576), "
        "G3a, G3b, G4 (fitted E = 0.575 [0.567, 0.586], falling 0.799 -> 0.466 -> 0.361, vs model-free E_mf 1.18 at eps=0.04 for S and 1.01/1.15 at eps=0.02 for M/L) all NOT_ESTABLISHED. "
        "Caveat: 184/360 runs right-censored at eps*=0.02; exploratory Tobit reanalysis yields E = 1.09 [1.06, 1.12] at eps*=0.02 (1.03 at 0.05, 0.98 at 0.10). "
        "Exp 16b (240 8-digit GPU transformer shards): G3a SUPPORTED (kappa 0.476 [0.448, 0.528]), E = 1.06 [0.905, 1.44] (G1, G2, G3b, G4–G7 NOT_ESTABLISHED); 16a MLP E = 22.4 [18.1, 28.9] (G4 SUPPORTED).",
    )
    slide.shapes.add_picture(str(ASSETS / "chart_s7_exp13gpu.png"), Inches(0.33), Inches(1.62), Inches(5.72), Inches(2.68))
    add_rich_card(
        slide,
        6.22,
        1.62,
        3.44,
        2.68,
        "Verdicts & censoring caveat",
        [
            ("G1, G5, G6 SUPPORTED: ", "M_K = 7.57 (n=128 vs 8); larger L model cuts law M_K to 0.39 [0.33, 0.49] of S."),
            ("G2, G3a, G3b, G4 NOT_ESTABLISHED: ", "fitted law gives E = 0.58 [0.57, 0.59], falling 0.80 → 0.36 with size; model-free E_mf ≈ 1.0–1.2."),
            ("Censoring reanalysis (exploratory): ", "184/360 runs (51%) right-censored at ε* = 0.02; Tobit regression gives E = 1.09 [1.06, 1.12] (0.98 at 0.10)."),
            ("Exp 16b (8-digit arithmetic): ", "240 GPU shards give E = 1.06 [0.905, 1.44] (G3a SUPPORTED; G1, G2, G3b, G4–G7 NOT_ESTABLISHED)."),
        ],
        body_size=8.8,
        title_size=12.0,
        space_after=3.5,
    )


def build_slide_8(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 4 · MECHANISM",
        "Similarity acts as a cliff at 80% overlap,\nand leaves elasticity ratio E near 1 (Exp 24)",
        "918 runs (n ∈ {8, 32, 64}, α ∈ [0.01, 1], S & M transformers to 2^28 tokens, ε* = 0.1 bits/token, Tobit 2-stage bootstrap).",
        "Similarity sets the overall price of learning via a cliff (copy20 vs ≥50% different), without flipping which dial dominates.",
        f"Source: experiments/24_similarity_alignment_complexity/RESULTS_similarity_alignment.md, gates.json ({REPO_URL}, main @ {SRC_COMMIT}).",
        8,
        "Slide 8 — Exp 24 (918/918 runs verified on SNAP skampere2). Only near-copies (copy20, 80% shared transitions) make both target share and complexity cheap "
        "(e_alpha = 0.188, e_K = 0.203). Already at copy50, e_alpha = 0.514 matches family (0.564) and disjoint (0.522). G4 SUPPORTED (e_K > 0 at every level in all 3 seeds). "
        "G1 NOT_ESTABLISHED (disjoint - copy20 = 0.334 [0.307, 0.361], but strict monotone order fails because family > disjoint); G2 NOT_ESTABLISHED (E_disjoint = 0.872 [0.796, 0.984], "
        "below 1, opposite direction); G3 NOT_ESTABLISHED (linear shared-fraction law raises held-out copy50 RMSE by 29%, 0.41 -> 0.53; relative reduction -29% [-36%, -24%]); "
        "G5 NOT_ESTABLISHED (M lowers e_alpha across all levels). Open puzzle: why does completely disjoint data yield e_alpha = 0.522 instead of 1.0?",
    )
    slide.shapes.add_picture(str(ASSETS / "chart_s8_exp24.png"), Inches(0.33), Inches(1.62), Inches(5.72), Inches(2.68))
    add_rich_card(
        slide,
        6.22,
        1.62,
        3.44,
        2.68,
        "G4 SUPPORTED; G1–G3, G5 NOT_ESTABLISHED",
        [
            ("Cliff, not ramp (G1, G3 fail): ", "copy20 cuts e_α by 0.334 [0.307, 0.361] (disjoint − copy20), while copy50 acts like family/disjoint; linear law raises copy50 RMSE 29% (rel. cut −29%)."),
            ("E never flips (G2 fails): ", "E = 0.93 (copy20), 1.10 (copy50), 0.98 (family), 0.87 [0.80, 0.98] (disjoint)."),
            ("Scale helps uniformly (G5 fails): ", "size M lowers e_α similarly for copy50, family, and disjoint (0.16–0.19)."),
            ("Open puzzle: ", "why does disjoint data give e_α = 0.52 instead of 1? → Tested in Exp 25."),
        ],
        body_size=8.8,
        title_size=12.0,
        space_after=3.5,
    )


def build_slide_9(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 4 · MECHANISM",
        "Disjoint dilution costs half price mostly\nfrom an optimizer-step floor, not transfer (Exp 25)",
        "Exp 25: 2,880 verified SNAP H200 runs (n ∈ {8, 32}, α ∈ [0.02, 1], 5 LRs 0.5×–8×, S & M, ε* = 0.1 bits/token).",
        "Even when non-target documents give zero gradient (masked), e_α = 0.438: ~90%–93% of α=1 tokens are a step floor T0.",
        f"Source: experiments/25_alpha_elasticity_diagnosis/RESULTS_alpha_elasticity.md, gates.json ({REPO_URL}, main @ {SRC_COMMIT}). SNAP = Stanford Network Analysis Project; LR = learning rate; iid = independent and identically distributed.",
        9,
        "Slide 9 — Exp 25 (2,880/2,880 shards float64 replay diff = 0; verify25.py PASS; merged in pull request #30). Tests 4 hypotheses on Exp 24's n=8,32 disjoint pools: "
        "G1 NOT_ESTABLISHED: tuned-minus-4x LR difference = -0.0187 [-0.0501, 0.0151] (caveat: 33/64 tuned LR choices sit on 0.5x or 8x grid edges; 3/4 alpha=1 chose 8x). "
        "G2 SUPPORTED: e_alpha(masked) = 0.438 [0.391, 0.458] < 1 in all 3 seeds. G3 SUPPORTED: e_alpha(masked) - e_alpha(hmm) = 0.0731 [0.0245, 0.104] (real HMMs help slightly). "
        "G4 SUPPORTED: e_alpha(iid) - e_alpha(hmm) = 0.0882 [0.0427, 0.131] (word soup does not help). G5 SUPPORTED: hmm e_alpha low minus high (hinge alpha=0.2) = 0.438 [0.37, 0.565] "
        "(0.101 [0.0101, 0.165] above 0.2 vs 0.540 [0.511, 0.592] below). Exploratory log-space fit T* ≈ T0 + T1/alpha puts 90%–93% of alpha=1 bill in fixed steps T0.",
    )
    slide.shapes.add_picture(str(ASSETS / "chart_s9_exp25.png"), Inches(0.30), Inches(1.62), Inches(5.85), Inches(2.68))
    add_rich_card(
        slide,
        6.28,
        1.62,
        3.38,
        2.68,
        "G2–G5 SUPPORTED; G1 NOT_ESTABLISHED",
        [
            ("G2 (batch step floor): ", "masked distractors (zero gradient) still give e_α = 0.438 [0.391, 0.458]."),
            ("G3 & G4 (small real-HMM boost): ", "hmm lowers e_α by 0.0731 [0.0245, 0.104] vs masked; word soup (iid) gives no boost (0.0882 [0.0427, 0.131] above hmm)."),
            ("G5 (hinge at α = 0.2): ", "0.101 above α = 0.2 vs 0.540 below (low − high = 0.438 [0.37, 0.565]); exploratory T* ≈ T0 + T1/α puts 90%–93% in fixed steps T0."),
            ("G1 caveat: ", "tuned − 4× LR = −0.0187 [−0.0501, 0.0151], but 33/64 tuned choices hit 0.5×/8× edges."),
        ],
        body_size=8.7,
        title_size=11.6,
        space_after=3.0,
    )


def build_slide_10(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 4 · REAL DATA",
        "On real images and text, shared structure\ndrives transfer and beats gzip (Exp 22 & 22b)",
        "Scratch ViT on held-out CIFAR-100 (split-level 95% CIs) & text transformer on 20 Newsgroups (unit CIs).",
        "Zero shared structure gives zero transfer (P1); structure beats gzip complexity (P3), while vision margin ρ ≈ 0.49 misses 0.6 (P2).",
        f"Sources: Expt 22 & 22b RESULTS.md ({REPO_URL}, main @ {SRC_COMMIT}). ViT = Vision Transformer; R² = variance explained; PAD = proxy A-distance.",
        10,
        "Slide 10 — Real-data shared structure (Expts 22 & 22b). Exp 22 (154 runs on FarmShare L40S, 5 splits): vision (n=100 pairs) P1 SUPPORTED "
        "(shuffled-map transfer -0.014 [-0.032, 0.006] vs real 0.487 [0.420, 0.555]), P2 NOT_SUPPORTED (margin rho = 0.498 [0.324, 0.642] < 0.6 bar), "
        "P3 SUPPORTED (R^2 margin minus R^2 gzip = 0.211 [0.101, 0.310]); text secondary (n=16, unit-level 95% CIs): P1–P3 all SUPPORTED (rho = 0.800 [0.505, 0.946], R^2 diff 0.581). "
        "Exp 22b (300 epochs, 10 splits, 80 runs, n=200, split-level 95% CIs): FarmShare L40S primary confirms P1 (-0.002 [-0.015, 0.010], SUPPORTED), P2 (rho = 0.488 [0.377, 0.595], NOT_SUPPORTED), "
        "P3 (R^2 diff = 0.214 [0.141, 0.294], SUPPORTED); mercury1 A4000 replicate agrees (rho = 0.533 [0.409, 0.641], R^2 diff = 0.259 [0.181, 0.350]). Local verify note: secondary proxy A-distance (PAD) recompute differed on 2/400 units.",
    )
    add_styled_table(
        slide,
        0.33,
        1.60,
        9.33,
        1.86,
        ["Dataset & Study (Scratch Transformers)", "P1: Shuffled-Map (≈ 0)", "Real-Map Transfer / Margin ρ (Bar ≥ 0.6)", "P3: R²(structure) − R²(gzip)"],
        [
            [
                "Expt 22b · CIFAR-100 ViT (Primary)\n300 epochs, 10 splits, 80 runs (n=200)",
                "−0.002 [−0.015, 0.010]\nP1 SUPPORTED",
                "Real: 0.491 [0.472, 0.509]\nρ = 0.488 [0.377, 0.595] → P2 NOT_SUPPORTED",
                "0.223 − 0.010 = +0.214\n[0.141, 0.294] · P3 SUPPORTED",
            ],
            [
                "Expt 22b · CIFAR-100 Replicate\nmercury1 A4000, 80 runs (n=200)",
                "−0.004 [−0.017, 0.009]\nP1 SUPPORTED",
                "ρ = 0.533 [0.409, 0.641]\nP2 NOT_SUPPORTED",
                "+0.259 [0.181, 0.350]\nP3 SUPPORTED",
            ],
            [
                "Expt 22 · 20 Newsgroups Text\nSecondary (8.3M transformer, n=16)",
                "0.022 [−0.131, 0.189]\nP1 SUPPORTED",
                "ρ = 0.800 [0.505, 0.946]\nP2 SUPPORTED",
                "0.701 − 0.120 = +0.581\n[0.230, 0.799] · P3 SUPPORTED",
            ],
        ],
        [2.55, 2.00, 2.50, 2.28],
        font_size=8.5,
        header_size=9.2,
    )
    add_rich_card(
        slide,
        0.33,
        3.58,
        9.33,
        0.72,
        "Synthesis with synthetic studies & verification caveat",
        [
            ("Consistent mechanism: ", "removing shared structure (Expt 17 disjoint & Expt 22b shuffled map) eliminates zero-shot transfer; Exp 22b verify passed except secondary proxy A-distance (PAD) recompute (2/400 units)."),
        ],
        tint=True,
        body_size=8.7,
        title_size=10.5,
        space_after=1.0,
    )


def build_slide_11(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "PART 4 · REAL-LLM PILOT",
        "Early real-LLM test (GPU g1 3-seed)\ndepends on learning rate; main tier unrun",
        "Qwen2.5-0.5B trained for 10M tokens (152 steps) on grade-school (E), olympiad (H), or answer-only (F) math.",
        "Hard olympiad data transfers +15.06 pp to GSM8K at 5e-6 (not worse than E), while E−H flips sign with learning rate.",
        f"Source: experiments/gpu/g1_hard_to_easy_putnam_style_vs_gsm8k/results_3seed/README_regrade.md ({REPO_URL}, main @ {SRC_COMMIT}). GSM8K = Grade School Math 8K.",
        11,
        "Slide 11 — GPU g1 pilot + 3-seed re-grade. Re-graded with pilot decoding engine (as-run torch 2.6.0 base grader differed by +1.52 GSM8K / +1.80 MATH-500, failing 1.5 cap; "
        "re-graded minus pilot base agrees within -0.61 on GSM8K [pass] while MATH-500 is +1.6 pp, 0.1 over 1.5 cap). Base GSM8K = 28.73%, MATH-500 = 20.0%, L4-5 = 8.4%. "
        "At 5e-6: E=42.86±2.45%, H=43.79±0.85%, H-Base = +15.06 [12.6, 17.6] pp, E-H = -0.94 [-2.98, 1.09] pp (P1 >= +3 NOT SUPPORTED). At 2e-5: E=41.01±5.69%, H=39.14±2.56%, E-H = +1.87 [0.03, 3.69] pp; "
        "interaction +2.81 [0.66, 5.03] pp (sign flip LR-dependent, sign not established across 3 seeds). Format-only F collapsed to 8.57% re-graded (11.0 mean tokens in as-run fast-grader log; pilot engine omits token counts), "
        "so format share (-1.34) is invalid. The full 40.0M-token main tier (49 shared runs for g1, g2, g3) has NOT run yet.",
    )
    slide.shapes.add_picture(str(ASSETS / "chart_s11_g1.png"), Inches(0.33), Inches(1.62), Inches(5.72), Inches(2.68))
    add_rich_card(
        slide,
        6.22,
        1.62,
        3.44,
        2.68,
        "Verdicts & strict caveats",
        [
            ("P1 (E − H ≥ +3 at 5e-6) NOT SUPPORTED: ", "E − H = −0.94 [−2.98, 1.09] pp at 5e-6 vs +1.87 [0.03, 3.69] pp at 2e-5 (interaction +2.81 [0.66, 5.03] pp; item CIs)."),
            ("Hard-to-easy transfer: ", "H − Base = +15.06 [12.6, 17.6] pp at 5e-6 (MATH-500 L4–5 H − E = +1.40 [−1.78, 4.58] pp)."),
            ("Control & grader caveats: ", "format-only F collapsed to bare boxed answers (8.57%; 11 tokens as-run); re-graded minus pilot MATH-500 base (+1.6 pp) > 1.5 cap."),
            ("Unrun main tier: ", "40.0M-token g1, g2 (poetry), g3 (elasticity) wait to run."),
        ],
        body_size=8.7,
        title_size=12.0,
        space_after=3.5,
    )


def build_slide_12(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "SYNTHESIS",
        "Synthesis: difficulty mixes history, shared\nstructure, complexity K, and optimizer step floors",
        "What 28 studies (Archive 01–11, Expts 11–25 incl. 22b & archive/16, and GPU g1) establish and leave open.",
        "Training exposure shifts difficulty and scaling forecasts track hidden state, while intrinsic complexity K and step floors bound transfer.",
        f"Sources: README.md, experiments/README.md, experiments/archive/README.md ({REPO_URL}, main @ {SRC_COMMIT}).",
        12,
        "Slide 12 — Synthesis across all three tracks. Balances verified positive findings (ranking reversals under answer & carry-marginal matching, "
        "heterogeneous-history probe forecast reductions, headroom-bounded RLVR repair, scale reducing complexity cost M_K, shared-structure transfer on CIFAR-100/20 Newsgroups, "
        "and Exp 25's batch step-limit + sequential-HMM substitution) against every open gap and failed gate.",
    )
    add_rich_card(
        slide,
        0.33,
        1.64,
        4.55,
        2.64,
        "What the evidence supports",
        [
            ("History reverses difficulty: ", "matched-answer (25.3 / 24.6 pp), carry-matched (22.4 / 17.7 pp), online MDL (Expt 07), RLVR gain (29.1 / 32.7 pp), and T_pre=300 transformers (15.7 / 15.7 pp)."),
            ("Probes & bounds repair forecasts: ", "probes cut RMSE 19%–57% when histories differ; monotone ridge (Expt 04) & headroom cap (Expt 09, 73.72%) eliminate blow-up/overshoot."),
            ("Scale, structure & step floors: ", "bigger models cut complexity M_K (Expt 13-GPU G6: 0.39); shared structure drives real transfer (Expt 22/22b); step floor T0 explains ~90% of α=1 bill (Expt 25)."),
        ],
        tint=True,
        body_size=9.4,
        title_size=12.5,
        space_after=4.5,
    )
    add_rich_card(
        slide,
        5.11,
        1.64,
        4.55,
        2.64,
        "Open gaps & retained failed gates",
        [
            ("Failed addition gates: ", "Expt 01 retention (−6.08 pp); Expt 07 Gate 4 (81.09% < 85%); Archive Expt 11 online-MDL reversal, Gate 4 (CI lo 12.13 < 15 pp), and final loss (0.99%)."),
            ("Proxy & elasticity limits: ", "Task2Vec ≠ K (Expt 14); α_hat_c flat on DFA (Expt 15); E stays near 1 in Expts 13-GPU (Tobit 1.09), 16b (1.06), and 24 (0.87–1.10)."),
            ("Exp 25 grid edges & unrun LLMs: ", "33/64 tuned LR choices hit 0.5×/8× bounds (3/4 α=1 chose 8×); 40M-token real-LLM g1/g2/g3 main tier is not yet run."),
        ],
        tint=False,
        title_color=CHARCOAL,
        body_size=9.4,
        title_size=12.5,
        space_after=4.5,
    )


def build_slide_13(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "NEXT STEPS",
        "Conclusions & next steps: test the step floor,\nrun GPU g1–g3, and publish both papers",
        "All code, checksums, and pre-registered designs are consolidated on main (Experiment 26 is the next free folder).",
        "",
        f"Sources: experiments/README.md, experiments/ideas/COLLABORATION_ONBOARDING.md, experiments/gpu/README.md ({REPO_URL}, main @ {SRC_COMMIT}).",
        13,
        "Slide 13 — Conclusions and next steps. (1) Experiment 26: vary batch size at fixed alpha and extend LR grid above 8x to test T* ≈ T0 + T1/alpha directly. "
        "(2) Dispatch 49-run 40M-token main tier of GPU plans g1 (hard-to-easy), g2 (math-to-poetry), and g3 (real-LLM elasticity E) on Qwen2.5-0.5B/1.5B (~24 A100-h), "
        "fixing or dropping collapsed format-only condition F. (3) Finalize TMLR draft (Archive 01–11) + scope Paper 2 (Expts 11–25) + initialize mega_tech_report.pdf and sync Google Doc.",
    )
    items = [
        (
            1.68,
            "1",
            "Experiment 26 — Test Exp 25's batch step floor & LR ceiling:",
            "Vary batch size at fixed target share α and extend learning-rate multipliers above 8× (where 3/4 α = 1 table entries hit the top edge) inside experiments/26_<setup>_start_<DDMonYYYY>/.",
        ),
        (
            2.50,
            "2",
            "Dispatch real-LLM GPU main tier (g1, g2, g3; 49 shared runs):",
            "Train Qwen2.5-0.5B for 40.0M tokens (~24 A100-hours on SNAP or Sherlock) across hard-to-easy (g1), math→poetry transfer (g2), and real-LLM elasticity E (g3), replacing collapsed format condition F.",
        ),
        (
            3.32,
            "3",
            "Publish TMLR Addition Draft & synthesize Complexity-vs-Alignment:",
            "Confirm TMLR coauthors/affiliation for Archive 01–11, draft Paper 2 covering Expts 11–25, build mega_tech_report.pdf (Rule 93), and update the STAIR Lab Google Doc.",
        ),
    ]
    for y, num, lead, body in items:
        circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.36), Inches(y + 0.04), Inches(0.46), Inches(0.46))
        circ.fill.solid()
        circ.fill.fore_color.rgb = CRIMSON
        circ.line.fill.background()
        ctf = circ.text_frame
        ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
        cp = ctf.paragraphs[0]
        cp.alignment = PP_ALIGN.CENTER
        cr = cp.add_run()
        cr.text = num
        style_run(cr, 15.0, WHITE, bold=True)

        box = slide.shapes.add_textbox(Inches(0.95), Inches(y), Inches(8.70), Inches(0.66))
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.02)
        tf.margin_top = Inches(0.02)
        p = tf.paragraphs[0]
        r1 = p.add_run()
        r1.text = lead + " "
        style_run(r1, 11.8, CRIMSON, bold=True)
        r2 = p.add_run()
        r2.text = body
        style_run(r2, 11.3, CHARCOAL, bold=False)

    banner = add_tb(
        slide,
        0.33,
        4.15,
        9.33,
        0.74,
        [
            ("Thank you — Questions?", 21.0, WHITE, True, PP_ALIGN.CENTER),
            (f"{REPO_URL} · 5 backup defense slides follow (Slides 14–18)", 11.0, CARD_TINT, False, PP_ALIGN.CENTER),
        ],
        fill=CRIMSON,
        rounded=True,
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0.1, 0.1, 0.06, 0.06),
    )
    banner.adjustments[0] = 0.08


def build_slide_14(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "BACKUP · 1/5",
        "Backup summary: history confounds difficulty,\nand structure + step budgets govern scaling",
        "Executive takeaways across Archive 01–11 (TMLR), Expts 11–25 (incl. 22b & archive/16), and GPU g1.",
        "Report model, training history, shared structure, and step budget alongside any benchmark difficulty ranking.",
        f"Sources: paper_latex_and_notes/tmlr/, experiments/README.md ({REPO_URL}, main @ {SRC_COMMIT}). TMLR = Transactions on Machine Learning Research; GPU = graphics processing unit; MLP = multilayer perceptron; RMSE = root mean squared error; DFA = deterministic finite automaton; LLM = large language model; LR = learning rate; pp = percentage points.",
        14,
        "Backup 1/5 — Main takeaways (no raw tables; see Backup 2/5–4/5 for evidence). "
        "(1) Headline claim: controlled mixture changes reverse exact 3-digit addition difficulty rankings even after answer and per-column carry-marginal matching, "
        "plus online MDL and RLVR gains in MLPs and accuracy in T_pre=300 causal transformers. "
        "(2) Forecasting & repairs: starting-loss probes reduce held-out RMSE 19%–57% only under heterogeneous histories; monotone ridge and headroom bounds fix blow-up/overshoot. "
        "(3) Complexity, structure & step floors: scale cuts complexity cost M_K, E stays near 1 under censoring/similarity, shared structure drives real transfer, and fixed step budget T0 "
        "explains why unrelated dilution costs half price. "
        "(4) Boundary & open tests: Task2Vec/alpha_hat_c proxies fail; LLM g1 is learning-rate dependent; 40M-token g1–g3 main tier is unrun.",
        backup=True,
        takeaway_y=4.44,
    )
    cards = [
        (
            "1 · Exposure reverses difficulty",
            [
                ("", "On fixed exact 3-digit addition items, changing training mixture flips which carry strata look harder."),
                ("", "Reversal persists after exact answer matching, 50%/50% carry matching, online minimum description length (MDL) & reinforcement learning (RL) with verifiable rewards (RLVR) in MLPs, and T_pre=300 transformers."),
            ],
        ),
        (
            "2 · Probes & structural bounds",
            [
                ("", "Probing starting loss cuts held-out RMSE by 19%–57% only when checkpoints come from distinct pretraining histories (<4% after shared warmup)."),
                ("", "Monotone ridge and a headroom bound eliminate forecast blow-up and ceiling overshoot."),
            ],
        ),
        (
            "3 · Structure & step budgets",
            [
                ("", "Bigger transformers cut complexity cost M_K (G6); with censoring/similarity, alignment-to-complexity ratio E stays near 1."),
                ("", "Shared structure drives real image/text transfer; a fixed optimizer-step floor (T0) explains why unrelated dilution costs ~half price."),
            ],
        ),
        (
            "4 · Boundary & open LLM test",
            [
                ("", "Proposed proxies fail validation: Task2Vec norm ≠ K (Expt 14); measured alignment α_hat_c is nearly flat on DFAs (Expt 15)."),
                ("", "Early Qwen2.5-0.5B g1 test shows LR-dependent easy-only − hard-only (−0.94 vs +1.87 pp); 40M-token g1–g3 main tier remains unrun."),
            ],
        ),
    ]
    w = 2.20
    gap = 0.176
    for i, (t, b) in enumerate(cards):
        add_rich_card(slide, 0.33 + i * (w + gap), 1.58, w, 2.74, t, b, tint=(i == 3), body_size=9.1, title_size=11.4, space_after=4.5)


def build_slide_15(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "BACKUP · 2/5",
        "Result 1: controlled exposure reverses difficulty\nand probes cut forecast error 19%–57% (Archive 01–11)",
        "Exact 3-digit addition (8 seed blocks, 20,000-draw 95% CIs; 192 held-out targets in 03–11, 384 in 02).",
        "Starting-difficulty probes capture hidden training history; failed gates across Expts 01–11 bound the claims.",
        f"Sources: experiments/archive/01_* through 11_* RESULTS_*.md ({REPO_URL}, main @ {SRC_COMMIT}). CI = confidence interval; pp = percentage points; MDL = minimum description length; NE = NOT_ESTABLISHED.",
        15,
        "Backup 2/5 — Core Result 1 (TMLR 3-digit addition series, Archive 01–11). "
        "Controls & counterevidence: Expt 01 recovers 94.34% [92.74, 95.86] but drops no-carry control -6.08 pp (misses -5 pp gate); Expt 02 combined law 6.80% [-3.52, 14.80] "
        "fails 10% gate (384 targets); Expt 04 shared warmup adds 3.48% [1.12, 6.24] (<10%) while monotone ridge repairs unconstrained blow-up (100.00%); Expt 05 repair -0.82% NOT_ESTABLISHED; "
        "Expt 06 shared probe 1.94% & repair 24.19% [-1.83, 40.28] NOT_ESTABLISHED; Expt 07 Gate 4 pooled target 81.09% < 85% NOT_ESTABLISHED; Expt 08 additive RL gain law -15.78% NOT_ESTABLISHED "
        "(overshoots w=384) -> repaired in Expt 09 (73.72%; inner probes 8.10% & learning-signal density 0.96% NE); Expt 10 transformer 1,500-step ceiling saturation (>99.8% at w>=64); "
        "Archive Expt 11 Gate 1 loss (0.99%), Gate 2a reverse MDL (-0.0006), Gate 4 initial-gap CI lo (12.13 < 15.0) NOT_ESTABLISHED.",
        backup=True,
        takeaway_y=4.42,
        headline_size=20.8,
    )
    add_styled_table(
        slide,
        0.33,
        1.58,
        9.33,
        1.92,
        ["Archive Studies", "Reversal / Structural Effect (Point Est.)", "Probe Forecast RMSE Cut (vs. Base)", "Prospective Verdicts"],
        [
            ["Expts 03 & 05 · MLP Supervised", "25.30 / 24.58 pp (03); 87.55% rec, +1.09 ctrl (05)", "Unconstrained blew up (03) → 47.20% (05)", "Rev & 05 probe/ret SUPPORTED; 03 & 05-rep NE"],
            ["Expts 06 & 07 · Carry-Match", "22.35 / 17.74 pp (06); MDL 0.442 vs 0.177 (07)", "1.94% (shared 06) vs 36.22% / 56.93% MDL (07)", "06 rev & 07 MDL SUPPORTED; 06 law & 07 G4 NE"],
            ["Expts 08 & 09 · 0/1 RLVR", "RL gain rev 29.07 / 32.70 pp; rec 78.23%; +6.45 ctrl", "39.87% loss (08); 73.72% headroom repair (09)", "RLVR & repair SUPPORTED; 08 add & 09 inner NE"],
            ["Expts 10 & 11 · Transformer", "15.67 / 15.70 pp (11); >99.8% saturated (10)", "18.84% [5.88, 34.16] online MDL (11)", "11 rev & G2b-MDL SUPPORTED; 11 G1/2a/4 & all 10 NE"],
        ],
        [1.92, 2.82, 2.48, 2.11],
        font_size=8.2,
        header_size=9.0,
    )
    add_rich_card(
        slide,
        0.33,
        3.62,
        9.33,
        0.72,
        "Additional retained failures (equal prominence)",
        [
            ("All other NE gates: ", "01 retention (−6.08 pp); 02 combined 6.80% [−3.52, 14.80]; 04 shared probe 3.48% (ridge repair 100% SUPPORTED); 05 repair −0.82%; 06 repair 24.19%; 08 additive RL gain −15.78%; 09 ρ(G) 0.96%."),
        ],
        tint=True,
        body_size=8.3,
        title_size=10.2,
        space_after=1.0,
    )


def build_slide_16(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "BACKUP · 3/5",
        "Result 2: complexity vs. alignment scales to E ≈ 1,\nand dilution is step-limited (Expts 13–25)",
        "Follow-up complexity-vs-alignment series (synthetic HMMs & 8-digit arithmetic; Tobit data bills, 3 seeds).",
        "Unrelated training data lowers target-share cost mainly via a fixed step budget (T0) and slight structural HMM transfer.",
        f"Sources: Expts 13-GPU, 16, 24, 25 RESULTS_*.md & gates.json ({REPO_URL}, main @ {SRC_COMMIT}). HMM = hidden Markov model; iid = independent and identically distributed; NE = NOT_ESTABLISHED.",
        16,
        "Backup 3/5 — Core Result 2 (Complexity vs Alignment: Expts 13-GPU, 16b, 24, 25). "
        "Exact denominators and CIs: Exp 13-GPU (360 runs, S/M/L transformers, 3 seeds, eps*=0.02): G1 M_K=7.57, G6 M_K(L)/M_K(S)=0.386 [0.33, 0.493], "
        "G4 fitted E=0.575 [0.567, 0.586] vs Tobit exploratory E=1.09 [1.06, 1.12] (184/360 right-censored). Exp 24 (918 runs, 9 targets, S+M, 2-stage bootstrap 20,000 draws): "
        "G4 SUPPORTED; G1-G3, G5 NOT_ESTABLISHED; copy20 e_alpha=0.188 vs disjoint 0.522 (Delta 0.334 [0.307, 0.361]), G3 held-out copy50 RMSE rises 29% (rel. reduction -29% [-36%, -24%]), E = 0.87-1.10. "
        "Exp 25 (2,880 runs, 6 targets, S+M, 2-stage bootstrap 20,000 draws): G2 e_alpha(masked)=0.438 [0.391, 0.458], G3 masked-hmm=0.0731 [0.0245, 0.104], "
        "G4 iid-hmm=0.0882 [0.0427, 0.131], G5 low-high=0.438 [0.37, 0.565], G1 tuned-4x=-0.0187 [-0.0501, 0.0151] (33/64 on 0.5x/8x grid edges).",
        backup=True,
        takeaway_y=4.42,
    )
    cols = [
        (
            "Exp 13-GPU & 16b · Scale vs. E",
            [
                ("Scale cuts complexity cost: ", "G1 M_K = 7.57 [7.16, 8.39]; G6 M_K(L)/M_K(S) = 0.39 [0.33, 0.49] (4.75→1.83); G5 early/late 0.93/0.44 (SUPPORTED)."),
                ("Fitted vs. crossing E: ", "G2/G3a/G3b/G4 NOT_ESTABLISHED (fitted E = 0.58 [0.57, 0.59], 184/360 right-censored at ε* = 0.02)."),
                ("Exploratory Tobit & 16b: ", "censoring-aware E = 1.09 [1.06, 1.12]; 8-digit Exp 16b E = 1.06 [0.905, 1.44] (G3a κ = 0.476 SUPPORTED; G1/2/3b/4–7 NE)."),
            ],
            False,
        ),
        (
            "Exp 24 · Similarity Cliff (918 Runs)",
            [
                ("G4 SUPPORTED (e_K > 0): ", "complexity raises T* at every similarity (e_K = 0.203 copy20; 0.465–0.598 otherwise)."),
                ("Cliff at 80% overlap (G1/G3 fail): ", "copy20 cuts e_α by 0.334 [0.307, 0.361] vs disjoint, while copy50 (0.514) matches family (0.564) & disjoint (0.522); G3 raises copy50 RMSE 29% (cut −29%)."),
                ("G2 & G5 NOT_ESTABLISHED: ", "E stays 0.87–1.10 (disjoint 0.872 [0.796, 0.984]); M helps non-copy20 pools similarly (0.16–0.19)."),
            ],
            False,
        ),
        (
            "Exp 25 · Step Floor (2,880 Runs)",
            [
                ("G2 SUPPORTED (masked): ", "zero-gradient distractors still give e_α = 0.438 [0.391, 0.458]; ~90%–93% of α=1 bill is fixed steps T0."),
                ("G3 & G4 SUPPORTED: ", "real HMMs cut masked by 0.0731 [0.0245, 0.104] (masked − hmm); word soup (iid) sits +0.0882 [0.0427, 0.131] above hmm (iid − hmm)."),
                ("G5 SUPPORTED; G1 NOT_ESTABLISHED: ", "slope jumps 0.101 → 0.540 below α = 0.2; LR tuned − 4× = −0.0187 (33/64 on 0.5×/8× edges)."),
            ],
            True,
        ),
    ]
    w = 2.98
    gap = 0.195
    for i, (t, b, tint) in enumerate(cols):
        add_rich_card(slide, 0.33 + i * (w + gap), 1.60, w, 2.74, t, b, tint=tint, body_size=8.5, title_size=11.0, space_after=3.5)


def build_slide_17(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "BACKUP · 4/5",
        "Result 3 (real data & LLM): shared structure\ndrives transfer; LLM g1 is LR-sensitive",
        "Real-data CIFAR-100 / 20 Newsgroups tests (Expts 22 & 22b) and Qwen2.5-0.5B g1 3-seed re-grade.",
        "Real transfer tracks shared hierarchy over compressed size; early real-LLM g1 shows hard-to-easy gain but depends on LR.",
        f"Sources: Expts 22 & 22b RESULTS.md, experiments/gpu/g1_*/results_3seed/README_regrade.md ({REPO_URL}, main @ {SRC_COMMIT}). ViT = Vision Transformer; GSM8K = Grade School Math 8K; LR = learning rate; pp = percentage points; R² = variance explained; E = easy-only; H = hard-only.",
        17,
        "Backup 4/5 — Real data & boundary conditions. "
        "Left: Expt 22b CIFAR-100 ViT (300 epochs, 10 splits, 80 runs, n=200, split-level 95% CIs): P1 shuffled-map -0.002 [-0.015, 0.010] SUPPORTED vs real 0.491 [0.472, 0.509]; "
        "P2 margin Spearman rho = 0.488 [0.377, 0.595] NOT_SUPPORTED (<0.6); P3 R^2 diff +0.214 [0.141, 0.294] SUPPORTED; mercury1 A4000 replicate rho = 0.533 [0.409, 0.641], R^2 diff +0.259 [0.181, 0.350]; "
        "Expt 22 text (n=16, unit CIs): P1–P3 all SUPPORTED (rho = 0.800). "
        "Right: GPU g1 3-seed re-grade (Qwen2.5-0.5B, 10M tokens, pilot engine): H lifts GSM8K +15.06 [12.6, 17.6] pp over base (28.73%) at 5e-6; E - H = -0.94 [-2.98, 1.09] pp at 5e-6 "
        "(P1 NOT SUPPORTED) vs +1.87 [0.03, 3.69] pp at 2e-5; interaction +2.81 [0.66, 5.03] pp; F collapsed (8.57% re-graded; 11 tok as-run); re-graded minus pilot MATH-500 base (+1.6 pp) > 1.5 cap; 40M-token main tier unrun.",
        backup=True,
        takeaway_y=4.42,
    )
    add_rich_card(
        slide,
        0.33,
        1.62,
        4.55,
        2.72,
        "Real Images & Text (Expts 22 & 22b)",
        [
            ("CIFAR-100 ViT (Expt 22b, n = 200, 10 splits): ", "shuffled class map transfers −0.002 [−0.015, 0.010] (P1 SUPPORTED) vs. real map 0.491 [0.472, 0.509]."),
            ("Margin correlation misses 0.6 (P2): ", "Spearman ρ = 0.488 [0.377, 0.595] primary FarmShare (0.533 [0.409, 0.641] mercury1 replicate) → P2 NOT_SUPPORTED."),
            ("Structure beats gzip (P3 SUPPORTED): ", "R²(margin) − R²(gzip) = +0.214 [0.141, 0.294] (0.223 vs. 0.010); 20 Newsgroups text (n = 16, unit CIs) passes all three (ρ = 0.800)."),
        ],
        tint=False,
        body_size=9.0,
        title_size=11.8,
        space_after=4.5,
    )
    add_rich_card(
        slide,
        5.11,
        1.62,
        4.55,
        2.72,
        "Real-LLM Pilot & Boundaries (GPU g1)",
        [
            ("Hard-to-easy GSM8K (Qwen2.5-0.5B, 10M tokens): ", "at 5e-6, H − Base = +15.06 [12.6, 17.6] pp (28.73% → 43.79%); E − H = −0.94 [−2.98, 1.09] pp (P1 ≥ +3 NOT SUPPORTED)."),
            ("Learning-rate interaction: ", "at 2e-5, E − H flips to +1.87 [0.03, 3.69] pp (interaction +2.81 [0.66, 5.03] pp; seed-level 3-seed t-CIs remain wide)."),
            ("Strict boundary conditions: ", "format condition F collapsed (8.57%; 11 tokens as-run); re-graded minus pilot MATH-500 base (+1.6 pp) > 1.5 cap; 40M-token g1–g3 unrun."),
        ],
        tint=True,
        body_size=9.0,
        title_size=11.8,
        space_after=4.5,
    )


def build_slide_18(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "BACKUP · 5/5",
        "Related work & novelty: separating learner\nhistory from intrinsic item complexity",
        "Four verified literature streams from TMLR 02_related_work.tex and what this repo adds.",
        "TMLR paper (Archive 01–11): fixed-skill reversal, probes, online MDL, headroom RLVR · Follow-up (Expts 11–25): K vs α, step floor, real transfer.",
        f"Sources: paper_latex_and_notes/tmlr/02_related_work.tex, 01_introduction.tex, references.bib ({REPO_URL}, main @ {SRC_COMMIT}). GRPO = Group Relative Policy Optimization; RLVR = reinforcement learning (RL) with verifiable rewards; TV = total variation.",
        18,
        "Backup 5/5 — Related work & novelty (every citation verified directly against paper_latex_and_notes/tmlr/02_related_work.tex and references.bib). "
        "Note TMLR draft (Archive Expts 01–11) contributions vs follow-up series (Expts 11–25 + GPU g1) are explicitly separated.\n"
        "Verified BibTeX entries from references.bib:\n"
        "- kolmogorov1968three: Kolmogorov (1968), Three Approaches to the Quantitative Definition of Information.\n"
        "- rissanen1978modeling: Rissanen (1978), Modeling by Shortest Data Description.\n"
        "- grunwald2008algorithmic: Grunwald & Vitanyi (2008), Algorithmic Information Theory (arXiv:0809.2754).\n"
        "- voita2020information: Voita & Titov (2020), Information-Theoretic Probing with Minimum Description Length (EMNLP).\n"
        "- bengio2009curriculum: Bengio et al. (2009), Curriculum Learning (ICML).\n"
        "- zhang2017understanding: Zhang et al. (2017), Understanding Deep Learning Requires Rethinking Generalization (ICLR).\n"
        "- lake2018generalization: Lake & Baroni (2018), Generalization without Systematicity (ICML).\n"
        "- keysers2020measuring: Keysers et al. (2020), Measuring Compositional Generalization (ICLR).\n"
        "- kaplan2020scaling: Kaplan et al. (2020), Scaling Laws for Neural Language Models (arXiv:2001.08361).\n"
        "- hoffmann2022chinchilla: Hoffmann et al. (2022), Training Compute-Optimal Large Language Models (arXiv:2203.15556).\n"
        "- power2022grokking: Power et al. (2022), Grokking (arXiv:2201.02177).\n"
        "- schaeffer2023mirage: Schaeffer, Miranda & Koyejo (2023), Are Emergent Abilities of Large Language Models a Mirage? (arXiv:2304.15004).\n"
        "- shao2024deepseekmath: Shao et al. (2024), DeepSeekMath (arXiv:2402.03300).\n"
        "- lambert2024tulu3: Lambert et al. (2024), Tulu 3 (arXiv:2411.15124).",
        backup=True,
        takeaway_y=4.42,
    )
    add_styled_table(
        slide,
        0.33,
        1.60,
        9.33,
        2.72,
        ["Literature Stream", "Prior Work (Cited in TMLR Draft 02_related_work.tex)", "What Is Strictly New Here"],
        [
            [
                "Description length &\nonline MDL",
                "Kolmogorov (1968); Grünwald & Vitányi (2008); Rissanen (1978); Voita & Titov (2020) prequential online MDL probing.",
                "TMLR (01–11): holds conditional Kolmogorov complexity fixed while varying mixture; shows online MDL reverses in MLPs & is predicted by probes.",
            ],
            [
                "Curriculum, composition\n& memorization",
                "Bengio et al. (2009) curriculum; Lake & Baroni (2018) & Keysers et al. (2020) compositional generalization; Zhang et al. (2017) random labels.",
                "TMLR (01–11): tests fixed-skill ranking reversal under exact answer & 50%/50% per-column carry matching (TV 0.0398) + shuffled-label control.",
            ],
            [
                "Scaling laws, grokking\n& metric artifacts",
                "Kaplan et al. (2020) & Hoffmann et al. (2022) average scaling; Power et al. (2022) grokking; Schaeffer, Miranda & Koyejo (2023) mirage.",
                "TMLR (01–11): checkpoint starting-loss probes (19%–57% RMSE cut under varied history). Follow-up (11–25): crosses exact K with α + step floor T0.",
            ],
            [
                "Group-relative RL &\nverifiable rewards",
                "Shao et al. (2024) DeepSeekMath (GRPO); Lambert et al. (2024) Tülu 3 (RLVR).",
                "TMLR (08–09): shows pure 0/1 RLVR gain reverses with pretraining history while protecting mastered controls, and repairs overshoot via headroom bound.",
            ],
        ],
        [1.75, 3.65, 3.93],
        font_size=8.5,
        header_size=9.3,
        highlight_col=2,
    )


BUILDERS = [
    build_slide_1,
    build_slide_2,
    build_slide_3,
    build_slide_4,
    build_slide_5,
    build_slide_6,
    build_slide_7,
    build_slide_8,
    build_slide_9,
    build_slide_10,
    build_slide_11,
    build_slide_12,
    build_slide_13,
    build_slide_14,
    build_slide_15,
    build_slide_16,
    build_slide_17,
    build_slide_18,
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-slide", type=int, default=18)
    args = parser.parse_args()

    generate_charts()
    prs = Presentation()
    prs.slide_width = Inches(10.0)
    prs.slide_height = Inches(5.625)

    for fn in BUILDERS[: args.max_slide]:
        fn(prs)

    prs.save(str(OUT_PPTX))
    print(f"Saved {len(prs.slides)} slides to {OUT_PPTX}")


if __name__ == "__main__":
    main()
