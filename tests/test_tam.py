"""Tam ekran düzeni (layout: full, 24.12.2026) ve kısa replik denetimi.

    python -m pytest tests/test_tam.py -q
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image, ImageDraw

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))

from wojak import config, denetim, episode, facing, pack, render, tam, text  # noqa: E402


def _bust(yol: Path, renk) -> Path:
    im = Image.new("RGBA", (500, 700), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((130, 10, 370, 380), fill=renk)            # baş
    d.rectangle((210, 340, 290, 470), fill=renk)         # boyun
    d.rounded_rectangle((20, 440, 480, 699), 60, fill=(90, 90, 160, 255))   # omuz ve gövde
    im.save(yol)
    return yol


@pytest.fixture
def klasor(tmp_path, monkeypatch):
    monkeypatch.setattr(facing, "REGISTRY", tmp_path / "yon.json")
    img = tmp_path / "b" / "img"
    img.mkdir(parents=True)
    y, x = np.mgrid[0:1200, 0:1600]
    arka = np.stack([x // 8 + 40, y // 8 + 60, (x + y) % 200 + 40], -1).astype("uint8")
    Image.fromarray(arka).save(img / "arka.jpg")
    Image.new("RGB", (1500, 1000), (200, 60, 60)).save(img / "yatay.jpg")
    Image.new("RGB", (1000, 1600), (60, 200, 60)).save(img / "dikey.jpg")
    for ad, renk in (("a", (255, 255, 255, 255)), ("b", (240, 240, 240, 255)), ("b2", (250, 230, 230, 255))):
        facing.register(_bust(img / f"{ad}.png", renk), "on")
    return tmp_path / "b"


def _bolum(klasor: Path, replikler=None, kanit=("yatay", "dikey", "yatay"), sureler=(1.5, 1.4, 1.3), ek=""):
    replikler = replikler or [("a", "left", 1.9, "Baba, kaya açıldı!"), ("b", "right", 1.9, "Çabuk çık, kapanacak!"),
                              ("a", "left", 1.9, "İçerisi altın dolu..."), ("b", "right", 1.9, "Bırak altını, çık!"),
                              ("b2", "right", 2.1, "Kızım? Ses ver kızım!")]
    s = [f'  - {{type: dialog, duration: {d}, bg: img/arka.jpg, chars: [{{img: img/{k}.png, side: {y}}}], text: "{t}"}}'
         for k, y, d, t in replikler]
    s += [f"  - {{type: evidence, duration: {d}, images: [img/{k}.jpg]}}" for k, d in zip(kanit, sureler)]
    (klasor / "episode.yaml").write_text(
        "id: deneme\ntitle: Deneme\nlayout: full\nmusic: kanal\nscenes:\n" + "\n".join(s) + f"\npinned_comment: deneme\n{ek}",
        encoding="utf-8")
    return episode.load(klasor)


def _kare(ep, i):
    return np.asarray(render.SceneRenderer(ep, ep.scenes[i], config.BOX, 30).frame(0).convert("RGB"), dtype=int)


def test_ekranin_tamami_dolu_ve_duragan(klasor):
    ep = _bolum(klasor)
    r = render.SceneRenderer(ep, ep.scenes[0], config.BOX, 30)
    ilk, son = r.frame(0), r.frame(40)
    assert ilk.size == (1080, 1920)
    assert np.array_equal(np.asarray(ilk), np.asarray(son)), "sahne içinde hareket olmamalı"
    a = np.asarray(ilk.convert("L"), dtype=int)
    assert a[:400].mean() > 25 and a[430:1490].mean() > 40, "üstte siyah bant kalmamalı"


def test_bas_hep_ayni_yerde_son_replik_yakindan(klasor):
    ep = _bolum(klasor)
    k = [tam.build_layers(ep, s).chars[0] for s in ep.scenes if s.type == "dialog"]
    assert {c.y for c in k} == {tam.BAS_TEPE}
    assert k[0].image.width == k[2].image.width == k[1].image.width
    assert k[-1].image.width == pytest.approx(k[1].image.width * tam.SON_YAKIN, rel=0.01)
    assert all(c.y + c.image.height >= tam.H for c in k), "gövde ekranın altına kadar inmeli"


def test_filigran_konusanin_karsi_tarafinda(klasor):
    ep = _bolum(klasor, ek="watermark: tarihselwojak\n")
    for s, beklenen in ((ep.scenes[0], "sag"), (ep.scenes[1], "sol"), (ep.scenes[5], "sag")):
        s.text = None                                   # katmanda yalnız karartma ve filigran kalsın
        a = np.asarray(tam._ust(ep, s, None).getchannel("A"))
        x = np.flatnonzero(a.any(0))
        assert (x.min() > 600 and x.max() <= 905) if beklenen == "sag" else (x.min() >= 50 and x.max() < 400), (beklenen, x.min(), x.max())


def test_kucuk_kanit_uyarilir(klasor):
    ep = _bolum(klasor)
    Image.new("RGB", (600, 400), (90, 90, 200)).save(klasor / "img" / "yatay.jpg")
    assert any("yatay.jpg" in u and "büyüyor" in u for u in denetim.tam_stil(ep))


def test_konusan_kendi_yanindan_gorur(klasor):
    ep = _bolum(klasor)
    assert tam.odak(ep.scenes[0])[0] < 0.5 < tam.odak(ep.scenes[1])[0]
    ep.scenes[0].focus = (0.8, 0.5)
    assert tam.odak(ep.scenes[0]) == (0.8, 0.5)


@pytest.mark.parametrize("yazi_tipi", ["kanal", "yedek"])   # lisanslı yazı tipi her ortamda yok; Poppins daha geniş
def test_yazi_en_cok_iki_satir_ve_kenara_tasmaz(monkeypatch, yazi_tipi):
    if yazi_tipi == "yedek":
        monkeypatch.setattr(config, "FONT_DIALOG", config.FONTS / "Poppins-Bold.ttf")
        monkeypatch.setattr(tam, "YAZI_BOY", 76)
    elif not config.HAS_AVENIR:
        pytest.skip("kanalın yazı tipi bu ortamda yok")
    olc = text._width

    def raqm_gibi(s, *a):   # Linux'ta raqm, içinde satır sonu olan metinde çöker; Windows'ta ölçer, hata görünmez
        assert "\n" not in s, repr(s)
        return olc(s, *a)
    monkeypatch.setattr(text, "_width", raqm_gibi)
    lines, punto = tam.satirlar("Çabuk çık, kapanacak!")
    assert len(lines) <= 2 and punto == tam.YAZI_BOY
    kirik = "Tavandan sarkanların hepsi gerçek\nsaçmış"   # 5 kelime; elle kırım sığmıyorsa araç kendisi böler
    lines, punto = tam.satirlar(kirik)
    assert len(lines) == 2 and punto >= tam.YAZI_EN_AZ
    # kurala uymayan uzun cümle: üç satıra düşebilir ama taşmaz, çökmez (check ayrıca kelime sayısını uyarır)
    for uzun in (kirik, "Yılanlar şahlarını hâlâ düğünde\nsanıyor demek ki"):
        b = tam.yazi(uzun).getchannel("A").getbbox()
        assert b[2] - b[0] <= 1000


def test_kanit_dikey_ekrani_doldurur_yatay_kirpilir(klasor):
    ep = _bolum(klasor)
    yatay, dikey = _kare(ep, 5), _kare(ep, 6)
    assert dikey[900, 20, 1] > 150 and dikey[900, 1060, 1] > 150
    assert tam.kanit_olcu(ep.scenes[6])[:2] == (1080, 1920)
    assert tam.kanit_olcu(ep.scenes[5])[:2] == (1080, 1080)
    assert yatay[850, 540, 0] > 150 and yatay[100, 540, 0] < 120, "üstte fotoğrafın karartılmış bulanık hâli"
    ep.scenes[5].kirp = False
    assert tam.kanit_olcu(ep.scenes[5])[:2] == (1080, 720)


def test_iyi_bolum_uyarisiz_kotu_bolum_uyarili(klasor):
    assert denetim.tam_stil(_bolum(klasor)) == []
    kotu = _bolum(klasor, replikler=[
        ("a", "left", 2.9, "Bu taşı denize atarsam idamdan gerçekten kurtulacak mıyım"),
        ("b", "right", 2.0, "Onu dün gece öldürdüler"), ("a", "left", 2.5, "Peki şimdi ne olacak bana burada yalnız"),
        ("a", "left", 2.6, "Bekle, taş neden denize ulaşmıyor yine")], kanit=("yatay",), sureler=(4.0,))
    u = "\n".join(denetim.tam_stil(kotu))
    for beklenen in ("kelime (en çok 6", "yıldızlı kelime", "ilk replik 2.9", "yüz aynı kalmış", "tek kanıt", "toplam 14.00"):
        assert beklenen in u, (beklenen, u)


def test_uzun_kanit_bolumu_uyarilir(klasor):
    assert any("kanıt bölümü 4.8" in x for x in denetim.tam_stil(_bolum(klasor, sureler=(1.6, 1.6, 1.6))))


def test_karanlik_ilk_kare_uyarilir(klasor):
    Image.new("RGB", (1600, 1200), (20, 20, 25)).save(klasor / "img" / "arka.jpg")
    assert any("karanlık" in x for x in denetim.tam_stil(_bolum(klasor)))


def test_gecersiz_duzen_reddedilir(klasor):
    _bolum(klasor)
    y = klasor / "episode.yaml"
    y.write_text(y.read_text(encoding="utf-8").replace("layout: full", "layout: tam"), encoding="utf-8")
    with pytest.raises(episode.EpisodeError):
        episode.load(klasor)


def test_yorumda_soru_basta():
    h = "İlk paragraf.\n\nİkinci paragraf.\n\nSen o çeşmeden su içer miydin?"
    assert pack._soru_basa(h).split("\n\n") == ["Sen o çeşmeden su içer miydin?", "İlk paragraf.", "İkinci paragraf."]
    h = "İlk.\n\nBugün gezilebilir. Sen girer miydin?"
    assert pack._soru_basa(h).split("\n\n") == ["Sen girer miydin?", "İlk.", "Bugün gezilebilir."]
    assert pack._soru_basa("İlk.\n\nSon cümle.") == "İlk.\n\nSon cümle."


def test_kacis_en_kotu_sahneyi_bulur():
    sys.path.insert(0, str(KOK / "tools"))
    import izlenme_ozet as o
    egri = [200] * 25 + [round(200 - 4 * i) for i in range(25)] + [100] * 50
    sahneler = [{"duration": 3.5, "text": "a"}, {"duration": 3.5, "text": "b"}, {"duration": 6.9, "type": "evidence"}]
    k = o.kacis(egri, sahneler)
    assert max(k, key=lambda x: x[0])[1]["text"] == "b" and abs(k[0][0]) < 1
    assert o.kacis([1, 2], sahneler) == []
