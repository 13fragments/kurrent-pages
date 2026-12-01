#!/usr/bin/env python3
"""Render Pareto frontier CSV, SVG, and PNG visuals from leaderboard/leaderboard.json.

Strictly follows D-2026-11-25-01: the ranked Pareto frontier includes only ranked
engines; self-reported maintainer rows (†) and frontier snapshots (‡) are never ranked.
Parameter counts come strictly from Hugging Face Hub safetensors metadata and inspected
local CRNN checkpoints.
"""

from __future__ import annotations

import csv
import json
import math
import subprocess
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEADERBOARD_JSON = ROOT / "leaderboard" / "leaderboard.json"
OUT_DIR = ROOT / "site" / "public" / "assets"

BG = "#fdfdfb"
PANEL_BG = "#f7f8f4"
INK = "#141815"
MUTED = "#5b635c"
GRID = "#dde0d6"
FRAME = "#cdd1c5"
ACCENT = "#25604c"
BLUE = "#2c5d8a"
AMBER = "#7a5300"
AMBER_WASH = "#f6f1da"
GREY = "#7c847d"
FONT = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# Exact verified parameter counts (None when closed or non-neural/undetermined weights)
PARAMS_BY_PREFIX: list[tuple[str, int | None, str, tuple[int, int, str] | None]] = [
    ("LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), with the image step", 1_005_647_872, "LightOnOCR-HGH (img step)", (10, 8, "start")),
    ("LightOnOCR-HGH (b-straub/LightOnOCR-3-1B-Historic-German-Handwriting, revision 47931fbe), uncropped", 1_005_647_872, "LightOnOCR-HGH (uncropped)", (10, -10, "start")),
    ("CHURRO 3B", 3_754_622_976, "CHURRO 3B", (-10, 4, "end")),
    ("Gemma 4 31B", 31_273_088_876, "Gemma 4 31B", (-10, 12, "end")),
    ("Kraken 7.0, kraken-german-xix-v1", 4_083_089, "Kraken german-xix (4.1M)", (10, -4, "start")),
    ("Qwen3.5-27B", 27_781_427_952, "Qwen3.5-27B", (-10, -8, "end")),
    ("LightOnOCR-3-1B", 1_005_647_872, "LightOnOCR-3-1B", (-10, 3, "end")),
    ("LightOnOCR-3-4B", 4_539_265_536, "LightOnOCR-3-4B", (-10, 4, "end")),
    ("olmOCR-2-7B-1025", 8_292_166_656, "olmOCR-2-7B", (10, 4, "start")),
    ("Qwen3.5-4B, script-hint", 4_659_865_088, "Qwen3.5-4B (hint)", (0, 0, "start")),
    ("Qwen3.5-4B", 4_659_865_088, "Qwen3.5-4B", (-10, 2, "end")),
    ("GLM-OCR", 1_325_258_240, "GLM-OCR", (-10, 4, "end")),
    ("Qwen3-VL-4B-Instruct, script-hint", 4_437_815_808, "Qwen3-VL-4B (hint)", (0, 0, "start")),
    ("Qwen3-VL-4B-Instruct", 4_437_815_808, "Qwen3-VL-4B", (10, 3, "start")),
    ("Kraken 7.0, rec_bohemica", 4_047_400, "Kraken rec_bohemica (4.0M)", (10, 4, "start")),
    ("dots.ocr", 3_039_179_264, "dots.ocr", (-10, 4, "end")),
    ("DeepSeek-OCR-2", 3_389_119_360, "DeepSeek-OCR-2", (10, 4, "start")),
    ("DeepSeek-OCR", 3_336_106_240, "DeepSeek-OCR", (10, 4, "start")),
    ("Calamari 2.3.1", 7_740_955, "Calamari 2.3.1 (7.7M)", (10, 4, "start")),
    ("Transkribus German Genius", None, "German Genius", (10, -5, "start")),
    ("Transkribus Text Titan II", None, "Text Titan II", (10, -5, "start")),
    ("Tesseract 5.5.2", None, "Tesseract deu_latf", (10, 4, "start")),
    ("Claude Fable 5.1", None, "Claude Fable 5.1 ‡", (10, 2, "start")),
    ("GPT-6-Astra", None, "GPT-6-Astra ‡", (10, 13, "start")),
    ("Kurrent Transcriber 1B", 1_005_647_872, "Kurrent Transcriber 1B †", (0, 0, "start")),
]


