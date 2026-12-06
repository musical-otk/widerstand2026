# 정산판 v2(EID ARCHIVE CARD) 부분 글꼴 만들기 — recap2/fonts/*.woff2 와 라이선스 원문
#
#   python scripts/make_recap2_fonts.py
#
# 원본 TTF 는 Google Fonts 저장소(github.com/google/fonts)에서 받아 _recap_design/fonts_src/ 에 둔다(커밋 안 함).
# 없으면 이 스크립트가 받는다. v2 에 쓰는 글자만 남긴다 — 배우가 바뀌면 _recap2_bake.html 의 ROLES 와 아래 KO 를
# 고치고 다시 돌린 뒤 node scripts/bake_recap2.mjs 로 다시 굽는다.
#
#   Courier Prime (SIL OFL)   — 제목·영문 배역·라벨·숫자·도장. 정산판(recap2.html)은 Bold 만 받는다(숫자·도장 숫자·MOST SEEN 횟수)
#   Gowun Batang  (SIL OFL)   — 한글 배역·배우·부제(공연 기간 포함, 굽기)·MOST SEEN 이름(정산판)
#   Special Elite (Apache 2.0)— 오른쪽 위 TITLE/NUMBER 칸 글자만(굽기 전용). 도장(kind d)은 Courier Prime 이라 안 쓴다
import os
import urllib.request
from fontTools.ttLib import TTFont
from fontTools import subset

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_recap_design', 'fonts_src')
OUT = os.path.join(ROOT, 'recap2', 'fonts')
GF = 'https://raw.githubusercontent.com/google/fonts/main/'

# 배역·배우 (_recap2_bake.html ROLES 와 같게) + 라벨
KO = '매그너스 볼커 아벨 루터 프레드릭 칼 하겐 악스만 재스퍼 뮐러 라인하르트 클레어 ' \
     '최석진 한상훈 황순종 박정원 이한솔 강병훈 김도현 김방언 김준식 조모세 김지웅 황건우 김태환 최기정 김도민 김보현 이형훈 고철순 ' \
     '대출 횟수 좌석'
ASCII = ''.join(chr(c) for c in range(0x20, 0x7f))
LATIN = ASCII + 'üÜöÖäÄß·—–’'

FONTS = [
    # (출력 이름, 원본 경로(저장소 안), 글자, 라이선스 경로, 라이선스 파일 이름)
    ('CourierPrime-Regular', 'ofl/courierprime/CourierPrime-Regular.ttf', LATIN, 'ofl/courierprime/OFL.txt', 'OFL-courierprime.txt'),
    ('CourierPrime-Bold',    'ofl/courierprime/CourierPrime-Bold.ttf',    LATIN, 'ofl/courierprime/OFL.txt', 'OFL-courierprime.txt'),
    ('GowunBatang-Regular',  'ofl/gowunbatang/GowunBatang-Regular.ttf',   KO + ASCII + '·', 'ofl/gowunbatang/OFL.txt', 'OFL-gowunbatang.txt'),
    ('SpecialElite-Regular', 'apache/specialelite/SpecialElite-Regular.ttf', 'WIDERSTAND0123456789.F', 'apache/specialelite/LICENSE.txt', 'LICENSE-specialelite.txt'),
]


def fetch(rel, dest):
    if os.path.exists(dest):
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    url = GF + rel
    print('받는 중', url)
    urllib.request.urlretrieve(url, dest)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, rel, text, lic_rel, lic_name in FONTS:
        src = os.path.join(SRC, os.path.basename(rel))
        fetch(rel, src)
        lic = os.path.join(SRC, lic_name)
        fetch(lic_rel, lic)
        f = TTFont(src)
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
        with open(lic, 'rb') as a, open(os.path.join(OUT, lic_name), 'wb') as b:
            b.write(a.read())
        print(name, os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    main()
