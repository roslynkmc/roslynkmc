#!/usr/bin/env python3
"""로즐린한인교회 인스타(@roslynkmc) 이미지 생성기 v2 (HTML -> headless Chrome -> JPEG).

디자인 기준 (2026-12-01 확정 방향, v1 은 build_v1.py)
- 로즐린 스타일: 교회 게시판 4종·초대권과 같은 크림 #F5EFE4 / 잉크 네이비 #1E2244 / 골드 #A9742E·#C9A25D,
  얇은 금색 테두리, 네 갈래 별, Noto Serif KR 제목 + Cormorant Garamond 영문 이탤릭, 콘서트는 초대권의 밤하늘 그라데이션.
- 요셉 님 스타일: 아주 큰 제목·숫자, 넉넉한 여백, 짧은 카피, 유머 한 줄, 이모지 금지.
사용: python3 build.py [함수 ...]  결과: template/out/<ID>.jpg
"""
import os, subprocess, pathlib, shutil
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "out"; HTML = ROOT / "html"; SRC = ROOT / "src"
OUT.mkdir(exist_ok=True); HTML.mkdir(exist_ok=True)
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium") \
    or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CREAM, INK, GOLD, GOLD2, MUTE, BODY = "#F5EFE4", "#1E2244", "#A9742E", "#C9A25D", "#4A4E75", "#2B2F55"
NIGHT = "linear-gradient(180deg,#262B57 0%,#3B3D72 45%,#5E5988 80%,#746A96 100%)"
LIGHT = "#F6ECDD"; PALEGOLD = "#F2D9A6"
HANDLE, SITE = "@roslynkmc", "roslynkmc.com"

