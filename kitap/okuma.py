"""Kaydırarak okunan kitabı yapar: python3 kitap/okuma.py  ->  kitap/okuma/
Metin metin/kitap-1'den, resimlerin yeri sayfalar.py'deki listeden gelir. Sayfalara bölme işini ekran boyuna göre sayfa kendisi yapar."""
import base64, glob, json, os, shutil
from sayfalar import KOK, R, BOLUMLER, resim, paragraf
C = KOK + '/kitap/okuma/'; T = KOK + '/gorsel/referans/tayfa-v2.png'
# Resimleri henüz bitmeyen bölümler: (paragraf başlangıcı, düzen, resim, kesit)
EK = {3: [('Hangisini aldığını', 'kucuk', R + '2-5-on-testi.png', (115, 490, 500, 756)), ('Ve kaydı.', 'ust', R + '3-2-kayan-reis.png', None)],
      4: [('Gün daha', 'kucuk', T, (372, 146, 534, 396))],
      5: [('Üç gün boyunca', 'kucuk', KOK + '/gorsel/referans/talih-kusu.png', None)],
      6: [('Şehir oradaydı', 'kucuk', T, (1060, 250, 1232, 520))],
      7: [('O martıyı', 'kucuk', R + '1-4-bag-bitmedi.png', (1040, 50, 1300, 270))]}
for x in glob.glob(C + '*.jpg'): os.remove(x)
def kaydet(ad, yol, kesit):
    open(C + ad, 'wb').write(base64.b64decode(resim(yol, kesit).split(',')[1])); return ad
kitap = []
for n in range(1, 8):
    bas, m = open(f'{KOK}/metin/kitap-1/bolum-0{n}.md', encoding='utf-8').read().split('\n', 1)
    ps = [p.strip() for p in m.split('\n\n') if p.strip()]
    notu = ' '.join(p[1:].strip() for p in ps if p.startswith('>')).replace('Okuma notu: ', '')
    ps = [p for p in ps if not p.startswith('>') and p != '**SON**']
    while ps[0] == '⁂': ps.pop(0)
    yer = {}
    for j, s in enumerate(BOLUMLER[n - 1][1] if n <= len(BOLUMLER) else EK[n]):
        if s[1] == 'kapak': continue
        i = next(i for i, p in enumerate(ps) if p.startswith(s[0]))
        yer[i] = dict(r=kaydet(f'b{n}-{j}.jpg', s[2], s[3]), k=s[1] == 'kucuk')
    kitap.append(dict(ad=bas[2:], notu=notu, p=[paragraf(p) for p in ps], r=yer))
kaydet('kapak.jpg', R + '1-1-bir-varmis.png', None)
for x in glob.glob(KOK + '/kitap/yazitipi/*.woff2'):
    if '-700-' not in x: shutil.copy(x, C)
s = open(KOK + '/kitap/okuma-sablon.html', encoding='utf-8').read()
open(C + 'index.html', 'w', encoding='utf-8').write(s.replace('/*VERI*/[]', json.dumps(kitap, ensure_ascii=False).replace('</', '<\\/')))
print(sum(len(b['r']) for b in kitap) + 1, 'resim')
