# -*- coding: utf-8 -*-
"""Filigrane « Cabinet EXKI » sur les photos du cabinet.
Sources non filigranées : outils/photos-sources/ ; sorties : static/img/*.webp
Usage : python3 outils/filigrane.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = pathlib.Path(__file__).resolve().parent
SRC, OUT = R / 'photos-sources', R.parent / 'static' / 'img'
LOGO = Image.open(OUT / 'logo-exki-blanc-96.png').convert('RGBA')
POLICE = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'

# source -> (nom de sortie, largeur maxi)
PHOTOS = {
    'realisation-self.webp': ('realisation-self.webp', 1600),
    'realisation-cuisson.webp': ('realisation-cuisson.webp', 1600),
    'realisation-comptoir.webp': ('realisation-comptoir.webp', 1600),
    'realisation-terrasse.webp': ('realisation-terrasse.webp', 1600),
    'conception-plan-zones.webp': ('conception-plan-zones.webp', 1600),
    'porte-collectivites.webp': ('porte-collectivites.webp', 1200),
    'projet-3d.jpg': ('conception-projet-3d.webp', 1600),
    'corner-cuisson.jpg': ('realisation-corner-cuisson.webp', 1448),
    'buffet.jpg': ('realisation-buffet.webp', 1254),
    'plan-implantation.jpg': ('conception-plan-implantation.webp', 1407),
    'plaque.jpg': ('terrain-plaque-signaletique.webp', 960),
}


def filigrane(im):
    im = im.convert('RGBA')
    w, h = im.size
    u = max(w, h) / 1600                       # échelle
    hl = int(34 * u)
    logo = LOGO.resize((int(LOGO.width * hl / LOGO.height), hl), Image.LANCZOS)
    font = ImageFont.truetype(POLICE, int(22 * u))
    texte = 'Cabinet EXKI'
    tw = font.getbbox(texte)[2]
    marge, ecart = int(26 * u), int(10 * u)
    bw, bh = logo.width + ecart + tw, hl
    x, y = w - marge - bw, h - marge - bh
    calque = Image.new('RGBA', im.size, (0, 0, 0, 0))
    calque.alpha_composite(logo, (x, y))
    ImageDraw.Draw(calque).text((x + logo.width + ecart, y + hl / 2), texte, font=font, fill=(255, 255, 255, 255), anchor='lm')
    # ombre douce pour rester lisible sur fond clair
    ombre = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ombre.putalpha(calque.getchannel('A').point(lambda a: int(a * .55)))
    ombre = ombre.filter(ImageFilter.GaussianBlur(4 * u))
    calque.putalpha(calque.getchannel('A').point(lambda a: int(a * .82)))
    im.alpha_composite(ombre)
    im.alpha_composite(calque)
    return im.convert('RGB')


for src, (nom, lmax) in PHOTOS.items():
    im = Image.open(SRC / src)
    if im.width > lmax:
        im = im.resize((lmax, round(im.height * lmax / im.width)), Image.LANCZOS)
    filigrane(im).save(OUT / nom, 'WEBP', quality=82, method=6)
    print(nom, im.size)