def match_meta(engine: str) -> tuple[int | None, str, tuple[int, int, str] | None]:
    for prefix, params, short, offset in PARAMS_BY_PREFIX:
        if engine.startswith(prefix):
            return params, short, offset
    raise KeyError(f"Unmapped engine in leaderboard.json: {engine}")


def render_svg_png(svg_path: Path, png_path: Path, svg_text: str) -> None:
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg_text, encoding="utf-8")
    subprocess.run(["resvg", "--zoom", "2", str(svg_path), str(png_path)], check=True)


def _sx_log(params: float, x0: float, x1: float) -> float:
    lmin, lmax = math.log10(2.5e6), math.log10(5.5e10)
    return x0 + (math.log10(params) - lmin) / (lmax - lmin) * (x1 - x0)


def _sy_lin(val: float, vmin: float, vmax: float, y0: float, y1: float) -> float:
    return y1 - (val - vmin) / (vmax - vmin) * (y1 - y0)


def write_and_plot_size_cer(rows_all: list[dict]) -> None:
    # Ranked open models with exact verified parameter counts
    csv_path = OUT_DIR / "pareto_size_cer.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["short_name", "engine", "access", "ranked", "params", "cer_norm_median", "entity_recall_median", "pareto_ranked_open"])

        open_pts = []
        for r in rows_all:
            params, short, off = match_meta(r["engine"])
            is_ranked_open = r["_ranked"] and params is not None
            if is_ranked_open:
                open_pts.append((params, r["overall"]["cer_norm_median"], short, off, r))
        # Compute Pareto frontier among ranked open models (min params, min cer_norm)
        sorted_open = sorted(open_pts, key=lambda t: (t[0], t[1]))
        frontier = []
        best_cer = float("inf")
        for item in sorted_open:
            if item[1] < best_cer - 1e-12:
                frontier.append(item)
                best_cer = item[1]
        frontier_names = {item[2] for item in frontier}

        for r in rows_all:
            params, short, _ = match_meta(r["engine"])
            w.writerow([
                short,
                r["engine"],
                r.get("access", ""),
                str(r["_ranked"]).lower(),
                params if params is not None else "",
                f"{r['overall']['cer_norm_median']:.4f}",
                f"{r['overall']['entity_recall_median']:.4f}",
                str(short in frontier_names).lower(),
            ])

    w, h = 920, 500
    x0, x1, y0, y1 = 84.0, 886.0, 88.0, 412.0
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Normalized CER versus parameter count for ranked open models">',
        f'<rect width="{w}" height="{h}" rx="8" fill="{BG}" stroke="{GRID}"/>',
        f'<g font-family="{FONT}">',
        f'<text x="28" y="34" font-size="18" font-weight="700" fill="{INK}">Kurrent Pages v1.0: ranked open-model accuracy vs. size</text>',
        f'<text x="28" y="54" font-size="12" fill="{MUTED}">Median normalized CER on 53 sealed pages (lower-left is better). Ranked frontier connects LightOnOCR-HGH (w/ image step) and Kraken.</text>',
        f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{PANEL_BG}" stroke="{FRAME}"/>',
    ]

    for cer in (0.0, 0.2, 0.4, 0.6, 0.8, 0.9):
        yy = _sy_lin(cer, 0.0, 0.95, y0, y1)
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x1}" y2="{yy:.1f}" stroke="{GRID}"/>')
        parts.append(f'<text x="{x0 - 10}" y="{yy + 4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{cer:.2f}</text>')

    for val, lbl in [(4e6, "4M"), (1e7, "10M"), (1e8, "100M"), (1e9, "1B"), (3e9, "3B"), (1e10, "10B"), (3e10, "30B")]:
        xx = _sx_log(val, x0, x1)
        parts.append(f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y1}" stroke="{GRID}" stroke-dasharray="2,3"/>')
        parts.append(f'<text x="{xx:.1f}" y="{y1 + 20}" font-size="11" fill="{MUTED}" text-anchor="middle">{lbl}</text>')

    parts.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{y1 + 42}" font-size="12" fill="{MUTED}" text-anchor="middle">Model parameters (log scale)</text>')
    parts.append(f'<text x="24" y="{(y0 + y1) / 2:.1f}" font-size="12" fill="{MUTED}" transform="rotate(-90 24 {(y0 + y1) / 2:.1f})" text-anchor="middle">Median normalized CER (lower is better)</text>')

    f_pts = " ".join(f"{_sx_log(p, x0, x1):.1f},{_sy_lin(c, 0.0, 0.95, y0, y1):.1f}" for p, c, *_ in frontier)
    parts.append(f'<polyline fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-dasharray="5,4" points="{f_pts}"/>')

    # Ranked open points
    for params, cer, short, off, _r in open_pts:
        cx = _sx_log(params, x0, x1)
        cy = _sy_lin(cer, 0.0, 0.95, y0, y1)
        on_f = short in frontier_names
        if on_f:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{ACCENT}" stroke="{BG}" stroke-width="1.8"/>')
            fill_col, weight = ACCENT, "700"
        else:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.8" fill="{BG}" stroke="{BLUE}" stroke-width="1.8"/>')
            fill_col, weight = INK, "400"
        if short in {"Qwen3-VL-4B (hint)", "Qwen3.5-4B (hint)"}:
            continue
        dx, dy, anchor = off
        parts.append(
            f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" font-size="10.5" font-weight="{weight}" fill="{fill_col}" text-anchor="{anchor}">{escape(short)}</text>'
        )

    # Legend + explicit D-2026-11-25-01 disclosure footnote
    parts.append(f'<circle cx="36" cy="472" r="5" fill="{ACCENT}"/>')
    parts.append(f'<text x="48" y="476" font-size="11" fill="{INK}">Ranked Pareto frontier (open models)</text>')
    parts.append(f'<circle cx="282" cy="472" r="4.5" fill="{BG}" stroke="{BLUE}" stroke-width="1.8"/>')
    parts.append(f'<text x="294" y="476" font-size="11" fill="{MUTED}">Other ranked open model</text>')
    parts.append(
        f'<text x="28" y="493" font-size="10.5" fill="{MUTED}">Prompt-hint labels omitted for clarity; CSV also lists Tesseract 5.5.2 (12.9 MB), commercial, frontier (‡), and unranked maintainer († 0.071).</text>'
    )
    parts.append("</g></svg>")
    render_svg_png(OUT_DIR / "pareto_size_cer.svg", OUT_DIR / "pareto_size_cer.png", "\n".join(parts))


