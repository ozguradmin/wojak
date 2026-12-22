"""en-cicero-fake-pounds gorselleri: python episodes/en-cicero-fake-pounds/gorsel.py
arka.jpg  : Ankara Gari (bugunku renkli fotograf, kare kirpim, renk 0.70, parlaklik 0.95)
ev_1.jpg  : Operation Bernhard 10 sterlin (Spy Museum vitrini), 1080 genislik
ev_2.jpg  : Operation Bernhard 5 sterlin (on yuz kirpimi), 1080 genislik
"""
from pathlib import Path
from PIL import Image, ImageEnhance

H = Path(__file__).resolve().parent / "img"

# Arka plan: Gargarapalvin, 'Ankara Gari, Ankara (24.03.2023) 82.jpg' (CC BY 4.0)
im = Image.open(H / "kaynak_ankara_gar.jpg").convert("RGB")
w, h = im.size
x0 = 110
im = im.crop((x0, 0, x0 + h, h))
im = ImageEnhance.Color(im).enhance(0.70)
im = ImageEnhance.Brightness(im).enhance(0.95)
im = im.resize((1080, 1080), Image.LANCZOS)
im.save(H / "arka.jpg", quality=92)

e = Image.open(H / "bernhard-forged-note-joyofmuseums.jpg").convert("RGB")
e.resize((1080, round(e.height * 1080 / e.width)), Image.LANCZOS).save(H / "ev_1.jpg", quality=93)
# 5 sterlin: dikey kompozitin ust yarisi (on yuz); 1280x1609 -> kirpim -> 1080 genislik
f = Image.open(H / "bernhard-5-pounds.jpg").convert("RGB")
f = f.crop((10, 10, 1270, 810))
f = f.resize((1080, round(f.height * 1080 / f.width)), Image.LANCZOS)
f.save(H / "ev_2.jpg", quality=93)
print(f.size)
