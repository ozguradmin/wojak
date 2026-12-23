"""Hassas kelime sansürü.

Hesap, 'olay' dönemindeki başlık/ekran yazısı/sabit yorumlarda hassas kelimeleri
harf değiştirerek yazıyordu (c*n4yet, *ldürüldü, t3c4v*z, *leceğim...). Amaç
platformların otomatik kısıtlamasına (erişim düşürme, yaş sınırı) takılmamak.

İki seviye:
  - "ekran": video üstü yazılar için hafif (sadece en riskli kökler); TR'de render kendisi uygular
    (compose.ekran_yazisi; 1.11.2026 hesap sahibi: "boğazını k*sti", "*ldürdü" videoda da)
  - "metin": başlık/açıklama/sabit yorum için daha kapsamlı

Bu bir ÜSLUP aracıdır, hukuki koruma DEĞİLDİR: "k4til" yazmak hukuken "katil" demektir.
Güncel olaylarda kelime seçimi wojak.denetim.check() ile ayrıca denetlenir (docs/GUNDEM.md §7).
"""

from __future__ import annotations

import re

# (kök regex, değiştirme): kelime BAŞINDA eşleşir ((?<!\w)), ek korunur. Kelime başı şartı olmadan
# "Bakanlığı", "Gölü", "bölüm", "savuran" gibi sıradan kelimeler bozuluyordu. Değiştirme fonksiyon da olabilir
# (bağlama bakan kural).
W = r"(?<!\w)"
# "kes-" yalnız uzuv adından sonra hassas: "boğazını kesti" -> "boğazını k*sti"; "sözünü kesti", "elektriği kesti" aynen.
_UZUV = (r"(?:boğaz(?:ını|ı|larını)|baş(?:ını|ı|larını)|kafa(?:sını|sı|larını)|kol(?:unu|u|larını)"
         r"|bacağ(?:ını|ı)|bacaklarını|kulağ(?:ını|ı)|kulaklarını|burn(?:unu|u)|dil(?:ini|i)"
         r"|parmağ(?:ını|ı)|parmaklarını)")
_EKRAN = [
    (W + r"öld[üu]r", "*ldür"),
    (W + r"öl(?=[üemdsiıyl])(?!üdeniz|ümsüz)", "*l"),      # Ölüdeniz yer adı; ölümsüz, ölümsüzleştirmek
    (W + r"cinayet", "c!nayet"),
    (W + r"tecav[üu]z", "t3c4v*z"),
    (W + r"intihar", "1nt1h4r"),
    (W + r"ceset", "c3s3t"),
    (W + r"cesed", "c3s3d"),
    (W + r"kan(?!\w)", "k*n"),
    (W + r"kanl(?=[ıi])(?!ıca|ıdivane)", "k*nl"),          # Kanlıca, Kanlıdivane yer adları
    (W + r"taciz", "t4c*z"),
    (W + "(" + _UZUV + r"\s+)kes", lambda m: m.group(1) + "k*s"),
    (W + r"kesik(?=\s+(?:baş|kafa|bacak|kol|parmak|kulak))", "k*sik"),
    (W + r"boğd(?=u)", "b*ğd"),                             # boğdu, boğdurdu; "Boğdan" değil
    (W + r"boğazla(?=[dymn])", "b*ğazla"),                  # boğazladı; "Boğazlar" değil
]
_METIN = _EKRAN + [
    (W + r"katlet", "k4tlet"),
    # ı/i katlaması kapalı: "katıldı" / "KATILIM" katil değildir
    (W + r"(?-i:[kK][aA][tT][iİ][lL])", "k4til"),
    (W + r"b[ıi]çak", "b*çak"),
    (W + r"silah(?!dar|tar)", "s!lah"),                     # Silahdar unvanı bozulmaz
    (W + r"vur(?=ul|du|an)", "v*r"),
    (W + r"bo[ğg]arak", "b*ğarak"),
    (W + r"bo[ğg]ul", "b*ğul"),
    (W + r"uyu[şs]turucu", "uyu$turucu"),
    (W + r"istismar", "1st1smar"),
    (W + r"pedofil", "p3d0f1l"),
    (W + r"terör", "t3rör"),
    (W + r"bomba", "b0mba"),
]

# İngilizce kanal (kanal: en). Aynı ilke: kelime başında eşleşir, ek korunur; "skill", "deadline", "diet",
# "gunther", "bloodhound" gibi sıradan kelimeler bozulmasın diye kelime sonu ayrıca sınırlanır.
_EN_EKRAN = [
    (W + r"kill(?=ed\b|er\b|ers\b|ing\b|s\b|\b)", "k*ll"),
    (W + r"murder", "m*rder"),
    (W + r"suicide", "s*icide"),
    (W + r"rape(?=d\b|s\b|\b)", "r*pe"),
    (W + r"corpse", "c*rpse"),
    (W + r"dead(?!\w)", "d*ad"),
    (W + r"death(?=s?\b)", "d*ath"),
    (W + r"die(?=[ds]?\b)", "d*e"),
    (W + r"blood(?=y?\b)", "bl**d"),
]
_EN_METIN = _EN_EKRAN + [
    (W + r"gun(?=s?\b)", "g*n"),
    (W + r"knife", "kn*fe"),
    (W + r"stab(?=s?\b|bed\b|bing\b)", "st*b"),
    (W + r"strangl", "str*ngl"),
    (W + r"drug(?=s?\b)", "dr*g"),
    (W + r"abuse", "ab*se"),
    (W + r"pedophil", "p3d0phil"),
    (W + r"terror", "t3rror"),
    (W + r"bomb(?=s?\b|ed\b|ing\b)", "b0mb"),
]
_KURALLAR = {"tr": (_EKRAN, _METIN), "en": (_EN_EKRAN, _EN_METIN)}


def _apply(text: str, rules) -> str:
    for pat, rep in rules:
        def sub(m, rep=rep):
            if callable(rep):
                return rep(m)
            s = m.group(0)
            return rep[0].upper() + rep[1:] if s[:1].isupper() and rep[0].isalpha() else rep
        text = re.sub(pat, sub, text, flags=re.IGNORECASE)
    return text


def ekran(text: str, kanal: str = "tr") -> str:
    return _apply(text, _KURALLAR[kanal][0])


def metin(text: str, kanal: str = "tr") -> str:
    return _apply(text, _KURALLAR[kanal][1])
