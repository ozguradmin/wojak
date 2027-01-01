#!/usr/bin/env python3
"""Konu seçmeden önce tek ekranlık izlenme özeti (23.12.2026). Yalnız okur; ağ kullanmaz.

    python tools/izlenme_ozet.py /workspace/wojak-ozel            # tr
    python tools/izlenme_ozet.py /workspace/wojak-ozel --ilk 12

`istatistik.csv` (bot her sabah yeniler) her bölümü yaşıtlarıyla kıyaslar:
    kat = bölümün ilk 48 saatteki izlenmesi / aynı biçimdeki (2B ya da 3B) en yakın 14 komşu bölümün medyanı
Ham izlenmeye bakmak yanıltır: kanal dönem dönem daha az gösteriliyor; `kat` konunun kendi gücünü gösterir.
kat 3 ve üstü = tutan konu (kardeşini yap); 0,6 ve altı = tutmayan tür (seçme).

1.1.2027 (hesap sahibi): yeni 2B bölümler yalnız belgeli gerçek olay. Efsane ve rivayet bölümleri tutan/tutmayan listelerinde
görünmez, yalnız üstteki karşılaştırma satırında sayılır; yoksa "kardeşini yap" kuralı yine masala götürür.

24.12: iki ölçü daha.
    kaldı = akışta karşısına çıkıp kaydırmadan izleyenlerin tahmini yüzdesi (Studio'daki "kaldı"; ±3 puan). İlk repliği ve ilk
            kareyi ölçer: 65 ve üstü iyi, 55'in altı kötü. Veri yayından 2-3 gün sonra gelir.
    kaçış = son bölümlerde ilk replikte ve ondan sonraki en kötü sahnede saniyede giden izleyici (`tutma.csv` + bölümün
            süreleri). İlk replikte %7-8, sonrasında %3-4,5 olağandır; üstündeki replik uzun ya da boş demektir.
"""
from __future__ import annotations

import argparse
import csv
import statistics as st
import sys
from pathlib import Path

BOLUMLER = Path(__file__).resolve().parent.parent / "episodes"
# 1.1.2027'den önce yapılmış, özü efsane ya da belgesiz rivayet olan 2B bölümler. Yenisi yapılmadığı için liste büyümez.
EFSANE = frozenset("""
    kasikci-elmasi sultanahmet-alti-minare alanya-adam-atacagi cennet-cehennem-obrugu sarayburnu-cuvallar balikli-ayazma-1453
    kazdagi-sarikiz hosap-kalesi-usta manisa-aglayan-kaya mardin-kasimiye-kan-izi konya-mevlana-sanduka gevher-nesibe-sifahane
    harput-arap-baba kanlidivane-aslan-cukuru cemberlitas-palladion oludeniz-kaptan-efsanesi bergama-kizil-avlu
    bursa-karagoz-hacivat van-meher-kapi urfa-balikligol-baliklari marmaris-kizkumu silifke-kopru-kurban hacibektas-delikli-tas
    van-akdamar-feneri bergama-asklepion-kapi hezarfen-galata-ucusu yilanli-sutun-tilsimi yeralti-camii-karakoy
    sokullu-son-dua-1579 vezir-bostanci-kosusu klaros-kehanet-suyu yedikule-kanli-kuyu assos-et-yiyen-tas
    topkapi-cellat-cesmesi antakya-kharonion-veba
""".split())


