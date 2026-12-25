"""Resimli kitap sayfalarını PDF yapar: python3 kitap/sayfalar.py
Her sayfa, metindeki bir paragrafın başlangıcıyla açılır ve bir sonraki sayfanın başlangıcına kadar sürer."""
import os, re, html, io, base64
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = KOK + '/gorsel/kitap-1/'; T = KOK + '/gorsel/referans/tayfa-v2.png'
# (paragraf başlangıcı, düzen, resim, kesit)   düzen: ust | alt | kucuk
H = KOK + '/gorsel/referans/hoca-hekim.png'
CIKTI = 'kitap/sakar-tayfa-1-resimli.pdf'
BOLUMLER = [('metin/kitap-1/bolum-01.md', [
 ('Bir varmış', 'kapak', R + '1-1-bir-varmis.png', None),
 ('DANGIRT!', 'ust', R + '1-2-dangirt.png', None),
 ('Doruk cümlesini', 'alt', R + '1-3-isikli-tas.png', None),
 ('Tam o sırada geminin', 'kucuk', T, (372, 146, 534, 396)),
 ('Dördüncü adımda', 'ust', R + '1-4-bag-bitmedi.png', None),
 ('"İndirelim seni', 'kucuk', R + '1-4-bag-bitmedi.png', (596, 380, 846, 610)),
 ('Havaya uçan su', 'alt', R + '1-5-tedbir-aliyorum.png', None),
 ('Doruk mutfağa geri', 'ust', R + '1-6-hapsu.png', None),
 ('Doruk elini uzattı', 'kucuk', R + '1-6-hapsu.png', (540, 66, 890, 440)),
 ('Bulut dağıldı', 'kucuk', T, (1060, 250, 1232, 520)),
 ('Doruk güverteye çıktı', 'kucuk', R + '1-3-isikli-tas.png', (628, 348, 838, 480)),
]), ('metin/kitap-1/bolum-02.md', [
 ('Doruk\'un elinde', 'bolum', R + '2-1-hocaya.png', None),
 ('Hoca, geminin en', 'kucuk', H, (270, 130, 500, 500)),
 ('Hoca\'nın gözleri', 'ust', R + '2-2-ucan-takke.png', None),
 ('"CİN!"', 'kucuk', R + '2-2-ucan-takke.png', (890, 350, 1200, 660)),
 ('"Hoca çare', 'kucuk', H, (840, 60, 1090, 470)),
 ('Tam o sırada İnci', 'alt', R + '2-3-tokalasma.png', None),
 ('"Şey,"', 'kucuk', R + '2-4-hik.png', (610, 430, 800, 600)),
 ('Etrafına bakındı', 'ust', R + '2-4-hik.png', None),
 ('Doruk koridorda', 'kucuk', R + '2-5-on-testi.png', (468, 232, 640, 440)),
 ('Ambar karanlıktı', 'alt', R + '2-5-on-testi.png', None),
]), ('metin/kitap-1/bolum-03.md', [
 ('Hangisini aldığını', 'kucuk', R + '2-5-on-testi.png', (115, 490, 500, 756)),
 ('Doruk, Reis\'in', 'kucuk', R + '3-2-kayan-reis.png', (1000, 110, 1180, 425)),
 ('Durdu.', 'ust', R + '3-1-zeytin-tadinda.png', None),
 ('"Evlat," dedi', 'kucuk', R + '3-1-zeytin-tadinda.png', (425, 90, 615, 280)),
 ('Ve kaydı.', 'ust', R + '3-2-kayan-reis.png', None),
 ('Doruk ona yardım', 'kucuk', R + '3-3-iki-tas.png', (95, 380, 335, 620)),
 ('Reis yanına geldi', 'ust', R + '3-3-iki-tas.png', None),
 ('Doruk biraz durdu', 'kucuk', R + '3-3-iki-tas.png', (500, 545, 780, 715)),
 ('Doruk köşkten', 'kucuk', T, (1060, 250, 1232, 520)),
 ('O gece Doruk', 'ust', R + '3-4-bizi-goruyorlar-mi.png', None),
]), ('metin/kitap-1/bolum-04.md', [
 ('Gün daha', 'bolum', R + '4-1-tepsiye-bakma.png', None),
 ('İçeride Reis', 'kucuk', R + '4-3-guney.png', (75, 255, 265, 585)),
 ('Reis balık derisi', 'kucuk', R + '3-3-iki-tas.png', (500, 545, 780, 715)),
 ('Bu denizin dibinde', 'ust', R + '4-2-yadakent-masali.png', None),
 ('Usta öne eğildi', 'kucuk', R + '4-1-tepsiye-bakma.png', (400, 130, 560, 320)),
 ('Doruk bir şey', 'kucuk', R + '4-3-guney.png', (1000, 235, 1170, 375)),
 ('"Güney!" diye', 'ust', R + '4-3-guney.png', None),
 ('Reis parmağını', 'kucuk', R + '1-4-bag-bitmedi.png', (1040, 50, 1300, 270)),
]), ('metin/kitap-1/bolum-05.md', [
 ('Üç gün boyunca', 'bolum', R + '5-1-yedi-kara-kaya.png', None),
 ('Sonra fırtına geldi', 'kucuk', R + '5-2-kacak-kazanlar.png', (100, 480, 415, 700)),
 ('Hoca güverteye', 'ust', R + '5-2-kacak-kazanlar.png', None),
 ('Yukarıda bir yelken', 'kucuk', R + '5-4-ama-tuttum.png', (560, 35, 740, 235)),
 ('Herkes sisin', 'kucuk', R + '5-3-beni-dinleyin.png', (120, 325, 440, 560)),
 ('"BENİ DİNLEYİN!"', 'ust', R + '5-3-beni-dinleyin.png', None),
 ('Sonra büyük dalga', 'kucuk', R + '5-2-kacak-kazanlar.png', (150, 175, 440, 335)),
 ('Korkut kendini', 'ust', R + '5-4-ama-tuttum.png', None),
 ('Dördü birden', 'kucuk', R + '5-4-ama-tuttum.png', (450, 405, 610, 585)),
 # 5-5 gelince bu sayfa 'ust' olacak
 ('Altıncı kardeş', 'kucuk', R + '3-4-bizi-goruyorlar-mi.png', (730, 100, 1040, 510)),
])]
def uri(b, tur): return f'data:{tur};base64,' + base64.b64encode(b).decode()
ZEMIN = (249, 243, 228)
def resim(yol, kesit):
    # Kenarları sayfa rengine karıştırır; kesitler yumuşak bir oval olur.
    im = Image.open(yol).convert('RGB')
    if kesit: im = im.crop(kesit); im = im.resize((im.width * 4, im.height * 4), Image.LANCZOS)
    m = Image.new('L', im.size, 0); c = ImageDraw.Draw(m); k = min(im.size) // (14 if kesit else 40)
    (c.ellipse if kesit else c.rectangle)((k, k, im.width - k, im.height - k), fill=255)
    im = Image.composite(im, Image.new('RGB', im.size, ZEMIN), m.filter(ImageFilter.GaussianBlur(k * .45)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=93); return uri(b.getvalue(), 'image/jpeg')
def paragraf(p):
    if p == '⁂': return '<div class="ara"></div>'
    s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html.escape(p, quote=False))
    s = re.sub(r'"([^"]*)"', r'“\1”', s)
    c = re.sub(r'[^A-ZÇĞİÖŞÜa-zçğıöşü]', '', p)
    if c and c == c.replace('i', 'İ').upper() and len(p.split()) <= 5: return f'<p class="ses">{s}</p>'
    return f'<p>{s}</p>'
