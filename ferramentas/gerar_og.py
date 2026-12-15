"""Gera site/og-pt.png e site/og-en.png (1200x630), a prévia do link no WhatsApp, X etc."""
import os, json
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = 'C:/Windows/Fonts/' if os.name == 'nt' else '/usr/share/fonts/truetype/'
BG, INK, LINE, PAPER, MUTED, ACC = '#0d0d0c', '#151513', '#2a2925', '#f1ece2', '#a39d91', '#e8713c'
n = len(json.load(open(os.path.join(R, 'catalogo.json'), encoding='utf-8')))
TXT = {
 'pt': ('Cole este link no seu Claude.', 'Ele faz o resto.', f'{n} skills mais úteis · revisão de segurança antes de instalar'),
 'en': ('Paste this link into your Claude.', 'It does the rest.', f'{n} most useful skills · security review before installing'),
}
def fonte(nome, tam):
    return ImageFont.truetype(os.path.join(F, nome), tam)
for lang, (l1, l2, rod) in TXT.items():
    im = Image.new('RGB', (1200, 630), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1199, 629], outline=LINE, width=2)
    x = 80
    logo = fonte('ariblk.ttf', 30)
    for parte, cor in (('CLAUDE', PAPER), ('/', ACC), ('STARTS', PAPER), ('/', ACC), ('HERE', PAPER)):
        d.text((x, 70), parte, font=logo, fill=cor); x += d.textlength(parte, font=logo)
    big = fonte('ariblk.ttf', 62 if lang == 'pt' else 58)
    d.text((80, 190), l1, font=big, fill=PAPER)
    d.text((80, 275), l2, font=big, fill=ACC)
    # caixa do link, como no site
    d.rectangle([80, 400, 1120, 490], fill=INK, outline=LINE, width=2)
    d.text((110, 423), 'claudestartshere.vercel.app', font=fonte('consolab.ttf', 40), fill=PAPER)
    d.text((80, 535), rod, font=fonte('segoeui.ttf', 28), fill=MUTED)
    im.save(os.path.join(R, 'site', f'og-{lang}.png'), optimize=True)
print('og pronto')