HEAD = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Noto+Serif+KR:wght@500;700;900&family=Noto+Sans+KR:wght@400;500;700&display=block" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{background:%(bg)s;color:#1E2244;font-family:'Noto Sans KR',sans-serif;position:relative;word-break:keep-all}
.en{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums}
.kr{font-family:'Noto Serif KR',serif}
.abs{position:absolute}
.cap{font-family:'Cormorant Garamond',serif;font-weight:600;letter-spacing:.18em;font-variant-numeric:lining-nums}
.photo{position:absolute;background-size:cover;background-position:center}
.note{position:absolute;border-radius:40px;padding:18px 32px;font-family:'Noto Serif KR',serif;font-weight:700;box-shadow:0 10px 30px rgba(30,34,68,.15)}
</style></head><body>"""


def star(size=60, color=GOLD2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 0 C53 38 62 47 100 50 '
            f'C62 53 53 62 50 100 C47 62 38 53 0 50 C38 47 47 38 50 0Z" fill="{color}"/></svg>')


def eyebrow(text, color=GOLD, line=GOLD2, size=28, center=False):
    j = "center" if center else "flex-start"
    return (f'<div style="display:flex;align-items:center;justify-content:{j};gap:22px;color:{color}" class="cap">'
            f'<span style="width:70px;height:2px;background:{line}"></span><span style="font-size:{size}px">{text}</span>'
            + (f'<span style="width:70px;height:2px;background:{line}"></span>' if center else "") + '</div>')


def frame(dark=False, inset=40):
    c = "rgba(242,217,166,.55)" if dark else "rgba(169,116,46,.5)"
    return f'<div class="abs" style="inset:{inset}px;border:2px solid {c};pointer-events:none"></div>'


def header(dark=False, page=None):
    ink = LIGHT if dark else INK; sub = PALEGOLD if dark else MUTE
    p = f'<div class="abs en" style="right:90px;top:92px;font-size:30px;font-weight:600;letter-spacing:.12em;color:{PALEGOLD if dark else GOLD}">{page}</div>' if page else ""
    return (f'<div class="abs" style="left:90px;top:84px;display:flex;align-items:center;gap:16px">{star(34, PALEGOLD if dark else GOLD2)}'
            f'<div><div class="kr" style="font-size:26px;font-weight:700;color:{ink};line-height:1.15">로즐린한인교회</div>'
            f'<div class="en" style="font-size:21px;font-weight:600;letter-spacing:.05em;color:{sub}">Roslyn Korean Methodist Church</div></div></div>{p}')


def footer(dark=False):
    c = PALEGOLD if dark else MUTE
    return (f'<div class="abs" style="left:90px;right:90px;bottom:80px;display:flex;justify-content:space-between;'
            f'font-size:24px;font-weight:500;letter-spacing:.04em;color:{c}"><span>{SITE}</span><span>{HANDLE}</span></div>')


def photo(img, x, y, w, h, pos="center"):
    return f'<div class="photo" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({(SRC / img).as_uri()});background-position:{pos}"></div>'


def render(name, body, w=1080, h=1350, bg=CREAM):
    html = HEAD % {"w": w, "h": h, "bg": bg} + body + "</body></html>"
    hp = HTML / f"{name}.html"; hp.write_text(html, encoding="utf-8")
    png = HTML / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={w},{h + 200}", "--force-device-scale-factor=1",
                    "--virtual-time-budget=10000", f"--screenshot={png}", hp.as_uri()],
                   check=True, capture_output=True)
    im = Image.open(png).convert("RGB").crop((0, 0, w, h))
    im.save(OUT / f"{name}.jpg", "JPEG", quality=92, optimize=True)
    print("ok", name, im.size)


def card(name, inner, dark=False, page=None, bg_extra="", w=1080, h=1350):
    bg = INK if dark else CREAM
    render(name, f'{bg_extra}{frame(dark)}{header(dark, page)}{inner}{footer(dark)}', w=w, h=h, bg=bg)


# =====================================================================
# 시작 주간: 기본 정보 시리즈
# =====================================================================

def worship():
    """2026-12-01-1 카루셀 4장: 예배 안내 (저장용)."""
    pid = "2026-12-01-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:250px">{eyebrow('WORSHIP · 예배 안내')}</div>
<div class="abs en" style="left:78px;top:300px;font-size:330px;font-weight:700;line-height:1;color:{INK};letter-spacing:-6px">11:00</div>
<div class="abs kr" style="left:90px;top:660px;font-size:84px;font-weight:900;line-height:1.25;color:{INK}">주일 낮 예배</div>
<div class="abs en" style="left:94px;top:775px;font-size:48px;font-style:italic;color:{GOLD}">Sunday Worship, every Sunday</div>
<div class="abs" style="left:90px;right:90px;top:900px;height:2px;background:rgba(169,116,46,.35)"></div>
<div class="abs" style="left:90px;top:940px;font-size:34px;line-height:1.75;color:{BODY}">새벽 · 금요 예배와 다음 세대 예배까지<br>넘겨서 한 번에 보세요.</div>
<div class="abs" style="right:96px;top:250px">{star(70)}</div>
""", page="01 / 04")

    def row(t, ampm, ko, en, sub=""):
        s = f'<span style="font-size:28px;color:{MUTE};font-weight:500;margin-left:12px">{sub}</span>' if sub else ""
        return f"""<div style="display:flex;align-items:baseline;padding:30px 0;border-bottom:2px solid rgba(30,34,68,.12)">
<div class="en" style="width:330px;font-size:96px;font-weight:700;line-height:.9;color:{GOLD}">{t}<span style="font-size:34px;letter-spacing:.08em;margin-left:8px">{ampm}</span></div>
<div><div class="kr" style="font-size:44px;font-weight:700;color:{INK}">{ko}{s}</div><div class="en" style="font-size:32px;font-style:italic;color:{MUTE};margin-top:4px">{en}</div></div></div>"""

    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('SUNDAY · 주일')}</div>
