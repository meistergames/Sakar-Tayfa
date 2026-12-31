"""Kaydırarak okunan kitabı yapar: python3 kitap/okuma.py  ->  kitap/okuma/
Metin metin/kitap-1 ve kitap-2'den, birinci kitapta resimlerin yeri sayfalar.py'deki listeden gelir. Sayfalara bölme işini ekran boyuna göre sayfa kendisi yapar."""
import base64, glob, json, os, shutil
from sayfalar import KOK, R, BOLUMLER, resim, paragraf
C = KOK + '/kitap/okuma/'; T = KOK + '/gorsel/referans/tayfa-v2.png'
# Resimleri henüz bitmeyen bölümler: (paragraf başlangıcı, düzen, resim, kesit)
EK = {6: [('Şehir oradaydı', 'kucuk', T, (1060, 250, 1232, 520))],
      7: [('O martıyı', 'kucuk', R + '1-4-bag-bitmedi.png', (1040, 50, 1300, 270))]}
# İkinci kitabın kendi resimleri gelene kadar her bölüm, birinci kitaptan küçük bir kesitle açılır.
IKI = {1: (KOK + '/gorsel/referans/talih-kusu.png', None), 2: (R + '4-1-tepsiye-bakma.png', (400, 130, 560, 320)),
       3: (R + '5-2-kacak-kazanlar.png', (365, 295, 615, 500)), 4: (R + '3-4-bizi-goruyorlar-mi.png', (425, 180, 740, 450)),
       5: (KOK + '/gorsel/referans/hoca-hekim.png', (850, 50, 1090, 240)), 6: (R + '4-3-guney.png', (300, 105, 480, 300)),
       7: (R + '5-1-yedi-kara-kaya.png', (300, 395, 565, 670))}
for x in glob.glob(C + '*.jpg'): os.remove(x)
def kaydet(ad, yol, kesit):
    open(C + ad, 'wb').write(base64.b64decode(resim(yol, kesit).split(',')[1])); return ad
def metin(p):
    if not p.startswith('>'): return paragraf(p)
    return '<p class="mektup">' + '<br>'.join(s.lstrip('> ') for s in p.split('\n')) + '</p>'
def bolumler(k):
    liste = []
    for n in range(1, 8):
        bas, m = open(f'{KOK}/metin/kitap-{k}/bolum-0{n}.md', encoding='utf-8').read().split('\n', 1)
        ps = [p.strip() for p in m.split('\n\n') if p.strip()]
        N = '> Okuma notu: '; notu = ' '.join(p[len(N):] for p in ps if p.startswith(N))
        ps = [p for p in ps if not p.startswith(N) and p != '**SON**']
        while ps[0] == '⁂': ps.pop(0)
        yer = {}
        if k == 2: yer[0] = dict(r=kaydet(f'k2-{n}.jpg', *IKI[n]), k=True)
        else:
            for j, s in enumerate(BOLUMLER[n - 1][1] if n <= len(BOLUMLER) else EK[n]):
                if s[1] == 'kapak': continue
                i = next(i for i, p in enumerate(ps) if p.startswith(s[0]))
                yer[i] = dict(r=kaydet(f'b{n}-{j}.jpg', s[2], s[3]), k=s[1] == 'kucuk')
        liste.append(dict(ad=bas[2:], notu=notu, p=[metin(p) for p in ps], r=yer))
    return liste
kaydet('kapak.jpg', R + '1-1-bir-varmis.png', None)
kitap = [dict(ad='Bir Bardak Su', b=bolumler(1)), dict(ad='Altın Tüy', b=bolumler(2))]
for x in glob.glob(KOK + '/kitap/yazitipi/*.woff2'):
    if '-700-' not in x: shutil.copy(x, C)
s = open(KOK + '/kitap/okuma-sablon.html', encoding='utf-8').read()
open(C + 'index.html', 'w', encoding='utf-8').write(s.replace('/*VERI*/[]', json.dumps(kitap, ensure_ascii=False).replace('</', '<\\/')))
print(sum(len(b['r']) for k in kitap for b in k['b']) + 1, 'resim')