if __name__ == '__main__':
    F = KOK + '/kitap/yazitipi/'; font = ''
    for ad, dosya, w in [('Andika', 'andika', 400), ('Andika', 'andika', 700), ('Baslik', 'grandstander', 800)]:
        for k, u in [('latin', 'U+0000-00FF,U+2000-206F'), ('latin-ext', 'U+0100-02FF,U+1E00-1EFF')]:
            font += f"@font-face{{font-family:{ad};font-weight:{w};unicode-range:{u};src:url({uri(open(f'{F}{dosya}-{k}-{w}-normal.woff2','rb').read(),'font/woff2')})}}"
    css = font + '''@page{size:210mm 260mm;margin:0}*{box-sizing:border-box}body{margin:0;background:#f9f3e4;color:#3a2415;font:15pt/1.5 Andika}
    section{position:relative;width:210mm;height:260mm;overflow:hidden;background:#f9f3e4;display:flex;flex-direction:column;break-after:page}
    .buyuk{width:210mm;height:118.1mm;display:block;flex:none}.m{flex:1;min-height:0;padding:3mm 20mm 0;margin-bottom:17mm;overflow:hidden;display:flex;flex-direction:column;justify-content:center}
    .alt .m{order:-1;padding-top:14mm;margin-bottom:0}.alt .buyuk{margin-bottom:14mm}.kucuk .m{padding:18mm 24mm 0}p{margin:0 0 .5em}.ses{font:800 1.75em/1.1 Baslik;color:#b23a26;margin:.15em 0 .4em}
    h1{font:800 46pt/1 Baslik;color:#235a5b;margin:15mm 0 0;text-align:center}h2{font:800 20pt/1.2 Baslik;margin:3mm 0 5mm;text-align:center}.alt-baslik{text-align:center;font-size:13pt;margin:2mm 0 0}
    .kesit{float:right;width:62mm;margin:0 0 4mm 8mm}.kesit.yan{width:74mm}
    .yeni h2{font-size:26pt;color:#235a5b;margin:14mm 0 3mm}.ara{height:1.1em}.no{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font:800 12pt Baslik;color:#235a5b}'''
    g = ''; n = 0
    for dosya, sayfalar in BOLUMLER:
        bas, m = open(f'{KOK}/{dosya}', encoding='utf-8').read().split('\n', 1)
        ps = [p.strip() for p in m.split('\n\n') if p.strip() and not p.strip().startswith('>')]
        while ps[0] == '⁂': ps.pop(0)
        bs = [next(i for i, p in enumerate(ps) if p.startswith(s[0])) for s in sayfalar] + [len(ps)]
        assert bs == sorted(bs) and bs[0] == 0, (dosya, bs)
        for s, a, b in zip(sayfalar, bs, bs[1:]):
            n += 1; q = ps[a:b]
            while q[-1] == '⁂': q.pop()
            m = ''.join(map(paragraf, q)); src = resim(s[2], s[3]); h = f'<h2>{bas[2:]}</h2>'
            if s[1] == 'kapak': g += f'<section class="ust"><h1>Sakar Tayfa</h1><p class="alt-baslik">Birinci kitap: Bir Bardak Su</p><img class="buyuk" src="{src}"><div class="m">{h}<div>{m}</div></div>'
            elif s[1] == 'bolum': g += f'<section class="ust yeni">{h}<img class="buyuk" src="{src}"><div class="m"><div>{m}</div></div>'
            elif s[1] == 'kucuk': g += f'<section class="kucuk{"" if a else " yeni"}">{"" if a else h}<div class="m"><div><img class="kesit {"yan" if s[3][2]-s[3][0] > s[3][3]-s[3][1] else ""}" src="{src}">{m}</div></div>'
            else: g += f'<section class="{s[1]}"><img class="buyuk" src="{src}"><div class="m"><div>{m}</div></div>'
            g += f'<div class="no">{n}</div></section>'
    js = '''()=>[...document.querySelectorAll('.m')].map(m=>{const max=15;let f=max;const d=m.lastElementChild;const c=getComputedStyle(m);const yer=()=>m.clientHeight-parseFloat(c.paddingTop)-parseFloat(c.paddingBottom)-(m.children.length>1?m.children[0].offsetHeight+30:0);
    do{m.style.fontSize=f+'pt';f-=.25}while(d.scrollHeight>yer()&&f>8);return (f+.25)})'''
    with sync_playwright() as p:
        b = p.chromium.launch(); s = b.new_page(); s.set_content(f'<!doctype html><meta charset=utf-8><style>{css}</style>{g}'); s.evaluate('document.fonts.ready'); s.wait_for_timeout(500)
        print('punto:', s.evaluate(js)); s.pdf(path=f"{KOK}/{CIKTI}", prefer_css_page_size=True, print_background=True); b.close()
