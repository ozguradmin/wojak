#!/usr/bin/env bash
# Bulut oturumu kurulumu, tek komut ve kısa çıktı (her adım bir satır OK/FAIL; ayrıntı $LOG'da).
#
#   bash tools/hazirla.sh /workspace/wojak-ozel        # tr kanalı
#   bash tools/hazirla.sh /workspace/wojak-en-ozel     # en kanalı (font yine wojak-ozel'den gelir)
#
# Her oturum aynı tuzaklara düşüyordu (docs/OGRENILENLER.md, 23-28.10.2026): /home/user yokken `ln -sfn` sessizce
# başarısız ve bir test düşüyor; iki depo da ayrık HEAD'de açılıyor (commit kayboluyor, `git pull` duruyor); font ve
# referans elle kuruluyor. Sert hata (çıkış kodu 1): font, referans, testler. Diğerleri uyarı.
set -u

OZEL="${1:-/workspace/wojak-ozel}"
WOJAK="${WOJAK:-/workspace/wojak}"
FONT_DEPO="${FONT_DEPO:-/workspace/wojak-ozel}"   # lisanslı font en kanalında da wojak-ozel'de
FONT=AvenirLTStd-BoldItalic-TR.otf
LOG="${LOG:-/tmp/hazirla.log}"
: > "$LOG"
SERT=0

ok()   { printf 'OK    %s\n' "$*"; }
fail() { printf 'FAIL  %s  (ayrıntı: %s)\n' "$*" "$LOG"; }
sert() { fail "$@"; SERT=1; }

# 1. Sembolik bağ: testler ve eski yaml'lar /home/user/wojak yolunu kullanıyor
if mkdir -p /home/user >>"$LOG" 2>&1 && ln -sfn "$WOJAK" /home/user/wojak >>"$LOG" 2>&1 && [ -d /home/user/wojak/wojak ]; then
  ok "bağ: /home/user/wojak -> $WOJAK"
else
  fail "bağ: /home/user/wojak kurulamadı"
fi

# 2. Depolar: ayrık HEAD ise varsayılan dala geç, sonra çek
varsayilan_dal() {
  local d="$1" dal
  dal=$(git -C "$d" symbolic-ref -q --short refs/remotes/origin/HEAD 2>/dev/null | sed 's#^origin/##')
  [ -n "$dal" ] || dal=$(git -C "$d" ls-remote --symref origin HEAD 2>>"$LOG" | awk '/^ref:/ {sub("refs/heads/", "", $2); print $2; exit}')
  [ -n "$dal" ] || dal=$(git -C "$d" remote show origin 2>>"$LOG" | sed -n 's/.*HEAD branch: //p')
  printf '%s' "$dal"
}
for d in "$WOJAK" "$OZEL"; do
  if [ ! -d "$d/.git" ]; then fail "depo yok: $d"; continue; fi
  not=""
  if ! git -C "$d" symbolic-ref -q HEAD >/dev/null; then
    git -C "$d" fetch -q origin >>"$LOG" 2>&1
    dal=$(varsayilan_dal "$d")
    if [ -n "$dal" ] && git -C "$d" checkout -q "$dal" >>"$LOG" 2>&1; then
      not=" (ayrık HEAD -> $dal)"
    else
      fail "$d: ayrık HEAD, varsayılan dal ('$dal') açılamadı; yerel değişiklik varsa: git stash -u && git checkout <dal>"
      continue
    fi
  fi
  dal=$(git -C "$d" rev-parse --abbrev-ref HEAD)
  if git -C "$d" pull -q --rebase origin "$dal" >>"$LOG" 2>&1; then
    ok "git: $d [$dal]$not"
  else
    fail "git: $d [$dal]$not pull --rebase olmadı (ağ ya da yerel değişiklik)"
  fi
done

# 2b. Üretim anahtarı (hesap sahibi, 23.12.2026): kanalın özel deposunda URETIM_DURDUR dosyası varsa o kanalda üretim
#     durdurulmuştur; dosya silinince yeniden başlar. Hata değildir: oturum burada, hiçbir iş yapmadan biter (çıkış 3).
if [ -f "$OZEL/URETIM_DURDUR" ]; then
  printf '\n%s\n' "ÜRETİM DURDURULDU: $(basename "$OZEL")"
  sed 's/^/  /' "$OZEL/URETIM_DURDUR"
  cat <<'DUR'

  Bu bir hata değil, hesap sahibinin kararı. ŞİMDİ DUR ve oturumu bitir:
    - araştırma yapma, dosya okuma, alt ajan / iş parçacığı açma, bölüm üretme;
    - hiçbir depoya dosya yazma, commit ya da push yapma; bu anahtarı aşmayı ya da silmeyi deneme;
    - son mesajın tek cümle olsun: "Üretim hesap sahibinin kararıyla durduruldu; bu oturumda iş yapılmadı."
DUR
  exit 3
fi

cd "$WOJAK" || { sert "cd $WOJAK"; exit 1; }

