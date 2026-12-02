#!/usr/bin/env python3
"""로즐린 크리스마스 콘서트 「낯선 땅, 거룩한 밤」 12/20 매일 홍보 시리즈 (v2 톤).
출처: 프로그램 원본 문서(1aibTnK6...), 출연자 프로필 문서(04_자료/01_사람별), 웹사이트 christmas2026, 교회 소개·인사말 문서.
확정 안 된 것(5번 곡, 바리톤 이름)은 넣지 않는다.
사용: python3 build_concert.py [함수 ...]   (기본: all)
"""
from build import (render, card, frame, header, footer, photo, star, eyebrow,
                   CREAM, INK, GOLD, GOLD2, MUTE, BODY, NIGHT, LIGHT, PALEGOLD, SITE, HANDLE)

NIGHTBG = f'<div class="abs" style="inset:0;background:{NIGHT}"></div>'
TITLE_KO, TITLE_EN = "낯선 땅, 거룩한 밤", "A Strange Land, A Holy Night"


def tag(dark=True):
    c = PALEGOLD if dark else GOLD
    return f'<div class="cap" style="font-size:22px;color:{c}">ROSLYN CHRISTMAS CONCERT · 12.20 SUN 6:30 PM</div>'


def bar(dark=True):
    """하단 공연 정보 띠 (모든 홍보물 공통)."""
    c = LIGHT if dark else INK; s = PALEGOLD if dark else GOLD; b = "rgba(242,217,166,.45)" if dark else "rgba(169,116,46,.4)"
    return (f'<div class="abs" style="left:90px;right:90px;bottom:140px;border-top:2px solid {b};padding-top:22px;display:flex;justify-content:space-between;align-items:baseline">'
            f'<div class="kr" style="font-size:30px;font-weight:700;color:{c}">「{TITLE_KO}」</div>'
            f'<div class="en" style="font-size:30px;font-weight:700;color:{s};letter-spacing:.06em">12.20 SUN 6:30 PM · 전석 초대</div></div>')


def story_frame(inner, bg_photo=None):
    bgp = (photo(bg_photo[0], 0, 0, 1080, 1920, bg_photo[1]) +
           '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(30,34,68,.95) 0%,rgba(30,34,68,.75) 50%,rgba(30,34,68,.4) 72%,rgba(30,34,68,.92) 100%)"></div>') if bg_photo else NIGHTBG
    return (f'{bgp}{frame(True)}'
            f'<div class="abs" style="left:90px;top:150px;display:flex;align-items:center;gap:16px">{star(40, PALEGOLD)}<div class="kr" style="font-size:32px;font-weight:700;color:{LIGHT}">로즐린한인교회</div></div>'
            f'{inner}'
            f'<div class="abs" style="left:90px;right:90px;bottom:120px;display:flex;justify-content:space-between;font-size:26px;color:{PALEGOLD}"><span>{SITE}</span><span>{HANDLE}</span></div>')


def countdown(pid, d, line1, line2, extra=""):
    render(pid, story_frame(f"""
<div class="abs" style="left:90px;top:330px">{eyebrow('ROSLYN CHRISTMAS CONCERT', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:70px;top:380px;font-size:400px;font-weight:700;line-height:1;color:{LIGHT};letter-spacing:-8px">{d}</div>
<div class="abs kr" style="left:90px;top:830px;font-size:92px;font-weight:900;line-height:1.3;color:{LIGHT}">{line1}</div>
<div class="abs kr" style="left:90px;top:1080px;font-size:44px;font-weight:700;line-height:1.5;color:{PALEGOLD}">{line2}</div>
{extra}
<div class="abs" style="left:90px;right:90px;bottom:220px;border:2px solid rgba(242,217,166,.7);background:rgba(22,25,56,.5);padding:30px 40px;display:flex;justify-content:space-between;align-items:center">
<div><div class="kr" style="font-size:38px;font-weight:700;color:{LIGHT}">「{TITLE_KO}」</div><div style="font-size:28px;color:{PALEGOLD};margin-top:8px">로즐린한인교회 본당 · 전석 초대</div></div>
<div style="text-align:right"><div class="en" style="font-size:72px;font-weight:700;color:{LIGHT};line-height:1">12.20</div><div class="cap" style="font-size:24px;color:{PALEGOLD};margin-top:6px">SUN · 6:30 PM</div></div></div>
"""), w=1080, h=1920, bg=INK)


