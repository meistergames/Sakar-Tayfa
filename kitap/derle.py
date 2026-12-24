"""metin/ klasöründeki bölümlerden kitap/ dosyalarını üretir: python3 kitap/derle.py"""
import glob, re, os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KITAPLAR = [(1, 'Birinci', 'Bir Bardak Su', 'bir-bardak-su'), (2, 'İkinci', 'Altın Tüy', 'altin-tuy')]
for no, sira, ad, dosya in KITAPLAR:
    bas = ['# SAKAR TAYFA', '', f'*{sira} kitap: {ad}*', '', '## İçindekiler', '']
    govde = []
    for f in sorted(glob.glob(f'{KOK}/metin/kitap-{no}/bolum-*.md')):
        h, b = open(f, encoding='utf-8').read().split('\n', 1)
        b = re.sub(r'^> Okuma notu.*\n', '', b, flags=re.M).strip()
        b = re.sub(r'^⁂\s*', '', b)
        bas.append(h[2:] + '  ')
        govde.append(f'\n\n---\n\n## {h[2:]}\n\n{b}')
        print(no, h[2:], len(b.split()))
    open(f'{KOK}/kitap/sakar-tayfa-{no}-{dosya}.md', 'w', encoding='utf-8').write('\n'.join(bas) + ''.join(govde) + '\n')