<div class="abs kr" style="left:88px;top:280px;font-size:76px;font-weight:900;color:{INK}">주일에는</div>
<div class="abs" style="left:90px;right:90px;top:400px;border-top:3px solid {GOLD2}">
{row('11:00', 'AM', '주일 낮 예배', 'Sunday Worship')}
{row('11:00', 'AM', '중고등부 · 어린이부', 'Youth &amp; Children', 'Pre–5th')}
{row('1:00', 'PM', '대학청년부', 'Young Adults')}
{row('1:00', 'PM', '한국학교', 'Korean School')}
</div>
""", page="02 / 04")

    card(f"{pid}-3", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('WEEKDAYS · 주중')}</div>
<div class="abs kr" style="left:88px;top:280px;font-size:76px;font-weight:900;color:{INK}">주중에는</div>
<div class="abs" style="left:90px;right:90px;top:400px;border-top:3px solid {GOLD2}">
{row('5:45', 'AM', '새벽예배', 'Early Morning Prayer', '월–금')}
{row('8:45', 'PM', '금요 찬양예배', 'Friday Praise &amp; Prayer')}
</div>
<div class="note" style="right:96px;top:800px;font-size:30px;background:{INK};color:{LIGHT};transform:rotate(-2deg)">새벽 5:45, 진짜 새벽 맞습니다</div>
<div class="abs" style="left:90px;right:90px;top:870px;padding:40px 44px;background:rgba(255,255,255,.55);border:2px solid rgba(169,116,46,.3)">
<div class="kr" style="font-size:38px;font-weight:700;line-height:1.5;color:{INK}">“내 영광아 깰지어다 …<br>내가 새벽을 깨우리로다”</div>
<div style="font-size:26px;color:{GOLD};margin-top:12px;letter-spacing:.04em">시편 57:8</div>
<div style="font-size:28px;color:{BODY};margin-top:18px">금요일 밤엔 찬양과 기도로 한 주를 마무리합니다.</div></div>
""", page="03 / 04")

    card(f"{pid}-4", f"""
<div class="abs" style="left:0;right:0;top:300px;text-align:center">{star(80)}</div>
<div class="abs kr" style="left:60px;right:60px;top:430px;text-align:center;font-size:84px;font-weight:900;line-height:1.35;color:{LIGHT}">저장해 두면<br>주일 아침이 편합니다</div>
<div class="abs en" style="left:60px;right:60px;top:660px;text-align:center;font-size:46px;font-style:italic;color:{PALEGOLD}">Save this for Sunday morning.</div>
<div class="abs" style="left:150px;right:150px;top:800px;border-top:2px solid rgba(242,217,166,.4);padding-top:44px;text-align:center;font-size:34px;line-height:1.8;color:{LIGHT}">
주일예배는 교회 유튜브에서도 함께합니다.<br><span class="en" style="font-size:34px;color:{PALEGOLD}">youtube.com/@roslynkoreanmethodistchurch</span></div>
""", dark=True, page="04 / 04")


def about():
    """2026-12-01-2 카루셀 4장: 교회 소개."""
    pid = "2026-12-01-2"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:250px">{eyebrow('SINCE 1997 · 교회 소개')}</div>
<div class="abs en" style="left:76px;top:290px;font-size:340px;font-weight:700;line-height:1;color:{INK};letter-spacing:-4px">1997</div>
<div class="abs kr" style="left:90px;top:660px;font-size:66px;font-weight:900;line-height:1.4;color:{INK}">롱아일랜드 로즐린하이츠,<br>그 자리에서 예배해 온 교회</div>
<div class="abs" style="left:90px;top:910px;font-size:34px;line-height:1.75;color:{BODY}">기독교대한감리회 미주연회<br>담임목사 김사무엘</div>
<div class="abs" style="right:96px;top:250px">{star(70)}</div>
""", page="01 / 04")

    item = lambda n, ko, en: f"""<div style="display:flex;gap:34px;align-items:baseline;padding:30px 0;border-bottom:2px solid rgba(30,34,68,.12)">
