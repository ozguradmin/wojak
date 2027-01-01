#!/usr/bin/env python3
"""Kör okuyucuya verilecek iletiyi hazırlar: el kitabı §5'teki istem + konular (puansız, karışık sırada).

    python tools/kor_okuma.py                        # §A0'ın tamamı
    python tools/kor_okuma.py --ilk 8                # listenin ilk 8 konusu
    python tools/kor_okuma.py --no 3 14 18           # yalnız bu numaralar
    python tools/kor_okuma.py --no --ek aday.txt     # yalnız kendi adayların; satır: Başlık | "replik" · "replik" | Hikâye
    ... --eslesme                                    # aynı seçeneklerle kod -> konu (okuyucuya VERME)

Her okumaya izlenmesi bilinen üç bölüm de karışır (`--eslesme`de "ölçek"). Sokullu öteki ikisinin ortalamasından en az 2 puan
düşük çıkmalı; çıkmadıysa okuma bozuktur, yeni bir okuyucuyla yinele (bir kez). Üçünün ortalaması 11'dir: okuyucu 12 verdiyse bütün
puanlarından 1 düş, 10 verdiyse 1 ekle (24.12'deki dört okumada böyle oturdu).
"""
from __future__ import annotations

import argparse
import random
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
OLCEK = [
    ("ölçek Ölüdeniz (6 kat)", "Ölüdeniz'de oğluna inanmayan kaptan",
     '"Baba, gemi parçalanacak!" · "Sus, yalan söylüyorsun" · "Yemin ederim, koy sakin" · [kart: Bir süre sonra] · '
     '"Su çarşaf gibi... Oğlumu neden attım?"',
     "Fırtınada oğlu koyu gösterir, baba yalan söylüyor sanıp onu denize atar; köşeyi dönünce su dalgasızdır."),
    ("ölçek Mardin (23 kat)", "Mardin'de medresenin duvarından çıkmayan lekeler",
     '"Amca, bu lekeler neden çıkmıyor?" · "Sakın silme oğlum" · "Neyin lekesi ki bu?" · "Burada bir sultan can verdi" · '
     '"Su döktükçe kızarıyor!"',
     "Anlatılana göre medresede öldürülen sultanın kanı duvara sıçramış; ıslanınca kızarırmış."),
    ("ölçek Sokullu (0,2 kat)", "Paşanın bir gece önce ettiği dua",
     '"Rabbim, beni şehit et" · "Estağfurullah paşam" · "Dilekçeleri yine ben alırım" · [kart: Bir gün sonra] · '
     '"O adamın elinde ne var?"',
     "Sadrazam şehit olmak için dua eder, ertesi gün dilekçe veren bir adam onu vurur."),
]


def istem() -> str:
    t = (KOK / "docs" / "KISA_REEL_EL_KITABI.md").read_text(encoding="utf-8")
    m = re.search(r"^> Read no files\..*?(?=\n\n)", t, re.S | re.M)
    if not m:
        sys.exit("HATA: el kitabı §5'te '> Read no files.' ile başlayan okuyucu istemi bulunamadı")
    return " ".join(s[1:].strip() for s in m[0].splitlines()).replace("Read no files. ", "", 1)


def konular() -> list[tuple[str, str, str, str]]:
    t = (KOK / "docs" / "KONU_HAVUZU.md").read_text(encoding="utf-8")
    cik = []
    for m in re.finditer(r"^### (\d+)\. (.+?) · kör puan[^\n]*\n(.*?)(?=\n### |\n## |\Z)", t[t.index("## A0. "):], re.S | re.M):
        alan = [re.search(rf"\*\*{k}:\*\* (.+)", m[3]) for k in ("Başlık", "Replikler", "Hikâye")]
        if not all(alan):   # liste her gün elle değişiyor; bir eksik satır bütün okumayı durdurmasın
            print(f"UYARI: konu {m[1]} atlandı ({m[2]}): Başlık, Replikler ya da Hikâye satırı yok", file=sys.stderr)
            continue
        cik.append((f"{m[1]}. {m[2]}", *(x[1].strip() for x in alan)))
    return cik


def main(argv: list[str] | None = None) -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--ilk", type=int)
    a.add_argument("--no", type=int, nargs="*")
    a.add_argument("--ek", type=Path)
    a.add_argument("--tohum", type=int, default=1, help="karıştırma tohumu; her okuyucuya başka sayı ver")
    a.add_argument("--eslesme", action="store_true")
    s = a.parse_args(argv)
    liste = konular()
    if s.no is not None:
        liste = [k for k in liste if int(k[0].split(".")[0]) in s.no]
    liste = liste[:s.ilk]
    if s.ek:
        for n, satir in enumerate((x for x in s.ek.read_text(encoding="utf-8").splitlines() if x.strip()), 1):
            p = [x.strip() for x in satir.split("|")]
            if len(p) != 3:
                sys.exit(f"HATA: {s.ek} satır {n}: 'Başlık | replikler | hikâye' biçiminde üç alan olmalı")
            liste.append((f"ek {n}", *p))
    liste += OLCEK
    random.Random(s.tohum).shuffle(liste)
    if s.eslesme:
        for n, k in enumerate(liste, 1):
            print(f"X{n:02} = {k[0]}")
        return
    print(istem(), "\n")
    for n, k in enumerate(liste, 1):
        print(f"X{n:02}. Başlık: {k[1]}. Replikler: {k[2]} Hikâye: {k[3]}")
    print(f"\nJudge as an ordinary Turkish viewer scrolling on a phone. Rate every draft on its own and use the whole scale: "
          f"do not give most drafts the same score. Reply with one table only, {len(liste)} rows: "
          "kod | ad | iz | masal | cekim | ilk | acik | sorun")


if __name__ == "__main__":
    main()
