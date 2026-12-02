#!/usr/bin/env python3
"""로즐린한인교회 인스타(@roslyn_kmc) 이미지 생성기 (HTML -> headless Chrome -> JPEG).

메누하 ig-media/template/build.py 와 같은 구조. 색과 글꼴은 roslynkmc.com(style.css) 기준.
사용: python3 build.py [함수 이름 ...]   (예: python3 build.py w1)
결과: template/out/<ID>.jpg
"""
import os, subprocess, pathlib, shutil
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "out"; HTML = ROOT / "html"; SRC = ROOT / "src"
OUT.mkdir(exist_ok=True); HTML.mkdir(exist_ok=True)
CHROME = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium") \
    or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# 웹사이트와 같은 색
DUSK, NIGHT, GLOW, BERRY, CREAM, INK, MUTE, GOLD = "#262A48", "#16182A", "#F2B98A", "#A92E2B", "#F7F4F0", "#22243A", "#5D6078", "#F0C478"

HEAD = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Noto+Serif+KR:wght@500;700;900&family=Noto+Sans+KR:wght@400;500;700;900&display=block" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{background:%(bg)s;color:#22243A;font-family:'Noto Sans KR',sans-serif;position:relative;word-break:keep-all}
.en{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums}
.kr{font-family:'Noto Serif KR',serif}
.abs{position:absolute}
.photo{position:absolute;background-size:cover;background-position:center}
.shade{position:absolute;inset:0}
.ticket{background:#A92E2B;color:#F7F4F0;border-radius:22px;position:relative;display:flex;align-items:stretch}
.ticket .stub{border-left:4px dashed rgba(247,244,240,.7)}
.ticket:before,.ticket:after{content:"";position:absolute;width:44px;height:44px;border-radius:50%%;background:%(bg)s;right:278px}
.ticket:before{top:-22px}.ticket:after{bottom:-22px}
.note{position:absolute;background:#F7F4F0;color:#262A48;border-radius:40px;padding:20px 34px;font-weight:700;font-family:'Noto Serif KR',serif;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.foot{position:absolute;left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;font-size:26px;font-weight:500;letter-spacing:1px}
.label{font-size:28px;font-weight:700;letter-spacing:6px}
</style></head><body>"""


def mark(size=64, fg=GOLD, bg=None):
    """웹사이트 파비콘과 같은 교회 마크 (십자가 + 지붕 + 문)."""
    rect = f'<rect width="32" height="32" rx="7" fill="{bg}"/>' if bg else ""
    door = bg or "transparent"
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 32 32">{rect}<g fill="{fg}">'
            '<rect x="14.6" y="3" width="2.8" height="7"/><rect x="12.5" y="5" width="7" height="2.2"/>'
            '<path d="M16 10l8 7H8z"/><rect x="10" y="17" width="12" height="10"/></g>'
            f'<rect x="14" y="20" width="4" height="7" rx="2" fill="{door if bg else DUSK}"/></svg>')


def logo(x=80, y=64, color=CREAM, mk=GOLD):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;display:flex;align-items:center;gap:16px;color:{color}">'
            f'{mark(56, mk, None)}<div><div class="kr" style="font-size:30px;font-weight:700;line-height:1.1">로즐린한인교회</div>'
            f'<div class="en" style="font-size:22px;font-weight:600;letter-spacing:1px;opacity:.85">Roslyn Korean Methodist Church</div></div></div>')


def foot(color=CREAM):
    return f'<div class="foot" style="color:{color}"><span>roslynkmc.com</span><span>@roslyn_kmc</span></div>'


def photo(img, x, y, w, h, pos="center", radius=0):
    return f'<div class="photo" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{radius}px;background-image:url({(SRC / img).as_uri()});background-position:{pos}"></div>'


def ticket(date, dow, label, venue, width=920, big=118):
    return f"""<div class="ticket" style="width:{width}px;height:240px">
<div style="flex:1;padding:34px 44px;display:flex;flex-direction:column;justify-content:center">
<div class="label" style="font-size:26px;opacity:.9">{label}</div>
<div class="kr" style="font-size:38px;font-weight:700;margin-top:14px;line-height:1.3">{venue}</div></div>
<div class="stub" style="width:300px;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div class="en" style="font-size:{big}px;font-weight:700;line-height:.9">{date}</div><div style="font-size:28px;font-weight:700;letter-spacing:5px;margin-top:10px">{dow}</div></div></div>"""


def render(name, body, w=1080, h=1350, bg=DUSK):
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


DARK_GRAD = "linear-gradient(180deg,rgba(22,24,42,.92) 0%,rgba(22,24,42,.35) 38%,rgba(22,24,42,.15) 55%,rgba(22,24,42,.92) 100%)"


# =====================================================================
# 2026-12 1주차 (계정 시작 주간)
# =====================================================================

def w1_intro():
    """2026-12-03-1 카루셀 4장: 인스타그램을 시작합니다."""
    pid = "2026-12-03-1"
    # 1 표지: 눈 덮인 교회 실사진
    render(f"{pid}-1", f"""
{photo('church-snow.jpg', 0, 0, 1080, 1350, '38% 50%')}
<div class="shade" style="background:linear-gradient(180deg,rgba(22,24,42,.95) 0%,rgba(22,24,42,.85) 50%,rgba(22,24,42,.2) 72%,rgba(22,24,42,.75) 100%)"></div>
{logo()}
<div class="abs" style="left:80px;top:220px;color:{GLOW}" ><span class="label">HELLO, INSTAGRAM</span></div>
<div class="abs kr" style="left:76px;top:280px;font-size:92px;font-weight:900;line-height:1.25;color:{CREAM}">로즐린한인교회가<br>인스타그램을<br>시작합니다</div>
<div class="abs en" style="left:82px;top:670px;font-size:48px;font-style:italic;color:{CREAM};opacity:.9">Welcome to Roslyn Korean Methodist Church</div>
<div class="note" style="left:80px;bottom:150px;font-size:30px;transform:rotate(-2deg)">108 Warner Ave의 빨간 벽돌 교회, 여기입니다</div>
{foot()}""")
    # 2 교회 소개
    render(f"{pid}-2", f"""
{logo(color=DUSK, mk=BERRY)}
<div class="abs" style="left:80px;top:210px;color:{BERRY}"><span class="label">ABOUT US · 교회 소개</span></div>
<div class="abs kr" style="left:76px;top:270px;font-size:74px;font-weight:900;line-height:1.3;color:{DUSK}">롱아일랜드에서<br>1997년부터</div>
<div class="abs" style="left:80px;top:500px;right:80px;font-size:34px;line-height:1.75;color:{INK}">
기독교대한감리회 미주연회 소속 교회로,<br>
예수 그리스도와의 만남과 동행 속에서<br>
세상을 향한 하나님의 축복의 통로가 되기를<br>
꿈꾸는 선교적 신앙공동체입니다.</div>
<div class="abs" style="left:80px;top:870px;right:80px;border-top:3px solid {GLOW};padding-top:34px;display:flex;gap:60px;color:{DUSK}">
<div><div class="en" style="font-size:30px;font-weight:600;color:{MUTE}">2026 표어</div><div class="kr" style="font-size:40px;font-weight:700;margin-top:6px">빛의 자녀들처럼 행하라</div></div></div>
<div class="abs" style="left:80px;top:1040px;font-size:30px;color:{MUTE}">담임목사 김사무엘 · Rev. Samuel Kim</div>
{foot(DUSK)}""", bg=CREAM)
    # 3 예배 안내
    row = lambda t, ko, en, when: f"""<div style="display:flex;align-items:baseline;gap:40px;padding:30px 0;border-bottom:2px solid rgba(242,185,138,.35)">
<div class="en" style="width:330px;font-size:92px;font-weight:700;color:{GLOW};line-height:1">{t}</div>
<div><div class="kr" style="font-size:44px;font-weight:700;color:{CREAM}">{ko}</div><div style="font-size:28px;color:{CREAM};opacity:.75;margin-top:6px">{when} · <span class="en" style="font-size:32px;font-style:italic">{en}</span></div></div></div>"""
    render(f"{pid}-3", f"""
{logo()}
<div class="abs" style="left:80px;top:210px;color:{GLOW}"><span class="label">WORSHIP · 예배 안내</span></div>
<div class="abs kr" style="left:76px;top:270px;font-size:80px;font-weight:900;color:{CREAM}">함께 예배해요</div>
<div class="abs" style="left:80px;right:80px;top:420px">
{row('11:00', '주일 예배', 'Sunday Worship', '매주 주일 · 본당')}
{row('5:45', '새벽 기도회', 'Early Morning Prayer', '월–금 · 본당')}
{row('8:45', '금요 찬양 기도회', 'Friday Praise &amp; Prayer', '금요일 저녁 · 본당')}
</div>
<div class="abs" style="left:80px;top:1050px;font-size:30px;color:{CREAM};opacity:.85">주일예배는 교회 유튜브에서도 볼 수 있습니다.</div>
<div class="note" style="right:80px;top:1110px;font-size:28px;transform:rotate(2deg)">새벽 5:45은 진짜 새벽입니다</div>
{foot()}""")
    # 4 오시는 길 + 팔로우
    render(f"{pid}-4", f"""
{photo('church.jpg', 0, 0, 1080, 640, '50% 60%')}
<div class="abs" style="left:0;right:0;top:600px;height:40px;background:linear-gradient(180deg,rgba(247,244,240,0),{CREAM})"></div>
<div class="abs" style="left:80px;top:690px;color:{BERRY}"><span class="label">VISIT US · 오시는 길</span></div>
<div class="abs en" style="left:78px;top:740px;font-size:76px;font-weight:700;color:{DUSK};line-height:1.05">108 Warner Ave<br><span style="font-size:52px;font-weight:600">Roslyn Heights, NY 11577</span></div>
<div class="abs" style="left:80px;top:960px;font-size:32px;color:{INK};line-height:1.7">문의 (516) 317-3166<br><span style="color:{BERRY};font-weight:700">처음 오셔도 괜찮습니다. 누구나 환영합니다.</span></div>
<div class="abs kr" style="left:80px;top:1120px;font-size:34px;font-weight:700;color:{DUSK}">팔로우해 두시면 교회 소식이 먼저 찾아갑니다.</div>
{foot(DUSK)}""", bg=CREAM)


def w1_verse():
    """2026-12-04-1 단일 이미지: 2026 표어 말씀 카드."""
    pid = "2026-12-04-1"
    render(f"{pid}-1", f"""
<div class="shade" style="background:radial-gradient(ellipse at 50% 78%,rgba(242,185,138,.55) 0%,rgba(242,185,138,.12) 30%,rgba(38,42,72,0) 55%),{DUSK}"></div>
{logo()}
<div class="abs" style="left:0;right:0;top:250px;text-align:center;color:{GLOW}"><span class="label">2026 · 교회 표어</span></div>
<div class="abs kr" style="left:60px;right:60px;top:330px;text-align:center;font-size:108px;font-weight:900;line-height:1.3;color:{CREAM}">빛의 자녀들처럼<br>행하라</div>
<div class="abs kr" style="left:120px;right:120px;top:660px;text-align:center;font-size:36px;line-height:1.8;color:{CREAM};opacity:.9">“너희가 전에는 어둠이더니<br>이제는 주 안에서 빛이라<br>빛의 자녀들처럼 행하라”</div>
<div class="abs" style="left:0;right:0;top:900px;text-align:center;font-size:30px;font-weight:500;letter-spacing:3px;color:{GLOW}">에베소서 5장 8절</div>
<div class="abs en" style="left:0;right:0;top:960px;text-align:center;font-size:40px;font-style:italic;color:{CREAM};opacity:.75">Live as children of light. — Ephesians 5:8</div>
<div class="abs" style="left:50%;top:1070px;transform:translateX(-50%)">
<svg width="60" height="110" viewBox="0 0 60 110"><path d="M30 6C38 22 42 32 30 44C18 32 22 22 30 6Z" fill="{GLOW}"/><rect x="18" y="50" width="24" height="56" rx="4" fill="{CREAM}"/></svg></div>
{foot()}""")


def w1_concert():
    """2026-12-05-1 카루셀 5장: 제5회 로즐린 크리스마스 콘서트 안내."""
    pid = "2026-12-05-1"
    render(f"{pid}-1", f"""
{photo('hero.jpg', 0, 0, 1080, 1350, '70% 60%')}
<div class="shade" style="background:linear-gradient(180deg,rgba(22,24,42,.88) 0%,rgba(22,24,42,.5) 45%,rgba(22,24,42,.1) 62%,rgba(22,24,42,.85) 100%)"></div>
{logo()}
<div class="abs" style="left:80px;top:205px;color:{GLOW}"><span class="label">THE 5TH ROSLYN CHRISTMAS CONCERT</span></div>
<div class="abs kr" style="left:76px;top:265px;font-size:110px;font-weight:900;line-height:1.2;color:{CREAM}">낯선 땅,<br>거룩한 밤</div>
<div class="abs en" style="left:82px;top:540px;font-size:56px;font-style:italic;color:{GLOW}">Strange Land, Holy Night</div>
<div class="abs" style="left:80px;bottom:150px">{ticket('12.20', 'SUN 6:30PM', '전석 초대 · FREE', '로즐린한인교회 본당', width=920)}</div>
{foot()}""")
    feat = lambda n, ko, en, desc: f"""<div style="display:flex;gap:36px;padding:34px 0;border-bottom:2px solid #E3DDD6">
<div class="en" style="font-size:84px;font-weight:700;color:{BERRY};line-height:1;width:90px">{n}</div>
<div><div class="kr" style="font-size:48px;font-weight:900;color:{DUSK}">{ko} <span class="en" style="font-size:36px;font-weight:600;font-style:italic;color:{MUTE}">{en}</span></div>
<div style="font-size:31px;color:{INK};margin-top:12px;line-height:1.6">{desc}</div></div></div>"""
    render(f"{pid}-2", f"""
{logo(color=DUSK, mk=BERRY)}
<div class="abs" style="left:80px;top:200px;color:{BERRY}"><span class="label">WHAT'S ON · 이런 밤입니다</span></div>
<div class="abs kr" style="left:76px;top:255px;font-size:66px;font-weight:900;line-height:1.3;color:{DUSK}">합창, 오페라 싱어,<br>그리고 연극 한 편</div>
<div class="abs" style="left:80px;right:80px;top:470px">
{feat('1', '합창', 'Choir', '로즐린 글로리아 찬양대가 성탄의 노래로 문을 엽니다.')}
{feat('2', '아리아', 'Opera Singers', '소프라노와 테너 솔리스트가 아리아와 성가를 부릅니다.')}
{feat('3', '연극', 'Theatre', '배우의 나레이션이 16곡을 하나의 이야기로 잇습니다.')}
</div>
<div class="note" style="right:80px;bottom:140px;font-size:28px;transform:rotate(-2deg);background:{DUSK};color:{CREAM}">80분, 인터미션 없이 쭉 갑니다</div>
{foot(DUSK)}""", bg=CREAM)
    render(f"{pid}-3", f"""
{logo()}
<div class="abs" style="left:80px;top:200px;color:{GLOW}"><span class="label">THE STORY · 이야기</span></div>
<div class="abs kr" style="left:76px;top:270px;right:80px;font-size:64px;font-weight:900;line-height:1.45;color:{CREAM}">바다를 건너<br>낯선 땅에 온<br>우리의 외로움에서</div>
<div class="abs kr" style="left:76px;top:620px;right:80px;font-size:64px;font-weight:900;line-height:1.45;color:{GLOW}">이웃의 사랑을 지나<br>성탄의 기쁨까지.</div>
<div class="abs" style="left:80px;top:900px;right:80px;font-size:32px;line-height:1.7;color:{CREAM};opacity:.85">이민자의 성탄을 노래하는 16곡의 이야기.<br><span class="en" style="font-size:38px;font-style:italic">A Christmas story for everyone far from home.</span></div>
<div class="abs" style="right:80px;top:250px;opacity:.9">{mark(120, GLOW)}</div>
{foot()}""")
    render(f"{pid}-4", f"""
{logo(color=DUSK, mk=BERRY)}
<div class="abs" style="left:80px;top:200px;color:{BERRY}"><span class="label">CAST · 함께하는 사람들</span></div>
<div class="abs" style="left:80px;right:80px;top:270px;color:{DUSK}">
<div class="kr" style="font-size:52px;font-weight:900">로즐린 글로리아 찬양대</div><div class="en" style="font-size:36px;font-style:italic;color:{MUTE}">Roslyn Gloria Choir</div>
<div class="kr" style="font-size:52px;font-weight:900;margin-top:40px">앙상블 메누하</div><div class="en" style="font-size:36px;font-style:italic;color:{MUTE}">Ensemble Menuha</div>
<div style="margin-top:60px;border-top:3px solid {GLOW};padding-top:40px;font-size:40px;line-height:2.05;color:{INK}">
<b>소프라노</b> 송가은 · 윤리나 · 성주희<br><b>테너</b> 박종현<br>
<b>피아노</b> 양지혜 &nbsp;<b>바이올린</b> 진찬희<br><b>첼로</b> 진은애<br>
<b>배우</b> 김신실 &nbsp;<b>연출</b> 박문수<br><b>음악감독</b> 진요셉</div></div>
{foot(DUSK)}""", bg=CREAM)
    render(f"{pid}-5", f"""
{photo('concert.jpg', 0, 0, 1080, 1350, '50% 60%')}
<div class="shade" style="background:linear-gradient(180deg,rgba(22,24,42,.92) 0%,rgba(22,24,42,.82) 55%,rgba(22,24,42,.55) 100%)"></div>
{logo()}
<div class="abs" style="left:80px;top:200px;color:{GLOW}"><span class="label">SAVE &amp; SEND</span></div>
<div class="abs kr" style="left:76px;top:260px;font-size:72px;font-weight:900;line-height:1.35;color:{CREAM}">저장해 두고,<br>같이 올 사람에게<br>보내 주세요.</div>
<div class="abs" style="left:80px;top:610px;right:80px;font-size:34px;line-height:1.9;color:{CREAM}">
<b style="color:{GLOW}">일시</b> 12월 20일 주일 오후 6:30<br>
<b style="color:{GLOW}">장소</b> 로즐린한인교회 본당 · 108 Warner Ave<br>
<b style="color:{GLOW}">입장</b> 전석 초대 (무료) · 누구나 환영<br>
<b style="color:{GLOW}">그리고</b> 공연 후 아래층에서 다과<br>
<b style="color:{GLOW}">못 오시면</b> 교회 유튜브로 함께해요</div>
<div class="note" style="left:80px;top:1070px;font-size:28px;transform:rotate(-2deg)">추운 날엔 다과가 더 맛있습니다</div>
{foot()}""")


def w1_story():
    """2026-12-06-S1 스토리: 주일 예배 초대 (9:16)."""
    render("2026-12-06-S1", f"""
{photo('church-snow.jpg', 0, 0, 1080, 1920, '36% 50%')}
<div class="shade" style="background:linear-gradient(180deg,rgba(22,24,42,.9) 0%,rgba(22,24,42,.4) 40%,rgba(22,24,42,.35) 60%,rgba(22,24,42,.92) 100%)"></div>
{logo(80, 110)}
<div class="abs" style="left:80px;top:330px;color:{GLOW}"><span class="label">SUNDAY · 주일 예배</span></div>
<div class="abs en" style="left:70px;top:380px;font-size:300px;font-weight:700;color:{CREAM};line-height:1">11:00</div>
<div class="abs kr" style="left:80px;top:700px;font-size:80px;font-weight:900;line-height:1.3;color:{CREAM}">오늘, 예배로<br>초대합니다</div>
<div class="abs" style="left:80px;bottom:260px;font-size:36px;line-height:1.7;color:{CREAM}">로즐린한인교회 본당 · 108 Warner Ave, Roslyn Heights<br><span style="color:{GLOW}">처음 오셔도 괜찮습니다. 누구나 환영합니다.</span></div>
{foot()}""", w=1080, h=1920)


def w1():
    w1_intro(); w1_verse(); w1_concert(); w1_story()


if __name__ == "__main__":
    import sys
    for fn in (sys.argv[1:] or ["w1"]):
        globals()[fn]()