# ---------------------------------------------------------------- 스토리
def stories():
    render("2026-12-02-S1", story_frame(f"""
<div class="abs" style="left:90px;top:330px">{eyebrow('SAVE THE DATE', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:70px;top:380px;font-size:330px;font-weight:700;line-height:1;color:{LIGHT};letter-spacing:-6px">12.20</div>
<div class="abs cap" style="left:90px;top:720px;font-size:46px;color:{PALEGOLD}">SUNDAY · 6:30 PM</div>
<div class="abs kr" style="left:90px;top:830px;font-size:100px;font-weight:900;line-height:1.25;color:{LIGHT}">{TITLE_KO.replace(', ', ',<br>')}</div>
<div class="abs" style="left:90px;top:1120px;font-size:38px;line-height:1.7;color:{LIGHT}">제5회 로즐린 크리스마스 콘서트<br><span style="color:{PALEGOLD}">합창 · 오페라 싱어 · 연극 · 전석 초대</span></div>
<div class="abs kr" style="left:90px;bottom:240px;font-size:34px;font-weight:700;color:{PALEGOLD}">달력에 동그라미, 지금 쳐 두세요.</div>
"""), w=1080, h=1920, bg=INK)
    countdown("2026-12-04-S1", "D-16", "같이 갈 사람,<br>떠오르셨나요?", "이 스토리를 그분께 보내 주세요.<br>다과는 넉넉히 준비합니다.")
    countdown("2026-12-06-S2", "D-14", "딱 2주<br>남았습니다", "오늘 예배 오신 분들,<br>2주 뒤 저녁에도 뵙겠습니다.")
    countdown("2026-12-16-S1", "D-4", "못 오셔도<br>함께할 수 있어요", "교회 유튜브로 생중계합니다.<br><span style='font-size:36px'>YouTube @roslynkoreanmethodistchurch</span>")
    countdown("2026-12-19-S1", "D-1", "내일입니다", "낯선 땅에서 맞는<br>가장 따뜻한 밤, 함께해요.")
    render("2026-12-20-S1", story_frame(f"""
<div class="abs" style="left:90px;top:330px">{eyebrow('TODAY · 오늘', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:90px;top:400px;font-size:110px;font-weight:900;line-height:1.25;color:{LIGHT}">성탄을<br>두 번<br>축하하는 날</div>
<div class="abs" style="left:90px;right:90px;top:830px;border-top:3px solid {GOLD2}">
<div style="display:flex;align-items:baseline;gap:36px;padding:34px 0;border-bottom:2px solid rgba(242,217,166,.25)"><div class="en" style="font-size:110px;font-weight:700;color:{PALEGOLD};width:380px;line-height:1">11:00<span style="font-size:36px"> AM</span></div><div class="kr" style="font-size:44px;font-weight:700;color:{LIGHT}">성탄 축하<br>주일예배</div></div>
<div style="display:flex;align-items:baseline;gap:36px;padding:34px 0;border-bottom:2px solid rgba(242,217,166,.25)"><div class="en" style="font-size:110px;font-weight:700;color:{PALEGOLD};width:380px;line-height:1">6:30<span style="font-size:36px"> PM</span></div><div class="kr" style="font-size:44px;font-weight:700;color:{LIGHT}">크리스마스<br>콘서트</div></div></div>
<div class="abs" style="left:90px;bottom:230px;font-size:34px;line-height:1.7;color:{LIGHT}">로즐린한인교회 · 108 Warner Ave<br><span style="color:{PALEGOLD}">전석 초대 · 누구나 환영 · 공연 후 다과</span></div>
""", bg_photo=('church-snow.jpg', '36% 50%')), w=1080, h=1920, bg=INK)
    render("2026-12-20-S2", story_frame(f"""
<div class="abs" style="left:90px;top:330px">{eyebrow('TONIGHT · 오늘 저녁', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:70px;top:380px;font-size:400px;font-weight:700;line-height:1;color:{LIGHT};letter-spacing:-8px">6:30</div>
<div class="abs kr" style="left:90px;top:830px;font-size:96px;font-weight:900;line-height:1.3;color:{LIGHT}">불 켜 두고<br>기다릴게요</div>
<div class="abs" style="left:90px;top:1100px;font-size:38px;line-height:1.7;color:{LIGHT}">6시부터 입장 · 약 80분<br><span style="color:{PALEGOLD}">못 오시면 교회 유튜브 생중계로</span></div>
<div class="abs" style="left:90px;bottom:230px;font-size:34px;line-height:1.7;color:{PALEGOLD}">「{TITLE_KO}」 · 로즐린한인교회 본당</div>
"""), w=1080, h=1920, bg=INK)