# 3. Python paketleri (sessiz)
if python -m pip install -q -r requirements.txt pytest faster-whisper py7zr multivolumefile >>"$LOG" 2>&1; then
  ok "pip: requirements + pytest faster-whisper py7zr multivolumefile"
else
  fail "pip install"
fi

# 4. Lisanslı font (repoya girmez; yoksa Poppins'e düşer ve reel "kanal değil" görünür)
mkdir -p assets/fonts/ozel
if [ -f "assets/fonts/ozel/$FONT" ] || cp "$FONT_DEPO/$FONT" assets/fonts/ozel/ >>"$LOG" 2>&1; then
  ok "font: assets/fonts/ozel/$FONT"
else
  sert "font: $FONT_DEPO/$FONT yok"
fi

# 4b. Eski klasik kanal sesi (`music: klasik`, 12.11.2026; 13.11'den beri iki kanalda da her iki bölümden biri). Kanal
#     sesi açık repoya girmez; font gibi özel depodan gelir (önce kanalın kendi özel deposu, sonra wojak-ozel).
#     Yoksa yalnız uyarı: `music: klasik` imzaya düşer ve `check` bunu söyler.
KLASIK=kanal_orijinal_ses.m4a
mkdir -p assets/music/ozel
if [ -f "assets/music/ozel/$KLASIK" ] || cp "$OZEL/$KLASIK" assets/music/ozel/ >>"$LOG" 2>&1 \
   || cp "$FONT_DEPO/$KLASIK" assets/music/ozel/ >>"$LOG" 2>&1; then
  ok "klasik ses: assets/music/ozel/$KLASIK"
else
  fail "klasik ses: $OZEL/$KLASIK ve $FONT_DEPO/$KLASIK yok; music: klasik imzaya düşer"
fi

# 4c. Müzik sırası (`check`, 13.11.2026) kanalın önceki bölümünü git geçmişinden bulur; sığ klonda son 3 haftayı getir.
if [ "$(git rev-parse --is-shallow-repository 2>>"$LOG")" = "true" ]; then
  if git fetch -q --shallow-since="$(date -u -d '21 days ago' +%F 2>/dev/null || echo 2026-10-20)" origin >>"$LOG" 2>&1; then
    ok "git geçmişi: sığ klon son 3 haftaya derinleştirildi (müzik sırası)"
  else
    fail "git geçmişi: sığ klon derinleşmedi; check müzik sırasını denetleyemez"
  fi
fi

# 5. Referans reel'ler (hakemlerin kıyas kaynağı): yalnız referans/ yoksa aç
if ls referans/*.mp4 >/dev/null 2>&1; then
  ok "referans: zaten var ($(ls referans/*.mp4 | wc -l) mp4)"
elif python - "$FONT_DEPO/referans.7z" "$WOJAK" >>"$LOG" 2>&1 <<'PY'
import glob, sys
import py7zr
taban, hedef = sys.argv[1], sys.argv[2]
if glob.glob(taban + ".[0-9]*"):          # referans.7z.001, .002 ... (parçalı)
    import multivolumefile
    with multivolumefile.open(taban, mode="rb") as mv, py7zr.SevenZipFile(mv, "r") as z:
        z.extractall(hedef)
else:
    with py7zr.SevenZipFile(taban, "r") as z:
        z.extractall(hedef)
PY
then
  n=$(ls referans/*.mp4 2>/dev/null | wc -l)
  if [ "$n" -gt 0 ]; then ok "referans: açıldı ($n mp4)"; else sert "referans: arşiv açıldı ama referans/*.mp4 yok"; fi
else
  sert "referans: $FONT_DEPO/referans.7z açılamadı"
fi

# 6. İmza müziği (config.MUSIC_IMZA) ve hava kütüphanesi (config.MUSIC_HAVA, her havada en az bir parça) yerinde mi
if m=$(python - 2>>"$LOG" <<'PY2'
from wojak import config
eksik = [h for h in config.HAVALAR if not list(config.MUSIC_HAVA.glob(f"{h}_*.m4a"))]
print(f"{config.MUSIC_IMZA.relative_to(config.ROOT)} + {len(list(config.MUSIC_HAVA.glob('*.m4a')))} hava parçası"
      + (f", eksik hava: {eksik}" if eksik else ""))
raise SystemExit(0 if config.MUSIC_IMZA.exists() and not eksik else 1)
PY2
); then
  ok "müzik: $m"
else
  fail "müzik: $m (music: kanal yedek sese düşer ya da hava eksik)"
fi

# 7. Testler: yalnız özet satırı
ozet=$(python -m pytest tests -q -p no:cacheprovider 2>&1 | tee -a "$LOG" | tail -n 1)
if printf '%s' "$ozet" | grep -q "passed" && ! printf '%s' "$ozet" | grep -qE "failed|error"; then
  ok "testler: $ozet"
else
  sert "testler: $ozet"
  grep -E "^(FAILED|ERROR) " "$LOG" | head -n 5 | sed 's/^/      /'
fi

exit $SERT
