#!/usr/bin/env python3
"""Triage numeric tables for deterministic relationships and consistency anomalies.

This is a lead generator, not a fraud classifier.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats


def finite(a: np.ndarray) -> np.ndarray:
    return np.isfinite(a)


def robust_scale(a: np.ndarray) -> float:
    a = a[np.isfinite(a)]
    if len(a) == 0:
        return 1.0
    med = float(np.median(np.abs(a)))
    rng = float(np.ptp(a)) if len(a) > 1 else 0.0
    return max(med, rng, 1e-12)


def nrmse(y: np.ndarray, pred: np.ndarray) -> float:
    e = y - pred
    return float(np.sqrt(np.mean(e * e)) / robust_scale(y))


def constant_score(v: np.ndarray) -> float:
    v = v[np.isfinite(v)]
    if len(v) < 2:
        return math.inf
    return float(np.ptp(v) / robust_scale(v))


def digit_at(x: float, p: int) -> int:
    # Numerical digit at the p-th decimal place. Use only on values whose
    # reporting precision is known; binary floating representation can matter.
    q = abs(float(x)) * (10 ** p)
    return int(math.floor(q + 1e-9)) % 10


def analyze_frame(
    df: pd.DataFrame,
    min_points: int = 4,
    ratio_tol: float = 1e-6,
    affine_tol: float = 1e-6,
    const_tol: float = 1e-6,
    max_columns: int = 80,
    digit_max_precision: int = 6,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "shape": [int(df.shape[0]), int(df.shape[1])],
        "flags": [],
        "diagnostics": {},
    }

    num = df.select_dtypes(include=[np.number]).copy()
    keep = [c for c in num.columns if int(num[c].notna().sum()) >= min_points]
    num = num[keep]

    if num.shape[1] > max_columns:
        # Keep columns with the most observations and non-zero variance.
        scores = []
        for c in num.columns:
            s = num[c].dropna()
            scores.append((int(s.size), float(s.var()) if s.size > 1 else 0.0, c))
        scores.sort(reverse=True)
        keep = [c for _, _, c in scores[:max_columns]]
        num = num[keep]
        result["diagnostics"]["column_cap"] = {
            "max_columns": max_columns,
            "message": "Pairwise analysis was capped; highest-coverage numeric columns were retained.",
        }

    result["diagnostics"]["numeric_columns"] = [str(c) for c in num.columns]

    if num.empty:
        result["diagnostics"]["note"] = "No numeric columns with enough observations."
        return result

    # Exact duplicate rows/columns on the numeric subset.
    dup_rows = num[num.duplicated(keep=False)].index.tolist()
    if dup_rows:
        result["flags"].append({
            "type": "duplicate_rows",
            "severity": "lead",
            "rows": [str(x) for x in dup_rows[:100]],
            "count": len(dup_rows),
        })

    col_dups = []
    cols = list(num.columns)
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            a, b = cols[i], cols[j]
            mask = num[a].notna() & num[b].notna()
            if int(mask.sum()) >= min_points and np.array_equal(
                num.loc[mask, a].to_numpy(), num.loc[mask, b].to_numpy()
            ):
                col_dups.append([str(a), str(b), int(mask.sum())])
    if col_dups:
        result["flags"].append({"type": "duplicate_columns", "severity": "strong_lead", "pairs": col_dups})

    pair_flags = []
    corr_flags = []
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            ca, cb = cols[i], cols[j]
            pair = num[[ca, cb]].dropna()
            if len(pair) < min_points:
                continue
            x = pair[ca].to_numpy(dtype=float)
            y = pair[cb].to_numpy(dtype=float)
            mask = finite(x) & finite(y)
            x, y = x[mask], y[mask]
            n = len(x)
            if n < min_points:
                continue

            # Pearson correlation as a low-priority lead.
            if np.std(x) > 0 and np.std(y) > 0:
                r = float(np.corrcoef(x, y)[0, 1])
                if abs(r) >= 0.9999:
                    corr_flags.append({"a": str(ca), "b": str(cb), "n": n, "pearson_r": r})

            # Fixed ratio y = kx.
            nz = np.abs(x) > 1e-15
            if int(nz.sum()) >= min_points:
                ratios = y[nz] / x[nz]
                k = float(np.median(ratios))
                err = nrmse(y[nz], k * x[nz])
                spread = float(np.ptp(ratios) / max(abs(k), 1e-12))
                if err <= ratio_tol and spread <= ratio_tol * 10:
                    pair_flags.append({
                        "type": "fixed_ratio",
                        "a": str(ca), "b": str(cb), "n": int(nz.sum()),
                        "relation": f"{cb} ~= {k:.12g} * {ca}",
                        "k": k, "nrmse": err, "relative_ratio_range": spread,
                    })

            # Affine relation y = ax + b.
            if np.std(x) > 0:
                A = np.vstack([x, np.ones_like(x)]).T
                coef, *_ = np.linalg.lstsq(A, y, rcond=None)
                a, b = float(coef[0]), float(coef[1])
                pred = a * x + b
                ss_res = float(np.sum((y - pred) ** 2))
                ss_tot = float(np.sum((y - np.mean(y)) ** 2))
                r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
                err = nrmse(y, pred)
                if r2 >= 0.999999 and err <= affine_tol:
                    pair_flags.append({
                        "type": "affine_relation",
                        "a": str(ca), "b": str(cb), "n": n,
                        "relation": f"{cb} ~= {a:.12g} * {ca} + {b:.12g}",
                        "slope": a, "intercept": b, "r2": r2, "nrmse": err,
                    })

            # Constant sum/difference/product.
            for typ, vec in (
                ("constant_sum", x + y),
                ("constant_difference", y - x),
                ("constant_product", x * y),
            ):
                score = constant_score(vec)
                if score <= const_tol:
                    pair_flags.append({
                        "type": typ,
                        "a": str(ca), "b": str(cb), "n": n,
                        "constant": float(np.median(vec)), "normalized_range": score,
                    })

    if pair_flags:
        result["flags"].append({"type": "deterministic_pair_relations", "severity": "strong_lead", "relations": pair_flags})
    if corr_flags:
        result["diagnostics"]["extreme_correlations"] = corr_flags

    # Row sums across all numeric columns can reveal normalized/complementary designs.
    if num.shape[1] >= 3:
        complete = num.dropna()
        if len(complete) >= min_points:
            rs = complete.sum(axis=1).to_numpy(dtype=float)
            score = constant_score(rs)
            if score <= const_tol:
                result["flags"].append({
                    "type": "constant_row_sum",
                    "severity": "lead",
                    "columns": [str(c) for c in num.columns],
                    "n": len(rs),
                    "constant": float(np.median(rs)),
                    "normalized_range": score,
                })

    # Frequent exact values.
    frequent = []
    for c in num.columns:
        s = num[c].dropna()
        vc = s.value_counts()
        if len(s) >= 10 and len(vc):
            v, count = vc.index[0], int(vc.iloc[0])
            if count >= max(4, int(math.ceil(0.2 * len(s)))):
                frequent.append({"column": str(c), "value": float(v), "count": count, "n": int(len(s))})
    if frequent:
        result["flags"].append({"type": "frequent_exact_values", "severity": "lead", "items": frequent})

    # Effective rank / singular values after median imputation and standardization.
    mat = num.copy()
    for c in mat.columns:
        med = mat[c].median()
        mat[c] = mat[c].fillna(med)
    X = mat.to_numpy(dtype=float)
    if X.shape[0] >= 3 and X.shape[1] >= 2:
        X = X - np.mean(X, axis=0, keepdims=True)
        sd = np.std(X, axis=0, ddof=0)
        sd[sd == 0] = 1.0
        Z = X / sd
        svals = np.linalg.svd(Z, full_matrices=False, compute_uv=False)
        tol = max(Z.shape) * np.finfo(float).eps * (svals[0] if len(svals) else 1.0)
        rank = int(np.sum(svals > tol))
        max_rank = int(min(Z.shape))
        result["diagnostics"]["svd"] = {
            "rank": rank,
            "max_possible_rank": max_rank,
            "singular_values": [float(v) for v in svals[:20]],
        }
        if max_rank >= 3 and rank <= max(1, max_rank // 3):
            result["flags"].append({
                "type": "low_effective_rank",
                "severity": "lead",
                "rank": rank,
                "max_possible_rank": max_rank,
                "note": "Low rank may be legitimate after normalization or derived-variable construction.",
            })

    # Decimal-digit distribution. Useful only when reporting precision is meaningful.
    vals = num.to_numpy(dtype=float).ravel()
    vals = vals[np.isfinite(vals)]
    digit_diag = []
    if len(vals) >= 50:
        for p in range(1, digit_max_precision + 1):
            digs = np.array([digit_at(v, p) for v in vals], dtype=int)
            counts = np.bincount(digs, minlength=10)
            chi2, pval = stats.chisquare(counts)
            probs = counts / counts.sum()
            entropy = float(-np.sum([q * math.log2(q) for q in probs if q > 0]))
            heap05 = float((counts[0] + counts[5]) / counts.sum())
            digit_diag.append({
                "decimal_place": p,
                "counts": counts.tolist(),
                "chi_square_uniform_p": float(pval),
                "entropy_bits": entropy,
                "fraction_0_or_5": heap05,
            })
    if digit_diag:
        result["diagnostics"]["decimal_digits"] = digit_diag

    result["diagnostics"]["warning"] = (
        "Flags identify mathematical structure, not intent. Confirm whether variables are raw, normalized, derived, paired, or shared-control data before interpretation."
    )
    return result


def load_sheets(path: Path, sheet: str | None) -> dict[str, pd.DataFrame]:
    ext = path.suffix.lower()
    if ext in {".xlsx", ".xlsm", ".xls"}:
        if sheet is not None:
            return {sheet: pd.read_excel(path, sheet_name=sheet)}
        all_sheets = pd.read_excel(path, sheet_name=None)
        return {str(k): v for k, v in all_sheets.items()}
    if ext == ".csv":
        return {"csv": pd.read_csv(path)}
    if ext in {".tsv", ".txt"}:
        return {"tsv": pd.read_csv(path, sep="\t")}
    raise ValueError(f"Unsupported file type: {ext}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("data", type=Path)
    ap.add_argument("--sheet", help="Excel sheet name. Omit to scan all sheets.")
    ap.add_argument("--out", type=Path, help="Write JSON report here.")
    ap.add_argument("--min-points", type=int, default=4)
    ap.add_argument("--ratio-tol", type=float, default=1e-6)
    ap.add_argument("--affine-tol", type=float, default=1e-6)
    ap.add_argument("--const-tol", type=float, default=1e-6)
    ap.add_argument("--max-columns", type=int, default=80)
    args = ap.parse_args()

    sheets = load_sheets(args.data, args.sheet)
    report = {
        "file": str(args.data),
        "sheets": {},
        "disclaimer": "Automated anomaly screening only; findings require domain/provenance review.",
    }
    for name, df in sheets.items():
        try:
            report["sheets"][name] = analyze_frame(
                df,
                min_points=args.min_points,
                ratio_tol=args.ratio_tol,
                affine_tol=args.affine_tol,
                const_tol=args.const_tol,
                max_columns=args.max_columns,
            )
        except Exception as exc:
            report["sheets"][name] = {"error": f"{type(exc).__name__}: {exc}"}

    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(text, encoding="utf-8")

    print(f"Scanned: {args.data}")
    for name, r in report["sheets"].items():
        if "error" in r:
            print(f"- {name}: ERROR {r['error']}")
            continue
        print(f"- {name}: shape={r['shape']}, flags={len(r['flags'])}")
        for flag in r["flags"][:8]:
            print(f"    * {flag['type']} ({flag.get('severity','')})")
    if args.out:
        print(f"JSON report: {args.out}")


if __name__ == "__main__":
    main()