# ---------------------------------------------------------------- 피드
def story_map():
    """12/5 이야기 지도: 표지 + 5장."""
    pid = "2026-12-05-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('THE STORY MAP · 이야기 지도', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:80px;top:290px;font-size:300px;font-weight:700;line-height:1;color:{LIGHT}">16<span style="font-size:90px;color:{PALEGOLD};margin-left:20px">songs</span></div>
<div class="abs kr" style="left:86px;top:620px;font-size:80px;font-weight:900;line-height:1.3;color:{LIGHT}">한 편의 이야기로<br>이어집니다</div>
<div class="abs" style="left:90px;top:860px;font-size:34px;line-height:1.75;color:{LIGHT};opacity:.9">배우의 나레이션이 노래와 노래 사이를 잇고,<br>다섯 장면을 지나 성탄의 기쁨에 닿습니다.</div>
{bar()}""", dark=True, page="01 / 06", bg_extra=NIGHTBG)
    chapters = [
        ("PROLOGUE", "낯선 도시의<br>겨울밤", "Come, Adore the Newborn King! · 찬양대<br>Esta Noche · 테너 박종현<br>Nos Galan · 소프라노 송가은<br>Piazzolla – Invierno Porteño · 피아노 트리오", False),
        ("CHAPTER 1", "바다를<br>건너온 사람", "소프라노 윤리나의 아리아<br>Kreisler – Liebesleid · 바이올린 진찬희", True),
        ("CHAPTER 2", "낯선 땅에서<br>만난 사람들", "Offenbach – Doll Song · 소프라노 송가은<br>Mozart – Papageno &amp; Papagena · 소프라노 성주희<br>Puccini – Nessun Dorma · 테너 박종현<br>Amor Dei · 첼로 진은애", False),
        ("CHAPTER 3", "참된 사랑,<br>임마누엘", "Cradle Song<br>All Glory Be to God on High!<br>Rise Up, Shepherd, Go Tell It!<br>· 글로리아 찬양대", True),
        ("FINALE", "은혜와 평강", "O Holy Night · 테너 박종현, 찬양대<br>Rutter – Rejoice and Be Merry · 찬양대", False),
    ]
    for i, (lab, ko, songs, dark) in enumerate(chapters, start=2):
        c = LIGHT if dark else INK; s = PALEGOLD if dark else GOLD; body = LIGHT if dark else BODY
        card(f"{pid}-{i}", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow(lab, color=s, line=s)}</div>
<div class="abs en" style="right:90px;top:200px;font-size:200px;font-weight:700;line-height:1;color:{s};opacity:.35">{i-1}</div>
<div class="abs kr" style="left:86px;top:300px;font-size:110px;font-weight:900;line-height:1.2;color:{c}">{ko}</div>
<div class="abs" style="left:90px;right:90px;top:640px;border-top:3px solid {GOLD2};padding-top:36px;font-size:40px;line-height:1.85;color:{body}">{songs}</div>
{bar(dark)}""", dark=dark, page=f"0{i} / 06", bg_extra=NIGHTBG if dark else "")


def person_slide(name_id, img, pos, ko, en, part, lines, songs, page, dark=False, note=None):
    c = LIGHT if dark else INK; s = PALEGOLD if dark else GOLD; body = LIGHT if dark else BODY
    n = f'<div class="note" style="right:96px;top:600px;font-size:28px;background:{CREAM if dark else INK};color:{INK if dark else LIGHT};transform:rotate(-2deg)">{note}</div>' if note else ""
    card(name_id, f"""
{photo(img, 40, 40, 1000, 620, pos)}
<div class="abs" style="left:40px;right:40px;top:520px;height:140px;background:linear-gradient(180deg,rgba(0,0,0,0),{INK if dark else CREAM})"></div>
<div class="abs cap" style="left:90px;top:690px;font-size:28px;color:{s}">{part}</div>
<div class="abs" style="left:86px;top:735px;display:flex;align-items:baseline;gap:24px"><span class="kr" style="font-size:96px;font-weight:900;color:{c}">{ko}</span><span class="en" style="font-size:52px;font-style:italic;color:{s}">{en}</span></div>
<div class="abs" style="left:90px;right:90px;top:870px;font-size:31px;line-height:1.75;color:{body}">{lines}</div>
<div class="abs" style="left:90px;right:90px;top:1090px;font-size:28px;color:{s}"><b>12.20 무대</b> &nbsp;{songs}</div>
{bar(dark)}{n}""", dark=dark, page=page)