<div class="en" style="font-size:72px;font-weight:700;color:{GOLD};width:60px;line-height:1">{n}</div>
<div><div class="kr" style="font-size:46px;font-weight:700;color:{INK};line-height:1.35">{ko}</div><div class="en" style="font-size:32px;font-style:italic;color:{MUTE};margin-top:4px">{en}</div></div></div>"""
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('OUR CHURCH · 우리가 꿈꾸는 교회')}</div>
<div class="abs" style="left:90px;right:90px;top:300px;border-top:3px solid {GOLD2}">
{item('1', '말씀에 충실한 교회', 'Faithful to the Word')}
{item('2', '성령의 임재와 역사가 있는 예배', 'Worship filled with the Spirit')}
{item('3', '열방을 향한 복음 증거', 'Good news to the nations')}
{item('4', '사랑과 섬김이 있는 성도의 생활', 'A life of love and service')}
</div>
""", page="02 / 04")

    v = lambda ko, en, d: f"""<div style="padding:34px 40px;background:rgba(255,255,255,.55);border:2px solid rgba(169,116,46,.3)">
<div class="kr" style="font-size:58px;font-weight:900;color:{INK}">{ko}</div><div class="en" style="font-size:28px;font-weight:600;letter-spacing:.14em;color:{GOLD};margin-top:2px">{en}</div>
<div style="font-size:28px;line-height:1.6;color:{BODY};margin-top:16px">{d}</div></div>"""
    card(f"{pid}-3", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('VISION · 비전')}</div>
<div class="abs kr" style="left:88px;top:280px;font-size:64px;font-weight:900;color:{INK}">네 단어로 말하면</div>
<div class="abs" style="left:90px;right:90px;top:420px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
{v('영혼 구원', 'SALVATION', '복음을 증거하여<br>영혼을 구원하고')}
{v('양육', 'DISCIPLESHIP', '말씀과 기도로<br>제자를 세우고')}
{v('나눔', 'SHARING', '생명과 사랑을<br>나누며')}
{v('변화', 'TRANSFORMATION', '세상을 변화시키는<br>교회가 됩니다')}
</div>
""", page="03 / 04")

    card(f"{pid}-4", f"""
{photo('church-snow.jpg', 40, 40, 1000, 640, '40% 55%')}
<div class="abs" style="left:40px;right:40px;top:560px;height:120px;background:linear-gradient(180deg,rgba(245,239,228,0),{CREAM})"></div>
<div class="abs" style="left:90px;top:720px">{eyebrow('MISSION · 사명')}</div>
<div class="abs kr" style="left:88px;top:780px;right:90px;font-size:58px;font-weight:900;line-height:1.4;color:{INK}">세상을 향한<br>하나님의 축복의 통로</div>
<div class="abs" style="left:90px;right:90px;top:970px;font-size:31px;line-height:1.75;color:{BODY}">예수 그리스도와의 만남과 동행 속에서<br>하나님의 나라를 세워 가는 선교적 신앙공동체입니다.</div>
""", page="04 / 04")


def welcome():
    """2026-12-01-3 카루셀 3장: 환영합니다 + 오시는 길 (계정 대표 게시물, 고정 추천)."""
    pid = "2026-12-01-3"
    render(f"{pid}-1", f"""
{photo('church-snow.jpg', 0, 0, 1080, 1350, '36% 50%')}
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(30,34,68,.94) 0%,rgba(30,34,68,.84) 46%,rgba(30,34,68,.15) 70%,rgba(30,34,68,.7) 100%)"></div>
{frame(True)}{header(True, '01 / 03')}
<div class="abs en" style="left:88px;top:250px;font-size:96px;font-style:italic;font-weight:500;color:{PALEGOLD};line-height:1">Welcome</div>
<div class="abs kr" style="left:84px;top:360px;font-size:150px;font-weight:900;line-height:1.15;color:{LIGHT}">환영합니다</div>
<div class="abs kr" style="left:90px;top:560px;font-size:44px;font-weight:700;color:{PALEGOLD}">로즐린한인교회가 인스타그램을 시작합니다</div>
<div class="note" style="left:90px;bottom:150px;font-size:29px;background:{CREAM};color:{INK};transform:rotate(-2deg)">108 Warner Ave, 눈 오면 이렇게 예쁜 교회</div>
{footer(True)}""", bg=INK)

    card(f"{pid}-2", f"""
{photo('church.jpg', 40, 40, 1000, 560, '50% 62%')}
<div class="abs" style="left:90px;top:650px">{eyebrow('VISIT US · 오시는 길')}</div>
<div class="abs en" style="left:86px;top:700px;font-size:96px;font-weight:700;line-height:1;color:{INK}">108 Warner Ave</div>
<div class="abs en" style="left:90px;top:810px;font-size:52px;font-weight:600;color:{MUTE}">Roslyn Heights, NY 11577</div>
<div class="abs" style="left:90px;right:90px;top:920px;border-top:2px solid rgba(169,116,46,.35);padding-top:34px;display:flex;gap:70px">
<div><div class="cap" style="font-size:24px;color:{GOLD}">CALL</div><div class="en" style="font-size:46px;font-weight:700;color:{INK};margin-top:4px">(516) 317-3166</div></div>
<div><div class="cap" style="font-size:24px;color:{GOLD}">WEB</div><div class="en" style="font-size:46px;font-weight:700;color:{INK};margin-top:4px">roslynkmc.com</div></div></div>
""", page="02 / 03")

    card(f"{pid}-3", f"""
