"""en-slotin-demon-core arka plani:  python episodes/en-slotin-demon-core/gorsel.py
kaynak (ham, serbest): img/arka_1.jpg (HABS Fuller Lodge, PD-USGov-NPS, Commons) -> img/arka.jpg (1080x1080, hafif sicak ton)
Kanit kareleri (ev_1, ev_2) kanit.py ile uretilir.
"""
from pathlib import Path
from PIL import Image, ImageEnhance

IMG = Path(__file__).resolve().parent / "img"

# film kenari (siyah bant) disinda kare kirpim
a = Image.open(IMG / "arka_1.jpg").convert("L").crop((300, 30, 1150, 880))
a = a.resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Brightness(a).enhance(0.97)
r, g, b = [a.point(lambda v, m=m: min(255, int(v * m))) for m in (1.0, 0.975, 0.93)]   # hafif sicak (sepya) ton
Image.merge("RGB", (r, g, b)).save(IMG / "arka.jpg", quality=93)