def tenor():
    pid = "2026-12-07-1"
    person_slide(f"{pid}-1", "jonghyun-park.jpg", "50% 22%", "박종현", "Jonghyun Park", "TENOR · 테너",
                 "메트로폴리탄 오페라 린드만 영아티스트 1년 차.<br>이번 시즌 「마술피리」로 메트 무대에 데뷔합니다.<br>서울대학교 · 예일대학교 졸업",
                 "Esta Noche · Nessun Dorma · O Holy Night", "01 / 02", dark=True, note="메트 테너가 우리 교회에 옵니다 (진짜로요)")
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('PRESS · 평')}</div>
<div class="abs en" style="left:80px;top:270px;font-size:240px;font-weight:700;line-height:1;color:{GOLD2}">“</div>
<div class="abs en" style="left:90px;right:90px;top:450px;font-size:62px;font-style:italic;font-weight:500;line-height:1.3;color:{INK}">a ravishingly beautiful, note-perfect performance</div>
<div class="abs" style="left:90px;top:690px;font-size:30px;letter-spacing:.08em;color:{GOLD}">— San Francisco Chronicle</div>
<div class="abs kr" style="left:90px;right:90px;top:800px;font-size:40px;font-weight:700;line-height:1.6;color:{INK}">12월 20일, 그 목소리로<br>「O Holy Night」를 듣습니다.</div>
{bar(False)}""", page="02 / 02")


def sopranos():
    pid = "2026-12-08-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('SOPRANOS · 소프라노', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:110px;font-weight:900;line-height:1.2;color:{LIGHT}">밤하늘보다<br>높은 음</div>
<div class="abs" style="left:90px;top:580px;display:flex;gap:30px">
<div style="width:430px;height:430px;background:url({(__import__('build').SRC / 'gaeun-song.jpg').as_uri()}) 50% 25%/cover"></div>
<div style="width:430px;height:430px;background:url({(__import__('build').SRC / 'juhee-sung.jpg').as_uri()}) 50% 25%/cover"></div></div>
<div class="abs" style="left:90px;top:1030px;display:flex;gap:30px;width:890px">
<div class="kr" style="width:430px;font-size:40px;font-weight:700;color:{LIGHT}">송가은</div><div class="kr" style="width:430px;font-size:40px;font-weight:700;color:{LIGHT}">성주희</div></div>
<div class="note" style="right:96px;top:440px;font-size:28px;background:{CREAM};color:{INK};transform:rotate(2deg)">고음 주의: 샹들리에는 무사합니다</div>
{bar()}""", dark=True, page="01 / 03", bg_extra=NIGHTBG)
    person_slide(f"{pid}-2", "gaeun-song.jpg", "50% 22%", "송가은", "Gaeun Song", "COLORATURA SOPRANO",
                 "Opera Index Competition 입상.<br>2026년 Korngold 「Die stumme Serenade」 미국 초연에서 Louise 역.<br>서울대학교 졸업 · 메네스 음대 석사과정",
                 "Nos Galan · Doll Song", "02 / 03")
    person_slide(f"{pid}-3", "juhee-sung.jpg", "50% 18%", "성주희", "Juhee Sung", "SOPRANO",
                 "예술의전당 「박쥐」로 오페라 데뷔.<br>코리아헤럴드 음악콩쿠르 2위.<br>한국예술종합학교 졸업 · 메네스 음대 석사과정",
                 "Mozart – Papageno &amp; Papagena 이중창", "03 / 03")


def trio():
    pid = "2026-12-09-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('ENSEMBLE MENUHA · 앙상블 메누하', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:96px;font-weight:900;line-height:1.25;color:{LIGHT}">피아노, 바이올린,<br>첼로</div>
