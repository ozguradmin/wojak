#!/usr/bin/env python3
"""Konu seçmeden önce tek ekranlık izlenme özeti (23.12.2026). Yalnız okur; ağ kullanmaz.

    python tools/izlenme_ozet.py /workspace/wojak-ozel            # tr
    python tools/izlenme_ozet.py /workspace/wojak-ozel --ilk 12

`istatistik.csv` (bot her sabah yeniler) her bölümü yaşıtlarıyla kıyaslar:
    kat = bölümün ilk 48 saatteki izlenmesi / aynı biçimdeki (2B ya da 3B) en yakın 14 komşu bölümün medyanı
Ham izlenmeye bakmak yanıltır: kanal dönem dönem daha az gösteriliyor; `kat` konunun kendi gücünü gösterir.
kat 3 ve üstü = tutan konu (kardeşini yap); 0,6 ve altı = tutmayan tür (seçme).
"""
from __future__ import annotations

import argparse
import csv
import statistics as st
import sys
from pathlib import Path


def sayi(x: str) -> float | None:
    try:
        return float(str(x).replace(",", ".")) if str(x).strip() else None
    except ValueError:
        return None


def bin_(n: float, en: int = 0) -> str:
    """12345 -> '12.345' (yalnız sayıya uygulanır; başlıktaki virgüle dokunmaz)."""
    return f"{int(n):,}".replace(",", ".").rjust(en)


def oku(depo: Path) -> list[dict]:
    yol = depo / "istatistik.csv" if depo.is_dir() else depo
    with open(yol, encoding="utf-8-sig", newline="") as f:
        satirlar = list(csv.DictReader(f))
    out = []
    for r in satirlar:
        toplam, ilk48, yas = sayi(r.get("izlenme", "")), sayi(r.get("izlenme_48s", "")), sayi(r.get("yas_gun", ""))
        if toplam is None or yas is None:
            continue
        # 48 saatlik ölçü yoksa: 2 günden genç videoda bugünkü sayı alt sınırdır (işaretlenir), eskide ölçü yok
        genc = ilk48 is None and yas < 2.2
        out.append({**r, "_v": ilk48 if ilk48 is not None else (toplam if genc else None), "_top": toplam, "_yas": yas,
                    "_genc": genc, "_3b": r["bolum"].startswith("3d-"), "_sn": sayi(r.get("ort_izleme_sn", ""))})
    out.sort(key=lambda r: r["yayin"])
    return out


def kat_ekle(rows: list[dict], komsu: int = 14) -> None:
    for tur in (True, False):
        g = [r for r in rows if r["_3b"] is tur and r["_v"]]
        for i, r in enumerate(g):
            otekiler = sorted((x for j, x in enumerate(g) if j != i and not x["_genc"]), key=lambda x: abs(g.index(x) - i))[:komsu]
            r["_kat"] = r["_v"] / st.median(x["_v"] for x in otekiler) if len(otekiler) >= 5 else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("depo", type=Path, help="kanalın özel deposu ya da istatistik.csv")
    ap.add_argument("--ilk", type=int, default=10)
    a = ap.parse_args()
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            akis.reconfigure(encoding="utf-8")
    rows = oku(a.depo)
    kat_ekle(rows)
    olcum = [r for r in rows if r.get("_kat")]

    def satir(r: dict) -> str:
        sn = f"{r['_sn']:4.1f} sn" if r["_sn"] else "   -   "
        return (f"  {r['_kat']:5.1f}x  48s {bin_(r['_v'], 7)}{'+' if r['_genc'] else ' '} toplam {bin_(r['_top'], 8)}  {sn}  "
                f"{'3B' if r['_3b'] else '2B'}  {r['yayin'][:10]}  {r['bolum']}: {r['baslik'][:64]}")

    for ad, tur in (("2B", False), ("3B", True)):
        g = [r["_v"] for r in rows if r["_3b"] is tur and r["_v"] and not r["_genc"]]
        if g:
            son = g[-10:]
            print(f"{ad}: {len(g)} bölüm, 48 saat medyanı {bin_(st.median(g))}, son {len(son)} bölümün {bin_(st.median(son))}")
    sirali = sorted(olcum, key=lambda r: -r["_kat"])
    print(f"\nTUTANLAR (kat en yüksek {a.ilk}): ortak yanlarını bul, kardeşini yap (el kitabı §5)")
    print("\n".join(satir(r) for r in sirali[: a.ilk]))
    print(f"\nTUTMAYANLAR (kat en düşük {a.ilk}): bu türden konu seçme")
    print("\n".join(satir(r) for r in sirali[-a.ilk:]))
    print("\nSON 7 BÖLÜM (alt tür tekrarına bak)")
    print("\n".join(satir(r) if r.get("_kat") else f"     -   {r['yayin'][:10]}  {r['bolum']}: {r['baslik'][:64]}" for r in rows[-7:]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
