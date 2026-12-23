"""Komut satırı.

    python -m wojak render episodes/<bolum>            # video + kapak + paylaşım paketi
    python -m wojak render episodes/<bolum> --preview  # hızlı yarım çözünürlük
    python -m wojak render episodes/<bolum> --square   # 1080x1080 sürüm
    python -m wojak render episodes/<bolum> --dolgu    # siyah bantlar bulanık arka planla dolu (A/B testi)
    python -m wojak frames episodes/<bolum>            # her sahneden bir kare (kontrol için)
    python -m wojak check episodes/<bolum>             # YAML doğrulama + süre özeti
    python -m wojak new <bolum-id>                     # şablondan yeni bölüm klasörü
    python -m wojak paket episodes/<bolum>             # sadece paylaşım metinlerini yeniden yaz
    python -m wojak teslim episodes/<bolum>            # video + kapak + metinler -> teslim/<bolum>/ (onaya)

    python -m wojak uzun <komut> uzun/<id>             # UZUN FORMAT (YouTube 16:9): kontrol | seslendir |
                                                       #   onizle | render | kare | kucukresim | paket | teslim
                                                       #   ayrıntı: python -m wojak uzun --help, docs/UZUN_MOTOR.md
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from pathlib import Path

from PIL import Image

from . import config, denetim, episode, pack, render


def _summary(ep: episode.Episode) -> None:
    print(f"{ep.id}: {ep.duration:.1f} sn, {len(ep.scenes)} sahne")
    if ep.music:
        try:
            yer = ep.music.file.resolve().relative_to(config.MUSIC.resolve())
        except ValueError:
            yer = ep.music.file
        print(f"  müzik: {yer}" + (f"  (music: {ep.music.ad})" if ep.music.ad else ""))
    t = 0.0
    for i, s in enumerate(ep.scenes, 1):
        txt = (s.text or s.banner or ", ".join(p.name for p in s.images) or "").replace("\n", " ")
        print(f"  {i:2d}. {t:5.1f}s  {s.type:<8} {s.duration:4.1f}s  {txt[:70]}")
        t += s.duration


def _denetle(ep: episode.Episode) -> None:
    uyarilar = denetim.check(ep)
    for u in uyarilar:
        print(f"  ⚠ {u}")
    for u in denetim.stil(ep):
        print(f"  ✎ {u}")
    for u in denetim.hakem_oncesi(ep):
        print(f"  ✎ {u}")
    if ep.gundem:
        print("  GÜNDEM bölümü: yayından önce docs/GUNDEM.md > 5. Kontrol listesi (yayın yasağı kontrolü dahil).")


def bakis_sorunlari(ep: episode.Episode) -> list[str]:
    """Kısa reel: her karakter görselinin bakış yönü data/karakter_yon.json'da kayıtlı olmalı. 'faces' tek başına
    yetmez: ajanlar oraya görselin kendi yönü yerine olması gereken yönü yazdı ve karakter dışarı baktı (2026-10-25)."""
    from . import facing
    out, gor = [], set()
    for i, s in enumerate(ep.scenes, 1):
        for c in s.chars:
            p = Path(c.img)
            if p in gor:
                continue
            gor.add(p)
            if not facing.registered(p):
                out.append(f"[bakış] sahne {i}: {p.name} kayıtlı değil (tahmin: {facing.guess(p)[0]}). PNG'yi aç, "
                           f"burun ve göz bebeklerinin DOSYADA hangi yana baktığını kaydet: python -m wojak yon {p} "
                           f"--yon sag|sol|on (karakterin bakması gereken yönü değil; aynalamayı motor yapar)")
            elif facing.faces_celiski(p, c.faces):
                out.append(f"[bakış] sahne {i}: {p.name} için faces: {c.faces} kayıtla çelişiyor "
                           f"(kayıt: {facing.registered(p)}); kayıt kullanıldı, faces satırını sil")
    return out


def cmd_bakis(a) -> None:
    """Diyalog sahnelerinin karelerini tek sayfada toplar: her karakter kadrajın ortasına bakmalı."""
    from PIL import ImageDraw
    ep = episode.load(a.episode)
    out_dir = config.OUT / ep.id / "kareler"
    out_dir.mkdir(parents=True, exist_ok=True)
    w, kutular = 360, []
    for i, s in enumerate(ep.scenes):
        if s.type != "dialog" or not s.chars:
            continue
        im = Image.open(render.still(ep, i, out_dir / f"bakis_{i + 1:02d}.jpg", at=0.9, square=True))
        im = im.resize((w, round(w * im.height / im.width)))
        c = s.chars[0]
        cx = c.x if c.x is not None else {"left": 0.2, "right": 0.8}.get(c.side, 0.5)
        hedef = "SAGA" if cx < 0.42 else "SOLA" if cx > 0.58 else "ONE/serbest"
        ImageDraw.Draw(im).rectangle((0, 0, w, 22), fill="black")
        ImageDraw.Draw(im).text((6, 5), f"sahne {i + 1}: {c.side} -> {hedef} bakmali", fill="yellow")
        kutular.append(im)
    if not kutular:
        sys.exit("diyalog sahnesi yok")
    sayfa = Image.new("RGB", (w * len(kutular), kutular[0].height), "black")
    for i, im in enumerate(kutular):
        sayfa.paste(im, (i * w, 0))
    sayfa.save(out_dir / "bakis.jpg", quality=88)
    for u in bakis_sorunlari(ep):
        print(f"  ⚠ {u}")
    print(f"-> {out_dir / 'bakis.jpg'}  (her karede yüz ve göz bebekleri sarı yazıdaki yöne bakmalı)")


def cmd_check(a) -> None:
    ep = episode.load(a.episode)
    _summary(ep)
    _denetle(ep)
    for u in bakis_sorunlari(ep):
        print(f"UYARI: {u}")
    for i, s in enumerate(ep.scenes, 1):
        if s.label:
            print(f"UYARI: sahne {i} 'label' içeriyor; videolarda etiket/atıf kullanılmıyor (hesap sahibi kararı)")
    if not 7 <= ep.duration <= 30:
        print(f"UYARI: süre {ep.duration:.1f} sn. 'Olay' formatında hedef 11-16 sn.")
    for i, s in enumerate(ep.scenes, 1):  # okuma süresi: orijinallerde 9 kelime 3,0 sn'de (STIL.md)
        if s.type == "dialog" and s.text:
            need = len(s.text.split()) / 3.5 + 0.4
            if s.duration + 0.15 < need:
                print(f"UYARI: sahne {i} okunamayabilir: {len(s.text.split())} kelime için ~{need:.1f} sn gerekli, "
                      f"süre {s.duration:.1f} sn")


def cmd_render(a) -> None:
    ep = episode.load(a.episode)
    _summary(ep)
    _denetle(ep)
    out_dir = config.OUT / ep.id
    t0 = time.time()
    mp4 = render.render(ep, out_dir, square=a.square, preview=a.preview, fill=a.dolgu)
    print(f"video -> {mp4}  ({time.time() - t0:.1f} sn)")
    if not a.preview:
        cover_idx = next((i for i, s in enumerate(ep.scenes) if s.type == "dialog"), 0)
        if ep.cover_scene:
            if not 1 <= ep.cover_scene <= len(ep.scenes):
                raise SystemExit(f"cover_scene {ep.cover_scene}: 1-{len(ep.scenes)} arası olmalı")
            cover_idx = ep.cover_scene - 1
        name = "kapak_kare.jpg" if a.square else ("kapak_dolgu.jpg" if a.dolgu else "kapak.jpg")
        cover = render.still(ep, cover_idx, out_dir / name, at=ep.cover_at, square=a.square, fill=a.dolgu)
        print(f"kapak -> {cover}")
        if a.square or a.dolgu:  # metinler aynı; ana paketin üzerine yazma (teslim ek dosyaları kendisi alır)
            return
        print(f"paket -> {pack.write(ep, out_dir, mp4)}")
        for w in pack.warnings(pack.texts(ep), ep):
            print(f"  ⚠ {w}")


def cmd_frames(a) -> None:
    ep = episode.load(a.episode)
    out_dir = config.OUT / ep.id / "kareler"
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = [render.still(ep, i, out_dir / f"{i + 1:02d}.jpg", at=0.9, square=True)
             for i in range(len(ep.scenes))]
    # Hepsini tek bir şeritte birleştir (hızlı göz kontrolü için)
    ims = [Image.open(p) for p in paths]
    w, h = 360, round(360 * ims[0].height / ims[0].width)
    strip = Image.new("RGB", (w * len(ims), h), "black")
    for i, im in enumerate(ims):
        strip.paste(im.resize((w, h)), (i * w, 0))
    strip.save(out_dir / "serit.jpg", quality=88)
    print(f"-> {out_dir}/serit.jpg")
    if ep.layout == "full":   # aynı şerit Shorts arayüzünün altında: yüz ve yazı örtülüyor mu
        from . import tam
        for i, im in enumerate(ims):
            strip.paste(tam.telefon(im).resize((w, h)), (i * w, 0))
        strip.save(out_dir / "serit_telefon.jpg", quality=88)
        print(f"-> {out_dir}/serit_telefon.jpg  (Shorts düğmeleri ve başlığı yaklaşık yerinde)")


def cmd_paket(a) -> None:
    ep = episode.load(a.episode)
    out_dir = config.OUT / ep.id
    out_dir.mkdir(parents=True, exist_ok=True)
    mp4 = out_dir / f"{ep.id}.mp4"
    print(f"paket -> {pack.write(ep, out_dir, mp4 if mp4.exists() else None, denetim=denetim.check(ep))}")
    for w in pack.warnings(pack.texts(ep), ep):
        print(f"  ⚠ {w}")
    dst = config.ROOT / "teslim" / ep.id
    if dst.exists():  # teslim edilmiş bölümün metinlerini de güncelle (video gerekmez)
        (dst / "metinler").mkdir(exist_ok=True)
        for f in (out_dir / "metinler").glob("*.txt"):
            shutil.copy2(f, dst / "metinler" / f.name)
        shutil.copy2(out_dir / "paylasim.md", dst / "paylasim.md")
        print(f"teslim metinleri güncellendi -> {dst}")


# Teslimin üretmediği, elle konan dosyalar: yeniden teslimde silinmez. RAPOR.md teslimle silindi (en-great-moon-hoax,
# 26.10); BEKLET silinirse bot bölümü yayınlar; YAYINLANDI.json'a ve botun onay kaydı ONAY.json'a hiç dokunulmaz.
TESLIM_KORUNAN = ("RAPOR.md", "BEKLET", "YAYINLANDI.json", "ONAY.json")


def gundem_eksikleri(ep) -> list[str]:
    """Gündem paketi için zorunlular (1.11): `gundem-` öneki (.gitignore bölümü ve paketi herkese açık depodan uzak tutar;
    yayın yasağı sonradan gelirse git geçmişinden silinemez) ve yayın botunun yasak taraması için sorgu ile olay yeri."""
    eksik = []
    if not ep.id.startswith("gundem-"):
        eksik.append("id 'gundem-' ile başlamalı (herkese açık depoya girmesin)")
    if not ep.yasak_sorgu:
        eksik.append("yasak_sorgu yok (2-3 ayırt edici kelime: isim, yer)")
    if not ep.olay_yeri:
        eksik.append('olay_yeri yok (ilçe ve il: "Gebze, Kocaeli")')
    return eksik


def gundem_dosyalari(ep, dst: Path) -> None:
    """Yayın botunun yayın yasağı taraması için GUNDEM.json: yayından hemen önce (haberde yasak varsa bot yayınlamaz) ve
    yayından sonra 14 gün. 2.11'den beri onay adımı yok (hesap sahibi: "her şeyi onaylıyorum"), BEKLET yazılmaz."""
    (dst / "GUNDEM.json").write_text(json.dumps({"sorgu": ep.yasak_sorgu, "yer": ep.olay_yeri}, ensure_ascii=False,
                                                indent=2) + "\n", encoding="utf-8")