<div class="abs en" style="left:90px;top:540px;font-size:54px;font-style:italic;color:{PALEGOLD}">Piazzolla – Invierno Porteño</div>
<div class="abs" style="left:90px;top:640px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:900px">
<div style="height:300px;background:url({(__import__('build').SRC / 'jihye-yang.jpg').as_uri()}) 50% 25%/cover"></div>
<div style="height:300px;background:url({(__import__('build').SRC / 'chanhee-jin.jpg').as_uri()}) 50% 30%/cover"></div>
<div style="height:300px;background:url({(__import__('build').SRC / 'eunae-jin.jpg').as_uri()}) 60% 25%/cover"></div></div>
<div class="abs" style="left:90px;top:960px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:900px">
<div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">양지혜</div><div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">진찬희</div><div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">진은애</div></div>
<div class="note" style="right:96px;top:1030px;font-size:27px;background:{CREAM};color:{INK};transform:rotate(-2deg)">부에노스아이레스의 겨울은 생각보다 뜨겁습니다</div>
{bar()}""", dark=True, page="01 / 04", bg_extra=NIGHTBG)
    person_slide(f"{pid}-2", "jihye-yang.jpg", "50% 22%", "양지혜", "Jihye Yang", "PIANO · 피아노",
                 "메네스 음대 클래식피아노 석사, 협연피아노 두 번째 석사과정.<br>카네기홀 · 앨리스 털리홀 연주.<br>로즐린 글로리아 찬양대 반주자",
                 "Invierno Porteño · 찬양대 반주", "02 / 04")
    person_slide(f"{pid}-3", "chanhee-jin.jpg", "50% 30%", "진찬희", "Chanhee Jin", "VIOLIN · 바이올린",
                 "줄리어드 예비학교 전액장학생, 2024–25 악장.<br>2025 줄리어드 예비학교 협주곡 콩쿠르 우승.<br>세 살에 바이올린을 시작했습니다.",
                 "Invierno Porteño · Kreisler – Liebesleid", "03 / 04")
    person_slide(f"{pid}-4", "eunae-jin.jpg", "62% 22%", "진은애", "Eunae Jin", "CELLO · 첼로",
                 "커티스 음악원 AD(전액장학), 줄리어드 석사.<br>카네기홀 · 케네디센터 연주.<br>메네스 음대 PDPL 과정",
                 "Invierno Porteño · Amor Dei", "04 / 04")


def oholynight():
    pid = "2026-12-10-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('SONG STORY · 곡 이야기', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:84px;top:290px;font-size:170px;font-weight:700;font-style:italic;line-height:1;color:{LIGHT}">O Holy<br>Night</div>
<div class="abs kr" style="left:90px;top:660px;font-size:56px;font-weight:900;line-height:1.4;color:{PALEGOLD}">이 노래는 원래<br>프랑스어였습니다</div>
<div class="abs" style="left:90px;top:870px;font-size:32px;line-height:1.75;color:{LIGHT}">넘겨서 1847년 프랑스의 한 성탄 전야로 가 보세요.</div>
<div class="abs" style="right:96px;top:300px">{star(100, PALEGOLD)}</div>
{bar()}""", dark=True, page="01 / 03", bg_extra=NIGHTBG)
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('1847 · FRANCE')}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:70px;font-weight:900;line-height:1.35;color:{INK}">시인이 쓰고,<br>오페라 작곡가가<br>곡을 붙였습니다</div>
<div class="abs" style="left:90px;right:90px;top:580px;border-top:3px solid {GOLD2};padding-top:36px;font-size:33px;line-height:1.85;color:{BODY}">
<b style="color:{INK}">시</b> &nbsp;플라시드 카포 「Minuit, chrétiens」 (자정, 그리스도인들이여)<br>
<b style="color:{INK}">곡</b> &nbsp;아돌프 아당, 발레 「지젤」의 작곡가<br>
<b style="color:{INK}">영어</b> &nbsp;1855년 미국의 존 설리번 드와이트가 옮김<br><br>
그렇게 프랑스의 성탄 전야 노래가<br>바다를 건너 온 세상의 노래가 되었습니다.</div>
{bar(False)}""", page="02 / 03")
    card(f"{pid}-3", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('12.20 · FINALE', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:84px;font-weight:900;line-height:1.3;color:{LIGHT}">바다를 건너온 노래를,<br>바다를 건너온<br>우리가 부릅니다</div>
<div class="abs" style="left:90px;top:680px;font-size:36px;line-height:1.8;color:{LIGHT}">피날레 「O Holy Night」<br><span style="color:{PALEGOLD}">테너 박종현 · 로즐린 글로리아 찬양대</span></div>
{bar()}""", dark=True, page="03 / 03", bg_extra=NIGHTBG)


