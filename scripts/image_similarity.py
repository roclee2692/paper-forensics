#!/usr/bin/env python3
"""Triage a directory of scientific image panels for transformed duplicate/reuse candidates.

The script compares whole images/panels. It is not a substitute for expert image
forensics and is not designed to prove AI generation or misconduct.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Iterable

import cv2
import numpy as np

EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}


def load_gray(path: Path) -> np.ndarray | None:
    arr = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if arr is None or arr.size == 0:
        return None
    return arr


def transforms(img: np.ndarray) -> Iterable[tuple[str, np.ndarray]]:
    yield "identity", img
    yield "hflip", cv2.flip(img, 1)
    yield "vflip", cv2.flip(img, 0)
    yield "rot90", cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    yield "rot180", cv2.rotate(img, cv2.ROTATE_180)
    yield "rot270", cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)


def dhash(img: np.ndarray, hash_size: int = 8) -> np.ndarray:
    small = cv2.resize(img, (hash_size + 1, hash_size), interpolation=cv2.INTER_AREA)
    return (small[:, 1:] > small[:, :-1]).astype(np.uint8).ravel()


def hamming(a: np.ndarray, b: np.ndarray) -> int:
    return int(np.count_nonzero(a != b))


def norm_corr(a: np.ndarray, b: np.ndarray, size: int = 128) -> float:
    aa = cv2.resize(a, (size, size), interpolation=cv2.INTER_AREA).astype(np.float64)
    bb = cv2.resize(b, (size, size), interpolation=cv2.INTER_AREA).astype(np.float64)
    aa -= aa.mean()
    bb -= bb.mean()
    den = np.linalg.norm(aa) * np.linalg.norm(bb)
    if den == 0:
        return 0.0
    return float(np.dot(aa.ravel(), bb.ravel()) / den)


def orb_score(a: np.ndarray, b: np.ndarray) -> float:
    # Helps with crop/resize candidates when enough local features exist.
    orb = cv2.ORB_create(nfeatures=1200)
    k1, d1 = orb.detectAndCompute(a, None)
    k2, d2 = orb.detectAndCompute(b, None)
    if d1 is None or d2 is None or len(k1) < 8 or len(k2) < 8:
        return 0.0
    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = matcher.match(d1, d2)
    if not matches:
        return 0.0
    good = [m for m in matches if m.distance <= 45]
    return float(len(good) / max(1, min(len(k1), len(k2))))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", type=Path)
    ap.add_argument("--out", type=Path, default=Path("image_pairs.csv"))
    ap.add_argument("--max-files", type=int, default=300)
    ap.add_argument("--corr-threshold", type=float, default=0.985)
    ap.add_argument("--hash-threshold", type=int, default=5)
    ap.add_argument("--orb-threshold", type=float, default=0.20)
    ap.add_argument("--top", type=int, default=200)
    ap.add_argument("--no-orb", action="store_true")
    args = ap.parse_args()

    paths = sorted([p for p in args.directory.rglob("*") if p.suffix.lower() in EXTS])[: args.max_files]
    imgs = []
    for p in paths:
        im = load_gray(p)
        if im is not None:
            imgs.append((p, im))

    rows = []
    for i in range(len(imgs)):
        p1, a = imgs[i]
        h1 = dhash(a)
        for j in range(i + 1, len(imgs)):
            p2, b = imgs[j]
            best_corr = -1.0
            best_hash = 10**9
            best_t = "identity"
            best_b = b
            for tname, tb in transforms(b):
                c = abs(norm_corr(a, tb))
                hd = hamming(h1, dhash(tb))
                if c > best_corr or (abs(c - best_corr) < 1e-12 and hd < best_hash):
                    best_corr, best_hash, best_t, best_b = c, hd, tname, tb
            orb = 0.0 if args.no_orb else orb_score(a, best_b)
            flag = best_corr >= args.corr_threshold or best_hash <= args.hash_threshold or orb >= args.orb_threshold
            if flag:
                rows.append({
                    "file_a": str(p1),
                    "file_b": str(p2),
                    "best_transform_b": best_t,
                    "abs_correlation": best_corr,
                    "dhash_distance": best_hash,
                    "orb_score": orb,
                    "flag": True,
                })

    rows.sort(key=lambda r: (-r["abs_correlation"], r["dhash_distance"], -r["orb_score"]))
    rows = rows[: args.top]
    with args.out.open("w", newline="", encoding="utf-8") as f:
        fields = ["file_a", "file_b", "best_transform_b", "abs_correlation", "dhash_distance", "orb_score", "flag"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    print(f"Images scanned: {len(imgs)}")
    print(f"Candidate pairs written: {len(rows)}")
    print(f"CSV report: {args.out}")
    print("Reminder: a candidate pair is not proof of misconduct; verify context and source images.")


if __name__ == "__main__":
    main()