<div class="abs" style="left:0;right:0;top:250px;text-align:center">{star(80)}</div>
<div class="abs kr" style="left:60px;right:60px;top:380px;text-align:center;font-size:92px;font-weight:900;line-height:1.3;color:{INK}">처음 오셔도<br>괜찮습니다</div>
<div class="abs en" style="left:60px;right:60px;top:620px;text-align:center;font-size:46px;font-style:italic;color:{GOLD}">Everyone is welcome.</div>
<div class="abs kr" style="left:110px;right:110px;top:760px;text-align:center;font-size:34px;line-height:1.75;color:{BODY}">“사랑하는 자들아 하나님이 이같이 우리를 사랑하셨은즉<br>우리도 서로 사랑하는 것이 마땅하도다”</div>
<div class="abs" style="left:0;right:0;top:920px;text-align:center;font-size:28px;letter-spacing:.06em;color:{GOLD}">요한일서 4:11</div>
<div class="abs kr" style="left:0;right:0;top:1040px;text-align:center;font-size:34px;font-weight:700;color:{INK}">팔로우해 두시면 교회 소식이 먼저 찾아갑니다</div>
""", page="03 / 03")


def verse():
    """2026-12-04-1 단일: 2026 표어 말씀 카드."""
    pid = "2026-12-04-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('2026 · 교회 표어', center=True)}</div>
<div class="abs" style="left:0;right:0;top:360px;text-align:center">{star(90)}</div>
<div class="abs kr" style="left:50px;right:50px;top:490px;text-align:center;font-size:118px;font-weight:900;line-height:1.25;color:{INK}">빛의 자녀들처럼<br>행하라</div>
<div class="abs en" style="left:50px;right:50px;top:800px;text-align:center;font-size:60px;font-style:italic;color:{GOLD}">Live as children of light</div>
<div class="abs" style="left:539px;top:900px;width:2px;height:70px;background:rgba(169,116,46,.6)"></div>
<div class="abs kr" style="left:100px;right:100px;top:1000px;text-align:center;font-size:32px;line-height:1.7;color:{BODY}">너희가 전에는 어둠이더니 이제는 주 안에서 빛이라<br>빛의 자녀들처럼 행하라 <span style="color:{GOLD};font-family:'Noto Sans KR';font-size:28px">· 에베소서 5:8</span></div>
""")


def choir():
    """2026-12-03-1 카루셀 2장: 글로리아 찬양대 소개."""
    pid = "2026-12-03-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:250px">{eyebrow('ROSLYN GLORIA CHOIR')}</div>