def livestream():
    pid = "2026-12-11-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('LIVE ON YOUTUBE · 생중계', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:104px;font-weight:900;line-height:1.25;color:{LIGHT}">멀리 계셔도<br>같은 밤</div>
<div class="abs" style="left:90px;top:580px;font-size:36px;line-height:1.8;color:{LIGHT}">한국의 가족, 다른 주의 친구, 감기 걸린 집사님까지.<br>교회 유튜브로 함께 보실 수 있습니다.</div>
<div class="abs" style="left:90px;right:90px;top:790px;border:2px solid rgba(242,217,166,.7);background:rgba(22,25,56,.5);padding:34px 40px">
<div class="cap" style="font-size:24px;color:{PALEGOLD}">YOUTUBE</div>
<div class="en" style="font-size:44px;font-weight:700;color:{LIGHT};margin-top:6px;overflow-wrap:anywhere">@roslynkoreanmethodistchurch</div>
<div style="font-size:30px;color:{PALEGOLD};margin-top:14px">12월 20일 주일 오후 6:30 (뉴욕) · 한국 12월 21일 월 오전 8:30</div></div>
{bar()}""", dark=True, bg_extra=NIGHTBG)


def nessun():
    pid = "2026-12-12-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('SONG STORY · 곡 이야기', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:84px;top:290px;font-size:150px;font-weight:700;font-style:italic;line-height:1;color:{LIGHT}">Nessun<br>Dorma</div>
<div class="abs kr" style="left:90px;top:620px;font-size:58px;font-weight:900;line-height:1.4;color:{PALEGOLD}">“아무도 잠들지 말라”가<br>왜 성탄 음악회에?</div>
<div class="abs" style="left:90px;top:840px;font-size:32px;line-height:1.75;color:{LIGHT}">넘겨 보세요. 답은 마지막 한 단어에 있습니다.</div>
{bar()}""", dark=True, page="01 / 02", bg_extra=NIGHTBG)
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('PUCCINI · TURANDOT')}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:64px;font-weight:900;line-height:1.4;color:{INK}">가장 긴 밤을 지나<br>“새벽이 오면<br>나는 이기리라”</div>
<div class="abs en" style="left:90px;top:600px;font-size:76px;font-weight:700;font-style:italic;color:{GOLD}">“Vincerò!”</div>
<div class="abs" style="left:90px;right:90px;top:740px;border-top:3px solid {GOLD2};padding-top:32px;font-size:32px;line-height:1.8;color:{BODY}">푸치니의 마지막 오페라 「투란도트」의 아리아.<br>밤새 잠들 수 없는 사람의 노래는 새벽을 향한 확신으로 끝납니다.<br>낯선 땅의 긴 밤을 지나온 우리의 이야기와 닮았습니다.</div>
<div class="abs kr" style="left:90px;top:1080px;font-size:32px;font-weight:700;color:{INK}">12.20 · 테너 박종현</div>
""", page="02 / 02")


def dminus7():
    pid = "2026-12-13-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('ONE WEEK TO GO', color=PALEGOLD, line=PALEGOLD, center=True)}</div>
<div class="abs en" style="left:0;right:0;top:310px;text-align:center;font-size:400px;font-weight:700;line-height:1;color:{LIGHT}">D-7</div>
<div class="abs kr" style="left:60px;right:60px;top:740px;text-align:center;font-size:72px;font-weight:900;line-height:1.35;color:{LIGHT}">다음 주일 저녁,<br>교회에 불이 켜집니다</div>
<div class="abs" style="left:60px;right:60px;top:960px;text-align:center;font-size:32px;color:{PALEGOLD}">합창 · 오페라 싱어 · 연극 · 공연 후 다과</div>
{bar()}""", dark=True, bg_extra=NIGHTBG)


def choirsongs():
    pid = "2026-12-14-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('GLORIA CHOIR · 찬양대의 노래')}</div>