def cmd_teslim(a) -> None:
    """Onaya gidecek her şeyi tek klasörde toplar (repoda kalır, hesap sahibi GitHub'dan da indirebilir)."""
    ep = episode.load(a.episode)
    src = config.OUT / ep.id
    mp4 = src / f"{ep.id}.mp4"
    if not mp4.exists() or not (src / "kapak.jpg").exists():
        sys.exit(f"Önce render: python -m wojak render {a.episode}")
    # Kapılar mevcut teslim/<id>/ silinmeden ÖNCE: engellenen bir deneme eski geçerli paketi bozmasın.
    if ep.gundem and gundem_eksikleri(ep):   # --zorla geçmez: onaysız ya da herkese açık yayın riski
        sys.exit("Gündem paketi: " + "; ".join(gundem_eksikleri(ep)))
    uyarilar = denetim.check(ep)
    for u in uyarilar:
        print(f"  ⚠ {u}")
    if ep.gundem and uyarilar and not a.zorla:
        sys.exit("Güncel olay bölümünde denetim uyarıları var; düzelt ya da bilerek --zorla kullan.")
    sinir = pack.warnings(pack.texts(ep), ep)
    for w in sinir:
        print(f"  ⚠ {w}")
    if sinir and not a.zorla:
        sys.exit("Paket sınırları aşıldı ya da hikâye boş; düzelt ya da bilerek --zorla kullan.")
    bakis = bakis_sorunlari(ep)
    for u in bakis:
        print(f"  ⚠ {u}")
    if bakis and not a.zorla:
        sys.exit("Karakter bakış kaydı eksik ya da çelişkili; kaydet, `python -m wojak bakis` ile kareleri gözle kontrol "
                 "et, yeniden render et. Bilerek geçmek için --zorla.")
    for u in denetim.hakem_oncesi(ep):   # yalnız uyarı: teslimi durdurmaz
        print(f"  ✎ {u}")
    yml = ep.dir / "episode.yaml"
    if yml.exists() and mp4.stat().st_mtime < yml.stat().st_mtime:
        print("  ⚠ video episode.yaml'dan eski: sahneler değiştiyse önce yeniden render et")
    pack.write(ep, src, mp4, denetim=uyarilar)
    dst = config.ROOT / "teslim" / ep.id
    korunan = {n: (dst / n).read_bytes() for n in TESLIM_KORUNAN if (dst / n).is_file()}
    if dst.exists():
        shutil.rmtree(dst)
    (dst / "metinler").mkdir(parents=True)
    for n, b in korunan.items():
        (dst / n).write_bytes(b)
    shutil.copy2(mp4, dst / mp4.name)
    # kenarlık A/B testi sürümü varsa o da gider (KONSEPT §3)
    for name in ("kapak.jpg", "paylasim.md", f"{ep.id}_dolgu.mp4", "kapak_dolgu.jpg"):
        if (src / name).exists():
            shutil.copy2(src / name, dst / name)
    for f in (src / "metinler").glob("*.txt"):
        shutil.copy2(f, dst / "metinler" / f.name)
    if ep.gundem:
        gundem_dosyalari(ep, dst)
    print(f"teslim -> {dst}")
    for f in sorted(dst.rglob("*")):
        if f.is_file():
            n = f.stat().st_size
            print(f"  {f.relative_to(dst)}  ({n / 1e6:.1f} MB)" if n > 1e5 else f"  {f.relative_to(dst)}  ({n / 1e3:.1f} KB)")