<div class="abs en" style="left:80px;top:300px;font-size:220px;font-weight:700;font-style:italic;line-height:1;color:{INK}">Gloria</div>
<div class="abs kr" style="left:90px;top:560px;font-size:80px;font-weight:900;line-height:1.3;color:{INK}">글로리아 찬양대</div>
<div class="abs kr" style="left:90px;top:680px;font-size:44px;font-weight:700;color:{GOLD}">‘하나님께 영광’이라는 이름으로</div>
<div class="abs" style="left:90px;right:90px;top:800px;font-size:34px;line-height:1.8;color:{BODY}">주일예배와 성탄절, 부활절, 추수감사절 같은<br>교회 절기마다 찬양으로 섬깁니다.</div>
<div class="note" style="left:90px;top:1010px;font-size:29px;background:{INK};color:{LIGHT};transform:rotate(-2deg)">12월엔 연습실 불이 좀 늦게 꺼집니다</div>
<div class="abs" style="right:96px;top:250px">{star(70)}</div>
""", page="01 / 02")

    part = lambda p, names: f"""<div style="display:flex;align-items:baseline;padding:24px 0;border-bottom:2px solid rgba(242,217,166,.22)">
<div class="cap" style="width:250px;font-size:30px;color:{PALEGOLD}">{p}</div><div class="en" style="font-size:44px;font-weight:600;color:{LIGHT};line-height:1.3">{names}</div></div>"""
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('MEMBERS · 함께하는 사람들', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs" style="left:90px;right:90px;top:300px;border-top:3px solid {GOLD2}">
{part('SOPRANO', 'Jane Kim · Jung H Lee · Gaeun Song')}
{part('ALTO', 'Katie Kim · Yeunae Kim')}
{part('TENOR', 'Hyungmin Kim · Sung Y Lee<br>Jonghyun Park')}
{part('BASS', 'Warren Hong')}
</div>
<div class="abs" style="left:90px;right:90px;top:930px;display:flex;gap:56px;color:{LIGHT}">
<div><div class="cap" style="font-size:22px;color:{PALEGOLD}">성가대장</div><div class="kr" style="font-size:38px;font-weight:700;margin-top:6px">김경숙</div></div>
<div><div class="cap" style="font-size:22px;color:{PALEGOLD}">음악감독</div><div class="kr" style="font-size:38px;font-weight:700;margin-top:6px">진요셉</div></div>
<div><div class="cap" style="font-size:22px;color:{PALEGOLD}">반주</div><div class="kr" style="font-size:38px;font-weight:700;margin-top:6px">양지혜</div></div></div>
<div class="abs kr" style="left:90px;top:1090px;font-size:30px;font-weight:700;color:{PALEGOLD}">12월 20일, 성탄 콘서트에서 만나요.</div>
""", dark=True, page="02 / 02")