<div class="abs en" style="left:80px;top:280px;font-size:260px;font-weight:700;line-height:1;color:{INK}">8</div>
<div class="abs kr" style="left:90px;top:560px;font-size:76px;font-weight:900;line-height:1.3;color:{INK}">찬양대가 부르는<br>여덟 곡</div>
<div class="abs" style="left:90px;top:780px;font-size:34px;line-height:1.75;color:{BODY}">16곡 중 절반을 글로리아 찬양대가 함께합니다.<br>넘겨서 미리 들어 볼 곡을 골라 보세요.</div>
<div class="note" style="right:96px;top:320px;font-size:28px;background:{INK};color:{LIGHT};transform:rotate(2deg)">요즘 연습이 좀 길어졌습니다</div>
{bar(False)}""", page="01 / 02")
    s = lambda t, w: f'<div style="display:flex;justify-content:space-between;gap:20px;padding:20px 0;border-bottom:2px solid rgba(242,217,166,.22)"><span class="en" style="font-size:40px;font-weight:600;color:{LIGHT}">{t}</span><span style="font-size:26px;color:{PALEGOLD};white-space:nowrap">{w}</span></div>'
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('SETLIST · 찬양대', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs" style="left:90px;right:90px;top:290px;border-top:3px solid {GOLD2}">
{s('Come, Adore the Newborn King!', '찬양대')}
{s('Esta Noche', '테너 박종현과')}
{s('Nos Galan', '소프라노 송가은과')}
{s('Cradle Song', '찬양대')}
{s('All Glory Be to God on High!', '찬양대')}
{s('Rise Up, Shepherd, Go Tell It!', '찬양대')}
{s('O Holy Night', '테너 박종현과')}
{s('Rutter – Rejoice and Be Merry', '찬양대')}
</div>
{bar()}""", dark=True, page="02 / 02", bg_extra=NIGHTBG)


def director():
    pid = "2026-12-15-1"
    person_slide(f"{pid}-1", "joseph-jin.jpg", "55% 30%", "진요셉", "Joseph Jin", "MUSIC DIRECTOR · 음악감독",
                 "바이올리니스트이자 지휘자. 서울대학교 졸업, 메네스 음대.<br>2022년부터 로즐린 글로리아 찬양대를 이끌고 있습니다.<br>카네기홀 · 앨리스 털리홀 · 산토리홀 연주",
                 "「낯선 땅, 거룩한 밤」 음악감독 · 지휘", "01 / 01", dark=True, note="연습 끝나면 다과부터 챙기는 지휘자")


def invitation():
    pid = "2026-12-16-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('INVITATION · 초대의 글', center=True)}</div>
<div class="abs" style="left:0;right:0;top:330px;text-align:center">{star(80)}</div>
<div class="abs kr" style="left:80px;right:80px;top:450px;text-align:center;font-size:76px;font-weight:900;line-height:1.35;color:{INK}">하늘에는 영광,<br>땅에는 평화</div>
<div class="abs kr" style="left:110px;right:110px;top:680px;text-align:center;font-size:32px;line-height:1.75;color:{BODY}">“지극히 높은 곳에서는 하나님께 영광이요<br>땅에서는 하나님이 기뻐하신 사람 중에 평화로다”</div>
<div class="abs" style="left:0;right:0;top:820px;text-align:center;font-size:26px;letter-spacing:.06em;color:{GOLD}">누가복음 2:14</div>
{bar(False)}""", page="01 / 02")
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('FROM OUR PASTOR · 담임목사', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:90px;right:90px;top:300px;font-size:44px;font-weight:700;line-height:1.7;color:{LIGHT}">“단지 음악회가 아닌<br>찬양을 통한 예배로,<br>우리를 구원하신 하나님의<br>놀라운 사랑에 감사하고 찬송하며<br>예수 그리스도께 경배드리고자 합니다.”</div>
<div class="abs" style="left:90px;right:90px;top:790px;font-size:32px;line-height:1.75;color:{LIGHT};opacity:.9">예수 성탄의 축복이 여러분의 모든 가정에 충만하시기를 바랍니다.</div>
<div class="abs kr" style="left:90px;top:930px;font-size:36px;font-weight:700;color:{PALEGOLD}">담임목사 김사무엘</div>
{bar()}""", dark=True, page="02 / 02", bg_extra=NIGHTBG)