def cmd_yon(a) -> None:
    from . import facing
    if a.yon and len(a.png) != 1:
        sys.exit("Yön kaydederken tek dosya ver: python -m wojak yon <png> sag|sol|on")
    for p in a.png:
        if a.yon:
            print(f"{p}: {facing.register(Path(p), a.yon)} (kaydedildi)")
        else:
            g, s = facing.guess(Path(p))
            print(f"{p}: kayıt={facing.registered(Path(p)) or '-'}  tahmin={g} ({s:+.3f})")


def cmd_new(a) -> None:
    if a.kanal == "en" and not a.id.startswith("en-"):
        sys.exit("İngilizce kanal (Wojak Past Files) bölüm id'si 'en-' ile başlar")
    dst = config.ROOT / "episodes" / a.id
    if dst.exists():
        sys.exit(f"zaten var: {dst}")
    shutil.copytree(config.ROOT / "episodes" / "_sablon", dst)
    yml = dst / "episode.yaml"
    head = f"id: {a.id}" + (f"\nkanal: {a.kanal}  # {config.KANALLAR[a.kanal]['ad']}" if a.kanal != "tr" else "")
    yml.write_text(yml.read_text(encoding="utf-8").replace("id: sablon", head), encoding="utf-8")
    print(f"-> {dst}")