def concert():
    """2026-12-02-1 카루셀 5장: 제5회 로즐린 크리스마스 콘서트 (초대권 톤: 밤하늘 그라데이션)."""
    pid = "2026-12-02-1"
    night = f'<div class="abs" style="inset:0;background:{NIGHT}"></div>'
    tk = f"""<div class="abs" style="left:90px;right:90px;bottom:150px;height:200px;display:flex;border:2px solid rgba(242,217,166,.7);background:rgba(22,25,56,.55)">
<div style="flex:1;padding:30px 40px;display:flex;flex-direction:column;justify-content:center">
<div class="cap" style="font-size:24px;color:{PALEGOLD}">ADMIT ALL · 전석 초대</div>
<div class="kr" style="font-size:40px;font-weight:700;color:{LIGHT};margin-top:10px">로즐린한인교회 본당</div></div>
<div style="width:300px;border-left:2px dashed rgba(242,217,166,.7);display:flex;flex-direction:column;align-items:center;justify-content:center;color:{LIGHT}">
<div class="en" style="font-size:96px;font-weight:700;line-height:.9">12.20</div><div class="cap" style="font-size:24px;margin-top:10px">SUN · 6:30 PM</div></div></div>"""
    render(f"{pid}-1", f"""{night}
{photo('hero.jpg', 0, 520, 1080, 830, '70% 70%')}
<div class="abs" style="left:0;right:0;top:500px;height:360px;background:linear-gradient(180deg,#3B3D72 0%,rgba(59,61,114,0) 100%)"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:480px;background:linear-gradient(0deg,rgba(22,25,56,.92),rgba(22,25,56,0))"></div>
{frame(True)}{header(True, '01 / 05')}
<div class="abs" style="left:90px;top:230px">{eyebrow('THE FIFTH ROSLYN CHRISTMAS CONCERT', color=PALEGOLD, line=PALEGOLD, size=24)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:124px;font-weight:900;line-height:1.15;color:{LIGHT}">낯선 땅,<br>거룩한 밤</div>
<div class="abs en" style="left:92px;top:590px;font-size:52px;font-style:italic;color:{PALEGOLD}">A Strange Land, A Holy Night</div>
{tk}
{footer(True)}""", bg=INK)

    feat = lambda n, ko, en, d: f"""<div style="display:flex;gap:34px;padding:30px 0;border-bottom:2px solid rgba(30,34,68,.12)">
<div class="en" style="font-size:80px;font-weight:700;color:{GOLD};line-height:1;width:60px">{n}</div>
<div><div class="kr" style="font-size:50px;font-weight:900;color:{INK}">{ko} <span class="en" style="font-size:36px;font-style:italic;font-weight:500;color:{MUTE}">{en}</span></div>
<div style="font-size:30px;color:{BODY};margin-top:10px;line-height:1.6">{d}</div></div></div>"""
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow("WHAT'S ON · 이런 밤입니다")}</div>
<div class="abs kr" style="left:88px;top:280px;font-size:66px;font-weight:900;line-height:1.3;color:{INK}">합창, 오페라 싱어,<br>그리고 연극 한 편</div>
<div class="abs" style="left:90px;right:90px;top:480px;border-top:3px solid {GOLD2}">
{feat('1', '합창', 'Choir', '로즐린 글로리아 찬양대가 성탄의 노래로 문을 엽니다.')}
{feat('2', '아리아', 'Opera Singers', '소프라노와 테너 솔리스트가 아리아와 성가를 부릅니다.')}
{feat('3', '연극', 'Theatre', '배우의 나레이션이 16곡을 하나의 이야기로 잇습니다.')}
</div>
<div class="note" style="right:96px;top:1080px;font-size:28px;background:{INK};color:{LIGHT};transform:rotate(-2deg)">80분, 인터미션 없이 쭉 갑니다</div>
""", page="02 / 05")

    card(f"{pid}-3", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('THE STORY · 이야기', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:300px;right:90px;font-size:68px;font-weight:900;line-height:1.45;color:{LIGHT}">바다를 건너<br>낯선 땅에 온<br>우리의 외로움에서</div>
<div class="abs kr" style="left:86px;top:670px;right:90px;font-size:68px;font-weight:900;line-height:1.45;color:{PALEGOLD}">이웃의 사랑을 지나<br>임마누엘까지.</div>
<div class="abs" style="left:90px;top:960px;font-size:32px;line-height:1.7;color:{LIGHT};opacity:.88">이민자의 성탄을 노래하는 16곡의 이야기<br><span class="en" style="font-size:38px;font-style:italic;color:{PALEGOLD}">A Christmas story for everyone far from home.</span></div>
<div class="abs" style="right:96px;top:300px">{star(90, PALEGOLD)}</div>
""", dark=True, page="03 / 05", bg_extra=night)

    card(f"{pid}-4", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('CAST · 함께하는 사람들')}</div>