def english():
    pid = "2026-12-17-1"
    render(f"{pid}-1", f"""{NIGHTBG}
{photo('hero.jpg', 0, 560, 1080, 790, '70% 70%')}
<div class="abs" style="left:0;right:0;top:540px;height:320px;background:linear-gradient(180deg,#3B3D72 0%,rgba(59,61,114,0) 100%)"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(22,25,56,.95),rgba(22,25,56,0))"></div>
{frame(True)}{header(True)}
<div class="abs" style="left:90px;top:230px">{eyebrow('YOU ARE INVITED', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:84px;top:280px;font-size:112px;font-weight:700;line-height:1;color:{LIGHT}">A Christmas<br>Concert for<br>Our Neighbors</div>
<div class="abs en" style="left:90px;top:640px;font-size:44px;font-style:italic;color:{PALEGOLD}">Choir · Opera Singers · Theatre</div>
<div class="abs" style="left:90px;right:90px;bottom:160px;font-size:34px;line-height:1.7;color:{LIGHT}">
<span class="en" style="font-size:52px;font-weight:700">Sun, Dec 20 · 6:30 PM</span><br>
Roslyn Korean Methodist Church · 108 Warner Ave, Roslyn Heights<br>
<span style="color:{PALEGOLD}">Free admission · All are welcome<br>Refreshments to follow</span></div>
{footer(True)}""", bg=INK)


def faq():
    pid = "2026-12-18-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('FIRST TIME? · 처음 오시는 분께')}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:104px;font-weight:900;line-height:1.25;color:{INK}">이것만 알면<br>됩니다</div>
<div class="abs" style="left:90px;top:580px;font-size:34px;line-height:1.75;color:{BODY}">티켓은 필요 없고, 교회가 처음이셔도 괜찮습니다.<br>넘겨서 다섯 가지만 확인하세요.</div>
<div class="note" style="left:90px;top:780px;font-size:28px;background:{INK};color:{LIGHT};transform:rotate(-2deg)">드레스 코드: 따뜻하게</div>
{bar(False)}""", page="01 / 02")
    q = lambda t, a: f'<div style="padding:24px 0;border-bottom:2px solid rgba(242,217,166,.22)"><div class="kr" style="font-size:40px;font-weight:700;color:{LIGHT}">{t}</div><div style="font-size:30px;color:{PALEGOLD};margin-top:6px">{a}</div></div>'
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('Q &amp; A', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs" style="left:90px;right:90px;top:290px;border-top:3px solid {GOLD2}">
{q('언제 가면 되나요?', '오후 6시부터 입장, 6시 30분 시작')}
{q('얼마나 걸리나요?', '약 80분, 인터미션 없이 진행됩니다')}
{q('표가 필요한가요?', '아니요. 전석 초대, 누구나 오시면 됩니다. 헌금은 자유입니다')}
{q('끝나고는요?', '아래층에서 다과가 준비되어 있습니다')}
{q('못 가면요?', '교회 유튜브 생중계로 함께하세요')}
</div>
{bar()}""", dark=True, page="02 / 02", bg_extra=NIGHTBG)


def tomorrow():
    pid = "2026-12-19-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('TOMORROW · 내일', color=PALEGOLD, line=PALEGOLD, center=True)}</div>
<div class="abs" style="left:0;right:0;top:330px;text-align:center">{star(90, PALEGOLD)}</div>
<div class="abs kr" style="left:60px;right:60px;top:460px;text-align:center;font-size:150px;font-weight:900;line-height:1.1;color:{LIGHT}">내일입니다</div>
<div class="abs kr" style="left:60px;right:60px;top:660px;text-align:center;font-size:52px;font-weight:700;line-height:1.5;color:{PALEGOLD}">낯선 땅에서 맞는<br>가장 따뜻한 밤</div>
<div class="abs" style="left:60px;right:60px;top:880px;text-align:center;font-size:34px;line-height:1.7;color:{LIGHT}">12월 20일 주일 오후 6:30 · 로즐린한인교회 본당<br>전석 초대 · 공연 후 다과</div>
{bar()}""", dark=True, bg_extra=NIGHTBG)


def all_():
    stories(); story_map(); tenor(); sopranos(); trio(); oholynight(); livestream(); nessun()
    dminus7(); choirsongs(); director(); invitation(); english(); faq(); tomorrow()


if __name__ == "__main__":
    import sys
    for fn in (sys.argv[1:] or ["all_"]):
        globals()[fn]()