def bolum_yaml(ad: str) -> dict:
    """Bölümün düzeni ve sahne süreleri; dosya yoksa boş."""
    yol = BOLUMLER / ad / "episode.yaml"
    if not yol.exists():
        return {}
    import yaml
    try:
        return yaml.safe_load(yol.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return {}


def egriler(depo: Path) -> dict[str, list[int]]:
    yol = (depo if depo.is_dir() else depo.parent) / "tutma.csv"
    if not yol.exists():
        return {}
    with open(yol, encoding="utf-8-sig", newline="") as f:
        return {r["bolum"]: [int(x) for x in r["egri"].split()] for r in csv.DictReader(f)}


def kacis(egri: list[int], sahneler: list[dict]) -> list[tuple[float, dict]]:
    """Sahne başına saniyede kaybedilen izleyici yüzdesi. Eğri videonun süresine oranla ölçülüdür; YouTube süreyi yukarı
    yuvarladığı için (14,0 -> 15) son noktalar videonun bitiminden sonrasını gösterir, payda o yüzden yuvarlanmış süredir."""
    import math
    toplam = sum(float(s.get("duration", 0)) for s in sahneler)
    if not toplam or len(egri) < 20:
        return []
    olcek = math.floor(toplam + 1)
    al = lambda sn: egri[min(len(egri) - 1, max(0, round(sn / olcek * (len(egri) - 1))))]
    out, t = [], 0.0
    for s in sahneler:
        d = float(s.get("duration", 0))
        a, b = al(t), al(t + d)
        out.append((100 * (a - b) / a / d if a and d else 0.0, s))
        t += d
    return out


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
                    "_genc": genc, "_3b": r["bolum"].startswith("3d-"), "_sn": sayi(r.get("ort_izleme_sn", "")),
                    "_kaldi": sayi(r.get("kaldi_tahmini", "") or ""), "_apv": sayi(r.get("ort_izleme_yuzde", ""))})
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
        kal = f"kaldı %{r['_kaldi']:.0f}" if r["_kaldi"] else "kaldı  - "
        return (f"  {r['_kat']:5.1f}x  48s {bin_(r['_v'], 7)}{'+' if r['_genc'] else ' '} toplam {bin_(r['_top'], 8)}  {kal}  "
                f"{'3B' if r['_3b'] else '2B'}  {r['yayin'][:10]}  {r['bolum']}: {r['baslik'][:64]}")

    for ad, tur in (("2B", False), ("3B", True)):
        g = [r["_v"] for r in rows if r["_3b"] is tur and r["_v"] and not r["_genc"]]
        if g:
            son = g[-10:]
            print(f"{ad}: {len(g)} bölüm, 48 saat medyanı {bin_(st.median(g))}, son {len(son)} bölümün {bin_(st.median(son))}")
    # 24.12'den beri yeni düzen (layout: full) eski kare düzenle ayrı ayrı izlenir: biçim işe yaradı mı?
    iki = [r for r in rows if not r["_3b"]]
    for r in iki:
        r["_tam"] = bolum_yaml(r["bolum"]).get("layout") == "full"
    tam = [r for r in iki if r["_tam"]]

    def med(g, k):
        v = [r[k] for r in g if r[k]]
        return f"{st.median(v):.0f}" if v else "-"
    for ad, g in (("Belgeli olay", [r for r in iki if r["bolum"] not in EFSANE]),
                  ("Efsane ya da rivayet (artık yapılmıyor)", [r for r in iki if r["bolum"] in EFSANE]),
                  ("Yeni konu kuralından beri (2.1.2027), gündem hariç",
                   [r for r in iki if r["yayin"] >= "2027-01-02" and not r["bolum"].startswith("gundem-")])):
        v48 = [r["_v"] for r in g if r["_v"] and not r["_genc"]]
        if v48:
            print(f"  {ad}, {len(g)} bölüm: 48 saat medyanı {bin_(st.median(v48))}, kaldı %{med(g, '_kaldi')}")
    if tam:
        eski = [r for r in iki if not r["_tam"]][-30:]
        for ad, g in ((f"Tam ekran, {len(tam)} bölüm", tam), (f"Eski kare, son {len(eski)} bölüm", eski)):
            v48 = [r["_v"] for r in g if r["_v"] and not r["_genc"]]
            print(f"  {ad}: 48 saat medyanı {bin_(st.median(v48)) if v48 else '-'}, kaldı %{med(g, '_kaldi')}, izlenme yüzdesi %{med(g, '_apv')}")
        if len(tam) < 10:
            print("  (10 tam ekran bölümden önce karar verme: tek video konusuna göre 20 kat oynuyor)")
    sirali = sorted((r for r in olcum if r["bolum"] not in EFSANE), key=lambda r: -r["_kat"])
    print(f"\nTUTANLAR (belgeli olaylar, kat en yüksek {a.ilk}): ortak yanlarını bul, kardeşini yap (el kitabı §5)")
    print("\n".join(satir(r) for r in sirali[: a.ilk]))
    print(f"\nTUTMAYANLAR (belgeli olaylar, kat en düşük {a.ilk}): bu türden konu seçme")
    print("\n".join(satir(r) for r in sirali[-a.ilk:]))
    print("\nSON 7 BÖLÜM (alt tür tekrarına bak)")
    print("\n".join(satir(r) if r.get("_kat") else f"     -   {r['yayin'][:10]}  {r['bolum']}: {r['baslik'][:64]}" for r in rows[-7:]))
    eg = egriler(a.depo)
    kac = []
    for r in reversed(iki):
        if r["bolum"] in eg and len(kac) < 7:
            k = kacis(eg[r["bolum"]], bolum_yaml(r["bolum"]).get("scenes") or [])
            if k:
                kac.append((r, k[0][0], max(k[1:-1] or k, key=lambda x: x[0])))
    if kac:
        print("\nKAÇIŞ (son bölümler, saniyede giden izleyici): ilk replik | sonrasındaki en kötü sahne")
        for r, ilk, (oran, s) in kac:
            ne = s.get("text") or ("kanıt fotoğrafı" if s.get("type") == "evidence" else s.get("type"))
            print(f"  %{ilk:4.1f} | %{oran:4.1f}  {r['bolum']}: \"{' '.join(str(ne).split())}\"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