<div class="abs" style="left:90px;right:90px;top:300px;color:{INK}">
<div class="kr" style="font-size:56px;font-weight:900">로즐린 글로리아 찬양대</div><div class="en" style="font-size:36px;font-style:italic;color:{MUTE}">Roslyn Gloria Choir</div>
<div class="kr" style="font-size:56px;font-weight:900;margin-top:34px">앙상블 메누하</div><div class="en" style="font-size:36px;font-style:italic;color:{MUTE}">Ensemble Menuha</div>
<div style="margin-top:46px;border-top:3px solid {GOLD2};padding-top:30px;font-size:38px;line-height:2;color:{BODY}">
<b style="color:{INK}">소프라노</b> 송가은 · 윤리나 · 성주희<br><b style="color:{INK}">테너</b> 박종현<br>
<b style="color:{INK}">피아노</b> 양지혜 &nbsp; <b style="color:{INK}">바이올린</b> 진찬희 &nbsp; <b style="color:{INK}">첼로</b> 진은애<br>
<b style="color:{INK}">배우</b> 김신실 &nbsp; <b style="color:{INK}">연출</b> 박문수 &nbsp; <b style="color:{INK}">음악감독</b> 진요셉</div>
<div style="margin-top:34px;border-top:2px solid rgba(169,116,46,.35);padding-top:26px;font-size:32px;color:{BODY}"><b style="color:{INK}">기도 · 축도</b> 김사무엘 담임목사</div></div>
""", page="04 / 05")

    card(f"{pid}-5", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('SAVE &amp; SEND', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:80px;font-weight:900;line-height:1.3;color:{LIGHT}">저장해 두고,<br>같이 올 사람에게<br>보내 주세요.</div>
<div class="abs" style="left:90px;right:90px;top:640px;border-top:2px solid rgba(242,217,166,.4);padding-top:30px;font-size:34px;line-height:2;color:{LIGHT}">
<b style="color:{PALEGOLD}">일시</b> &nbsp;12월 20일 주일 오후 6:30<br>
<b style="color:{PALEGOLD}">장소</b> &nbsp;로즐린한인교회 본당 · 108 Warner Ave<br>
<b style="color:{PALEGOLD}">입장</b> &nbsp;전석 초대 · 누구나 환영<br>
<b style="color:{PALEGOLD}">그리고</b> &nbsp;공연 후 아래층에서 다과<br>
<b style="color:{PALEGOLD}">못 오시면</b> &nbsp;교회 유튜브로 함께해요</div>
<div class="note" style="right:96px;top:1100px;font-size:28px;background:{CREAM};color:{INK};transform:rotate(2deg)">추운 날엔 다과가 더 맛있습니다</div>
""", dark=True, page="05 / 05", bg_extra=night)


def story_sunday():
    """2026-12-06-S1 스토리: 주일 예배 초대 (9:16)."""
    render("2026-12-06-S1", f"""
{photo('church-snow.jpg', 0, 0, 1080, 1920, '36% 50%')}
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(30,34,68,.95) 0%,rgba(30,34,68,.8) 45%,rgba(30,34,68,.3) 70%,rgba(30,34,68,.9) 100%)"></div>
{frame(True)}
<div class="abs" style="left:90px;top:150px;display:flex;align-items:center;gap:16px">{star(40, PALEGOLD)}<div class="kr" style="font-size:32px;font-weight:700;color:{LIGHT}">로즐린한인교회</div></div>
<div class="abs" style="left:90px;top:330px">{eyebrow('SUNDAY · 주일 예배', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:74px;top:380px;font-size:330px;font-weight:700;line-height:1;color:{LIGHT};letter-spacing:-6px">11:00</div>
<div class="abs kr" style="left:90px;top:760px;font-size:96px;font-weight:900;line-height:1.3;color:{LIGHT}">오늘, 예배로<br>초대합니다</div>
<div class="abs" style="left:90px;bottom:220px;font-size:36px;line-height:1.7;color:{LIGHT}">108 Warner Ave, Roslyn Heights<br><span style="color:{PALEGOLD}">처음 오셔도 괜찮습니다. 누구나 환영합니다.</span></div>
<div class="abs" style="left:90px;right:90px;bottom:120px;display:flex;justify-content:space-between;font-size:26px;color:{PALEGOLD}"><span>{SITE}</span><span>{HANDLE}</span></div>
""", w=1080, h=1920, bg=INK)


def launch():
    worship(); about(); welcome(); verse(); choir(); concert(); story_sunday()


if __name__ == "__main__":
    import sys
    for fn in (sys.argv[1:] or ["launch"]):
        globals()[fn]()
