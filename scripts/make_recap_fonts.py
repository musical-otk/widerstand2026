# 정산판 부분 글꼴 만들기 — recap/fonts/*.woff2 (전부 SIL OFL, 라이선스 원문 OFL-*.txt 를 같이 둔다)
#
#   python scripts/make_recap_fonts.py
#
# 원본 TTF 는 Google Fonts 저장소(github.com/google/fonts, ofl/)에서 받아 _recap_design/fonts_src/ 에 둔다(커밋 안 함).
# 없으면 이 스크립트가 받는다. 정산판에 쓰는 글자만 남긴다 — 배우가 바뀌면 recap.html 의 ROLES 를 고치고 다시 돌린 뒤
# node scripts/bake_recap.mjs 로 다시 굽는다.
#
# canvas 는 font-variant-numeric 을 못 쓰므로 숫자는 글꼴 기본 모양으로 그려진다.
#   EB Garamond 기본 = 대문자 높이 숫자(시안의 lining-nums 와 같음), Cormorant Garamond 기본 = 옛 숫자(시안 기간·크레딧과 같음).
#   그래서 lnum/onum 기능은 빼고 기본 숫자만 남긴다.
import os, sys, urllib.request
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib import instancer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_recap_design', 'fonts_src')
OUT = os.path.join(ROOT, 'recap', 'fonts')
GF = 'https://raw.githubusercontent.com/google/fonts/main/ofl/'

# 배역·배우 (recap.html ROLES 와 같게)
KO = '매그너스 볼커 아벨 루터 프레드릭 칼 하겐 악스만 재스퍼 뮐러 라인하르트 클레어 ' \
     '최석진 한상훈 황순종 박정원 이한솔 강병훈 김도현 김방언 김준식 조모세 김지웅 황건우 김태환 최기정 김도민 김보현 이형훈 고철순'
ASCII = ''.join(chr(c) for c in range(0x20, 0x7f))
LATIN = ASCII + 'üÜéèêàâçôîï—–…·’‘“”'

FONTS = [
    # (출력 이름, 원본, 굵기(가변 글꼴만), 글자, OFL 폴더)
    ('GowunBatang-Regular',     'gowunbatang/GowunBatang-Regular.ttf',            None, KO + '선택의 검을 들어 회·' + ASCII, 'gowunbatang'),
    ('GowunBatang-Bold',        'gowunbatang/GowunBatang-Bold.ttf',               None, KO + ASCII, 'gowunbatang'),
    ('EBGaramond-Medium',       'ebgaramond/EBGaramond[wght].ttf',                500,  LATIN, 'ebgaramond'),
    ('CormorantGaramond-Medium','cormorantgaramond/CormorantGaramond[wght].ttf',  500,  LATIN, 'cormorantgaramond'),
    ('CormorantGaramond-MediumItalic', 'cormorantgaramond/CormorantGaramond-Italic[wght].ttf', 500, LATIN, 'cormorantgaramond'),
    ('CormorantSC-SemiBold',    'cormorantsc/CormorantSC-SemiBold.ttf',           None, LATIN, 'cormorantsc'),
    ('PinyonScript-Regular',    'pinyonscript/PinyonScript-Regular.ttf',          None, LATIN, 'pinyonscript'),
]


def fetch(rel, dest):
    if os.path.exists(dest):
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    url = GF + rel.replace('[', '%5B').replace(']', '%5D')
    print('받는 중', url)
    urllib.request.urlretrieve(url, dest)



def main():
    os.makedirs(OUT, exist_ok=True)
    for name, rel, wght, text, ofl in FONTS:
        src = os.path.join(SRC, os.path.basename(rel))
        fetch(rel, src)
        lic = os.path.join(SRC, f'OFL-{ofl}.txt')
        fetch(ofl + '/OFL.txt', lic)
        f = TTFont(src)
        if wght is not None and 'fvar' in f:
            f = instancer.instantiateVariableFont(f, {'wght': wght}, updateFontNames=False)
        opts = subset.Options()
        opts.flavor = 'woff2'
        opts.layout_features = ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk']
        opts.name_IDs = ['*']
        opts.notdef_outline = True
        s = subset.Subsetter(opts)
        s.populate(text=text)
        s.subset(f)
        out = os.path.join(OUT, name + '.woff2')
        f.flavor = 'woff2'
        f.save(out)
        with open(lic, 'rb') as a, open(os.path.join(OUT, f'OFL-{ofl}.txt'), 'wb') as b:
            b.write(a.read())
        print(name, os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    main()