def write_and_plot_recall_cer(rows_all: list[dict]) -> None:
    csv_path = OUT_DIR / "pareto_recall_cer.csv"
    ranked_rows = [r for r in rows_all if r["_ranked"]]
    # Ranked Pareto frontier: min cer_norm, max entity_recall
    sorted_r = sorted(ranked_rows, key=lambda r: (r["overall"]["cer_norm_median"], -r["overall"]["entity_recall_median"]))
    frontier = []
    best_recall = -1.0
    for r in sorted_r:
        ent = r["overall"]["entity_recall_median"]
        if ent > best_recall + 1e-12:
            frontier.append(r)
            best_recall = ent
    frontier_engines = {r["engine"] for r in frontier}

    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["short_name", "engine", "access", "ranked", "cer_norm_median", "entity_recall_median", "pareto_ranked_frontier"])
        for r in rows_all:
            _, short, _ = match_meta(r["engine"])
            w.writerow([
                short,
                r["engine"],
                r.get("access", ""),
                str(r["_ranked"]).lower(),
                f"{r['overall']['cer_norm_median']:.4f}",
                f"{r['overall']['entity_recall_median']:.4f}",
                str(r["engine"] in frontier_engines).lower(),
            ])

    # Manual label overrides only for dense clusters on recall-vs-cer
    recall_offsets: dict[str, tuple[int, int, str]] = {
        "LightOnOCR-HGH (img step)": (-10, 18, "start"),
        "LightOnOCR-HGH (uncropped)": (-4, 34, "start"),
        "German Genius": (0, -10, "middle"),
        "Text Titan II": (12, 8, "start"),
        "CHURRO 3B": (-10, 4, "end"),
        "Gemma 4 31B": (-10, -4, "end"),
        "Kraken german-xix (4.1M)": (-10, 4, "end"),
        "Qwen3.5-27B": (10, -4, "start"),
        "LightOnOCR-3-1B": (-10, 12, "end"),
        "LightOnOCR-3-4B": (-10, 4, "end"),
        "olmOCR-2-7B": (10, 4, "start"),
        "Qwen3.5-4B": (-10, 12, "end"),
        "Qwen3.5-4B (hint)": (10, 4, "start"),
        "GLM-OCR": (-10, 4, "end"),
        "Qwen3-VL-4B (hint)": (10, 4, "start"),
        "Qwen3-VL-4B": (10, -6, "start"),
        "dots.ocr": (10, 4, "start"),
        "Kraken rec_bohemica (4.0M)": (-8, -12, "end"),
        "DeepSeek-OCR-2": (0, 20, "end"),
        "Tesseract deu_latf": (-2, -12, "middle"),
        "DeepSeek-OCR": (0, 28, "end"),
        "Calamari 2.3.1 (7.7M)": (-4, -30, "end"),
        "Claude Fable 5.1 ‡": (12, -4, "start"),
        "GPT-6-Astra ‡": (12, 2, "start"),
    }

    w, h = 920, 500
    x0, x1, y0, y1 = 84.0, 886.0, 88.0, 412.0
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Entity recall versus normalized CER across access tiers">',
        f'<rect width="{w}" height="{h}" rx="8" fill="{BG}" stroke="{GRID}"/>',
        f'<g font-family="{FONT}">',
        f'<text x="28" y="34" font-size="18" font-weight="700" fill="{INK}">Kurrent Pages v1.0: entity recall vs. character error rate</text>',
        f'<text x="28" y="54" font-size="12" fill="{MUTED}">Median named-entity recall vs. median cer_norm across all 22 ranked engines (top-left is better). Unranked frontier snapshots (‡) shown separately.</text>',
        f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{PANEL_BG}" stroke="{FRAME}"/>',
    ]

    for ent in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        yy = _sy_lin(ent, -0.09, 1.02, y0, y1)
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x1}" y2="{yy:.1f}" stroke="{GRID}"/>')
        parts.append(f'<text x="{x0 - 10}" y="{yy + 4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{ent:.1f}</text>')
    for cer in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        xx = x0 + cer / 1.02 * (x1 - x0)
        parts.append(f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y1}" stroke="{GRID}" stroke-dasharray="2,3"/>')
        parts.append(f'<text x="{xx:.1f}" y="{y1 + 20}" font-size="11" fill="{MUTED}" text-anchor="middle">{cer:.1f}</text>')

    parts.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{y1 + 42}" font-size="12" fill="{MUTED}" text-anchor="middle">Median normalized CER (lower is better)</text>')
    parts.append(f'<text x="24" y="{(y0 + y1) / 2:.1f}" font-size="12" fill="{MUTED}" transform="rotate(-90 24 {(y0 + y1) / 2:.1f})" text-anchor="middle">Median entity recall (higher is better)</text>')

    f_pts = " ".join(
        f"{x0 + r['overall']['cer_norm_median'] / 1.02 * (x1 - x0):.1f},{_sy_lin(r['overall']['entity_recall_median'], -0.09, 1.02, y0, y1):.1f}"
        for r in frontier
    )
    parts.append(f'<polyline fill="none" stroke="{ACCENT}" stroke-width="2.2" stroke-dasharray="5,4" points="{f_pts}"/>')

    for r in rows_all:
        _, short, _ = match_meta(r["engine"])
        if r["_kind"] == "self_reported":
            continue
        cer = r["overall"]["cer_norm_median"]
        ent = r["overall"]["entity_recall_median"]
        cx = x0 + cer / 1.02 * (x1 - x0)
        cy = _sy_lin(ent, -0.09, 1.02, y0, y1)
        dx, dy, anchor = recall_offsets[short]
        if r["_kind"] == "frontier":
            parts.append(f'<polygon points="{cx:.1f},{cy - 6:.1f} {cx + 6:.1f},{cy:.1f} {cx:.1f},{cy + 6:.1f} {cx - 6:.1f},{cy:.1f}" fill="{AMBER_WASH}" stroke="{AMBER}" stroke-width="1.8"/>')
            text_col, weight = AMBER, "600"
        elif r.get("access") == "commercial service":
            parts.append(f'<rect x="{cx - 5:.1f}" y="{cy - 5:.1f}" width="10" height="10" rx="1.5" fill="{ACCENT if r["engine"] in frontier_engines else GREY}" stroke="{BG}" stroke-width="1.5"/>')
            text_col, weight = (ACCENT if r["engine"] in frontier_engines else INK), ("700" if r["engine"] in frontier_engines else "500")
        elif r["engine"] in frontier_engines:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{ACCENT}" stroke="{BG}" stroke-width="1.8"/>')
            text_col, weight = ACCENT, "700"
        else:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{BG}" stroke="{BLUE}" stroke-width="1.6"/>')
            text_col, weight = MUTED, "400"

        # Hide minor crowded zero-recall labels except frontier & representative engines
        if ent == 0.0 and short not in {"Kraken rec_bohemica (4.0M)", "Tesseract deu_latf", "Calamari 2.3.1 (7.7M)", "DeepSeek-OCR-2"}:
            continue
        if short in {"Qwen3-VL-4B (hint)", "Qwen3.5-4B (hint)"}:
            continue
        parts.append(
            f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" font-size="10.5" font-weight="{weight}" fill="{text_col}" text-anchor="{anchor}">{escape(short)}</text>'
        )

    # Legend & disclosure
    parts.append(f'<circle cx="36" cy="472" r="5" fill="{ACCENT}"/>')
    parts.append(f'<text x="48" y="476" font-size="11" fill="{INK}">Ranked frontier: open weights (●) &amp; commercial (■)</text>')
    parts.append(f'<polygon points="365,466 371,472 365,478 359,472" fill="{AMBER_WASH}" stroke="{AMBER}" stroke-width="1.6"/>')
    parts.append(f'<text x="377" y="476" font-size="11" fill="{AMBER}">Unranked frontier snapshot (‡)</text>')
    parts.append(f'<circle cx="572" cy="472" r="4.5" fill="{BG}" stroke="{BLUE}" stroke-width="1.6"/>')
    parts.append(f'<text x="584" y="476" font-size="11" fill="{MUTED}">Other ranked open engine</text>')
    parts.append(
        f'<text x="28" y="493" font-size="10.5" fill="{MUTED}">Unranked self-reported maintainer row († 0.071 CER, 0.833 recall) and omitted crowded labels are included in pareto_recall_cer.csv.</text>'
    )
    parts.append("</g></svg>")
    render_svg_png(OUT_DIR / "pareto_recall_cer.svg", OUT_DIR / "pareto_recall_cer.png", "\n".join(parts))


def main() -> None:
    data = json.loads(LEADERBOARD_JSON.read_text(encoding="utf-8"))
    rows_all = []
    for r in data["rows"]:
        rows_all.append({**r, "_ranked": True, "_kind": "ranked"})
    for r in data.get("frontier_rows", []):
        rows_all.append({**r, "_ranked": False, "_kind": "frontier"})
    for r in data.get("self_reported_rows", []):
        rows_all.append({**r, "_ranked": False, "_kind": "self_reported"})

    write_and_plot_size_cer(rows_all)
    write_and_plot_recall_cer(rows_all)
    print("Rendered kurrent-pages Pareto CSV/SVG/PNG assets.")


if __name__ == "__main__":
    main()