def main(argv=None) -> None:
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv and argv[0] == "uzun":   # uzun format motoru kendi alt komutlarını ayrıştırır
        from .uzun.cli import main as uzun_main
        return uzun_main(argv[1:])
    ap = argparse.ArgumentParser(prog="wojak", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("render")
    p.add_argument("episode")
    p.add_argument("--square", action="store_true")
    p.add_argument("--preview", action="store_true")
    p.add_argument("--dolgu", action="store_true", help="üst/alt bantları karenin bulanık hâliyle doldur")
    p.set_defaults(fn=cmd_render)
    for name, fn in (("check", cmd_check), ("frames", cmd_frames), ("paket", cmd_paket), ("bakis", cmd_bakis)):
        p = sp.add_parser(name)
        p.add_argument("episode")
        p.set_defaults(fn=fn)
    p = sp.add_parser("teslim")
    p.add_argument("episode")
    p.add_argument("--zorla", action="store_true", help="denetim/sınır uyarılarına rağmen teslim et (bilerek)")
    p.set_defaults(fn=cmd_teslim)
    p = sp.add_parser("yon", help="karakter görselinin bakış yönü: göster ya da kaydet")
    p.add_argument("png", nargs="+")
    p.add_argument("--yon", choices=["sag", "sol", "on", "right", "left", "front"],
                   help="PNG dosyasının KENDİ baktığı yön (burun/göz bebekleri); karakterin bakması gereken yön "
                        "değil, aynalamayı motor yapar. Yoksa kayıt + tahmin gösterilir")
    p.set_defaults(fn=cmd_yon)
    p = sp.add_parser("new")
    p.add_argument("id")
    p.add_argument("--kanal", choices=sorted(config.KANALLAR), default="tr",
                   help="kanal profili: tr = Tarihsel Wojak, en = Wojak Past Files (id 'en-' ile başlar)")
    p.set_defaults(fn=cmd_new)
    sp.add_parser("uzun", help="uzun format (YouTube 16:9) motoru: python -m wojak uzun --help")
    a = ap.parse_args(argv)
    try:
        a.fn(a)
    except episode.EpisodeError as e:
        sys.exit(f"HATA: {e}")


if __name__ == "__main__":
    main()
