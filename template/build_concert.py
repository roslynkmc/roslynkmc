#!/usr/bin/env python3
"""로즐린 크리스마스 콘서트 「낯선 땅, 거룩한 밤」 12/20 매일 홍보 시리즈 (v2 톤).
출처: 프로그램 원본 문서(1aibTnK6...), 출연자 프로필 문서(04_자료/01_사람별), 웹사이트 christmas2026, 교회 소개·인사말 문서.
확정 안 된 것은 넣지 않는다. (바리톤 송현우 12/3 확정)
사용: python3 build_concert.py [함수 ...]   (기본: all)
"""
from build import (render, card, frame, header, footer, photo, star, eyebrow,
                   CREAM, INK, GOLD, GOLD2, MUTE, BODY, NIGHT, LIGHT, PALEGOLD, SITE, HANDLE)

NIGHTBG = f'<div class="abs" style="inset:0;background:{NIGHT}"></div>'
TITLE_KO, TITLE_EN = "낯선 땅, 거룩한 밤", "A Strange Land, A Holy Night"
CHANGE = '<div class="abs" style="left:90px;right:90px;bottom:232px;font-size:24px;letter-spacing:.02em;color:{c}">※ 프로그램은 사정에 따라 바뀔 수 있습니다 · Program subject to change</div>'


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
    """12/5 이야기 지도: 표지 + 5장 (곡명 없이 장면만, 프로그램 변경 가능 표시)."""
    pid = "2026-12-05-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('THE STORY MAP · 이야기 지도', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs en" style="left:80px;top:290px;font-size:300px;font-weight:700;line-height:1;color:{LIGHT}">5<span style="font-size:90px;color:{PALEGOLD};margin-left:20px">scenes</span></div>
<div class="abs kr" style="left:86px;top:620px;font-size:80px;font-weight:900;line-height:1.3;color:{LIGHT}">다섯 장면,<br>한 편의 이야기</div>
<div class="abs" style="left:90px;top:860px;font-size:34px;line-height:1.75;color:{LIGHT};opacity:.9">배우의 나레이션이 노래와 노래 사이를 잇습니다.<br><span class="en" style="font-size:38px;font-style:italic;color:{PALEGOLD}">Five scenes, one story, told in music and words.</span></div>
{CHANGE.format(c=PALEGOLD)}{bar()}""", dark=True, page="01 / 06", bg_extra=NIGHTBG)
    chapters = [
        ("PROLOGUE", "낯선 도시의<br>겨울밤", "A Winter Night in a Strange City", "찬양대가 성탄의 노래로 문을 열고,<br>솔리스트와 피아노 트리오가 겨울밤을 그립니다.", False),
        ("CHAPTER 1", "바다를<br>건너온 사람", "The One Who Crossed the Sea", "고향을 떠나온 사람의 노래.<br>아리아와 바이올린이 그 마음을 들려줍니다.", True),
        ("CHAPTER 2", "낯선 땅에서<br>만난 사람들", "Neighbors in a Strange Land", "외로움 속에서 만난 이웃들.<br>아리아와 이중창, 첼로가 이어집니다.", False),
        ("CHAPTER 3", "참된 사랑,<br>임마누엘", "True Love, Immanuel", "그 모든 밤에 함께 계셨던 하나님.<br>글로리아 찬양대의 성가.", True),
        ("FINALE", "은혜와 평강", "Grace and Peace", "모든 출연진이 함께 부르는<br>성탄의 기쁨.", False),
    ]
    for i, (lab, ko, en, desc, dark) in enumerate(chapters, start=2):
        c = LIGHT if dark else INK; s = PALEGOLD if dark else GOLD; body = LIGHT if dark else BODY
        card(f"{pid}-{i}", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow(lab, color=s, line=s)}</div>
<div class="abs en" style="right:90px;top:200px;font-size:200px;font-weight:700;line-height:1;color:{s};opacity:.35">{i-1}</div>
<div class="abs kr" style="left:86px;top:300px;font-size:110px;font-weight:900;line-height:1.2;color:{c}">{ko}</div>
<div class="abs en" style="left:90px;top:580px;font-size:46px;font-style:italic;color:{s}">{en}</div>
<div class="abs" style="left:90px;right:90px;top:680px;border-top:3px solid {GOLD2};padding-top:36px;font-size:40px;line-height:1.7;color:{body}">{desc}</div>
{CHANGE.format(c=s)}{bar(dark)}""", dark=dark, page=f"0{i} / 06", bg_extra=NIGHTBG if dark else "")


def person_slide(name_id, img, pos, ko, en, part, lines, page, dark=False, note=None):
    c = LIGHT if dark else INK; s = PALEGOLD if dark else GOLD; body = LIGHT if dark else BODY
    n = f'<div class="note" style="right:96px;top:600px;font-size:28px;background:{CREAM if dark else INK};color:{INK if dark else LIGHT};transform:rotate(-2deg)">{note}</div>' if note else ""
    card(name_id, f"""
{photo(img, 40, 40, 1000, 620, pos)}
<div class="abs" style="left:40px;right:40px;top:520px;height:140px;background:linear-gradient(180deg,rgba(0,0,0,0),{INK if dark else CREAM})"></div>
<div class="abs cap" style="left:90px;top:690px;font-size:28px;color:{s}">{part}</div>
<div class="abs" style="left:86px;top:735px;display:flex;align-items:baseline;gap:24px"><span class="kr" style="font-size:96px;font-weight:900;color:{c}">{ko}</span><span class="en" style="font-size:52px;font-style:italic;color:{s}">{en}</span></div>
<div class="abs en" style="left:90px;right:90px;top:868px;font-size:36px;font-weight:500;line-height:1.5;color:{body}">{lines}</div>
{bar(dark)}{n}""", dark=dark, page=page)


def tenor():
    pid = "2026-12-07-1"
    person_slide(f"{pid}-1", "jonghyun-park.jpg", "50% 22%", "박종현", "Jonghyun Park", "TENOR · 테너",
                 "Lindemann Young Artist, The Metropolitan Opera<br>Met debut this season in <i>The Magic Flute</i><br>Seoul National University · Yale University",
                 "01 / 02", dark=True, note="메트 테너가 우리 교회에 옵니다 (진짜로요)")
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('PRESS · 평')}</div>
<div class="abs en" style="left:80px;top:270px;font-size:240px;font-weight:700;line-height:1;color:{GOLD2}">“</div>
<div class="abs en" style="left:90px;right:90px;top:450px;font-size:62px;font-style:italic;font-weight:500;line-height:1.3;color:{INK}">a ravishingly beautiful, note-perfect performance</div>
<div class="abs" style="left:90px;top:690px;font-size:30px;letter-spacing:.08em;color:{GOLD}">— San Francisco Chronicle</div>
<div class="abs kr" style="left:90px;right:90px;top:800px;font-size:40px;font-weight:700;line-height:1.6;color:{INK}">12월 20일, 그 목소리를<br>로즐린에서 듣습니다.</div>
<div class="abs en" style="left:90px;top:960px;font-size:36px;font-style:italic;color:{GOLD}">Hear him live in Roslyn Heights on Dec 20.</div>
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
<div style="width:430px"><span class="kr" style="font-size:40px;font-weight:700;color:{LIGHT};margin-right:14px">송가은</span><span class="en" style="font-size:32px;font-style:italic;color:{PALEGOLD}">Gaeun Song</span></div>
<div style="width:430px"><span class="kr" style="font-size:40px;font-weight:700;color:{LIGHT};margin-right:14px">성주희</span><span class="en" style="font-size:32px;font-style:italic;color:{PALEGOLD}">Juhee Sung</span></div></div>
<div class="note" style="right:96px;top:440px;font-size:28px;background:{CREAM};color:{INK};transform:rotate(2deg)">고음 주의: 샹들리에는 무사합니다</div>
{bar()}""", dark=True, page="01 / 03", bg_extra=NIGHTBG)
    person_slide(f"{pid}-2", "gaeun-song.jpg", "50% 22%", "송가은", "Gaeun Song", "COLORATURA SOPRANO",
                 "Prize winner, Opera Index Competition<br>Louise in the U.S. premiere of Korngold&#39;s <i>Die stumme Serenade</i><br>Seoul National University · Mannes School of Music",
                 "02 / 03")
    person_slide(f"{pid}-3", "juhee-sung.jpg", "50% 18%", "성주희", "Juhee Sung", "SOPRANO",
                 "Opera debut in <i>Die Fledermaus</i> at Seoul Arts Center<br>2nd Prize, Korea Herald Music Competition<br>Korea National University of Arts · Mannes School of Music",
                 "03 / 03")


def baritone():
    """12/10 13:00 바리톤 송현우 (12/3 바이오·사진 받음)."""
    pid = "2026-12-10-2"
    person_slide(f"{pid}-1", "hyunwoo-song.jpg", "50% 16%", "송현우", "HyunWoo Song", "BARITONE · 바리톤",
                 "Papageno · Leporello · Dr. Falke<br>Emerging Artist Award, SAS Performing Arts Competition<br>Peabody Institute · Mannes School of Music",
                 "01 / 02", dark=True, note="피가로가 로즐린에 옵니다")
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('12.20 STAGE · 이날 부르는 노래')}</div>
<div class="abs" style="left:90px;right:90px;top:310px;border-top:3px solid {GOLD2};padding-top:40px">
<div class="cap" style="font-size:28px;color:{GOLD}">ROSSINI · IL BARBIERE DI SIVIGLIA</div>
<div class="en" style="font-size:76px;font-style:italic;font-weight:600;line-height:1.15;color:{INK};margin-top:10px">Largo al factotum</div>
<div class="kr" style="font-size:36px;font-weight:700;color:{BODY};margin-top:14px">「세비야의 이발사」 피가로의 노래</div></div>
<div class="abs" style="left:90px;right:90px;top:640px;border-top:3px solid {GOLD2};padding-top:40px">
<div class="cap" style="font-size:28px;color:{GOLD}">MOZART · DIE ZAUBERFLÖTE</div>
<div class="en" style="font-size:76px;font-style:italic;font-weight:600;line-height:1.15;color:{INK};margin-top:10px">Papageno &amp; Papagena</div>
<div class="kr" style="font-size:36px;font-weight:700;color:{BODY};margin-top:14px">「마술피리」 이중창 · with 소프라노 성주희</div></div>
<div class="note" style="right:96px;top:950px;font-size:28px;background:{INK};color:{LIGHT};transform:rotate(-2deg)">파파게노를 해 본 바리톤입니다</div>
{bar(False)}""", page="02 / 02")


def trio():
    pid = "2026-12-09-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('ENSEMBLE MENUHA · 앙상블 메누하', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:96px;font-weight:900;line-height:1.25;color:{LIGHT}">피아노, 바이올린,<br>첼로</div>
<div class="abs en" style="left:90px;top:540px;font-size:54px;font-style:italic;color:{PALEGOLD}">Piano · Violin · Cello</div>
<div class="abs" style="left:90px;top:640px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:900px">
<div style="height:300px;background:url({(__import__('build').SRC / 'jihye-yang.jpg').as_uri()}) 50% 25%/cover"></div>
<div style="height:300px;background:url({(__import__('build').SRC / 'chanhee-jin.jpg').as_uri()}) 50% 30%/cover"></div>
<div style="height:300px;background:url({(__import__('build').SRC / 'eunae-jin.jpg').as_uri()}) 60% 25%/cover"></div></div>
<div class="abs" style="left:90px;top:960px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:900px">
<div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">양지혜</div><div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">진찬희</div><div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">진은애</div></div>
<div class="note" style="right:96px;top:1030px;font-size:27px;background:{CREAM};color:{INK};transform:rotate(-2deg)">첼로는 자리를 하나 더 차지합니다</div>
{bar()}""", dark=True, page="01 / 04", bg_extra=NIGHTBG)
    person_slide(f"{pid}-2", "jihye-yang.jpg", "50% 22%", "양지혜", "Jihye Yang", "PIANO · 피아노",
                 "Mannes School of Music, M.M. Classical Piano<br>Carnegie Hall · Alice Tully Hall<br>Accompanist, Roslyn Gloria Choir", "02 / 04")
    person_slide(f"{pid}-3", "chanhee-jin.jpg", "50% 30%", "진찬희", "Chanhee Jin", "VIOLIN · 바이올린",
                 "Full scholarship, Juilliard Pre-College<br>Winner, 2025 Juilliard Pre-College Concerto Competition<br>Started the violin at age three", "03 / 04")
    person_slide(f"{pid}-4", "eunae-jin.jpg", "62% 22%", "진은애", "Eunae Jin", "CELLO · 첼로",
                 "Artist Diploma, Curtis Institute of Music<br>M.M., The Juilliard School<br>Carnegie Hall · Kennedy Center", "04 / 04")


def theatre():
    """12/10 음악 + 연극 (곡명 없이)."""
    pid = "2026-12-10-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('MUSIC + THEATRE · 음악과 연극', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:100px;font-weight:900;line-height:1.25;color:{LIGHT}">노래와 노래 사이에<br>이야기가 있습니다</div>
<div class="abs en" style="left:90px;top:560px;font-size:46px;font-style:italic;color:{PALEGOLD}">A concert told as a story</div>
<div class="abs" style="left:90px;right:90px;top:680px;border-top:3px solid {GOLD2};padding-top:36px;font-size:36px;line-height:1.8;color:{LIGHT}">
배우의 나레이션이 장면을 열고, 노래가 그 마음을 이어 갑니다.<br>
<b style="color:{PALEGOLD}">배우</b> 김신실 &nbsp; <b style="color:{PALEGOLD}">연출</b> 박문수<br>
<span class="en" style="font-size:34px;font-style:italic;color:{PALEGOLD}">Live narration and stage direction weave the songs together</span></div>
<div class="note" style="right:96px;top:1030px;font-size:27px;background:{CREAM};color:{INK};transform:rotate(2deg)">손수건은 각자 준비해 주세요</div>
{bar()}""", dark=True, bg_extra=NIGHTBG)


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


def message():
    """12/12 공연의 메시지: 임마누엘."""
    pid = "2026-12-12-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('THE MESSAGE · 이 공연의 이야기', center=True)}</div>
<div class="abs" style="left:0;right:0;top:330px;text-align:center">{star(80)}</div>
<div class="abs kr" style="left:80px;right:80px;top:450px;text-align:center;font-size:56px;font-weight:900;line-height:1.55;color:{INK}">바다를 건너 낯선 땅에 온 우리.<br>그 외로움 속에 이웃이 있었고,<br>그 모든 밤에<br>임마누엘 하나님이 함께 계셨습니다.</div>
<div class="abs en" style="left:80px;right:80px;top:850px;text-align:center;font-size:40px;font-style:italic;line-height:1.4;color:{GOLD}">We crossed the sea to a strange land.<br>In every night, God was with us. Immanuel.</div>
{bar(False)}""")


def dminus7():
    pid = "2026-12-13-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('ONE WEEK TO GO', color=PALEGOLD, line=PALEGOLD, center=True)}</div>
<div class="abs en" style="left:0;right:0;top:310px;text-align:center;font-size:400px;font-weight:700;line-height:1;color:{LIGHT}">D-7</div>
<div class="abs kr" style="left:60px;right:60px;top:740px;text-align:center;font-size:72px;font-weight:900;line-height:1.35;color:{LIGHT}">다음 주일 저녁,<br>교회에 불이 켜집니다</div>
<div class="abs" style="left:60px;right:60px;top:960px;text-align:center;font-size:32px;color:{PALEGOLD}">합창 · 오페라 싱어 · 연극 · 공연 후 다과</div>
{bar()}""", dark=True, bg_extra=NIGHTBG)


def invite_card():
    """12/14 친구에게 보내는 초대 카드 (한/영)."""
    pid = "2026-12-14-1"
    card(f"{pid}-1", f"""
<div class="abs" style="left:0;right:0;top:250px">{eyebrow('AN INVITATION FOR YOU', color=PALEGOLD, line=PALEGOLD, center=True)}</div>
<div class="abs kr" style="left:60px;right:60px;top:320px;text-align:center;font-size:80px;font-weight:900;line-height:1.3;color:{LIGHT}">이 카드를 받으셨다면,<br>같이 가고 싶다는<br>뜻입니다</div>
<div class="abs en" style="left:60px;right:60px;top:660px;text-align:center;font-size:44px;font-style:italic;line-height:1.35;color:{PALEGOLD}">If someone sent you this,<br>they&#39;d love to go with you.</div>
<div class="abs" style="left:150px;right:150px;top:840px;border:2px solid rgba(242,217,166,.7);background:rgba(22,25,56,.5);padding:34px 40px;text-align:center;color:{LIGHT}">
<div class="kr" style="font-size:40px;font-weight:700">「{TITLE_KO}」</div>
<div class="en" style="font-size:36px;font-weight:700;margin-top:10px">Sun, Dec 20 · 6:30 PM</div>
<div style="font-size:28px;color:{PALEGOLD};margin-top:10px">Roslyn Korean Methodist Church · Free admission</div></div>
<div class="abs kr" style="left:0;right:0;top:1110px;text-align:center;font-size:30px;font-weight:700;color:{PALEGOLD}">거절하기 어렵게 만들었습니다 (다과도 있어요)</div>
{footer(True)}""", dark=True, bg_extra=NIGHTBG)


def director():
    pid = "2026-12-15-1"
    person_slide(f"{pid}-1", "joseph-jin.jpg", "55% 30%", "진요셉", "Joseph Jin", "MUSIC DIRECTOR · 음악감독",
                 "Violinist &amp; conductor · Seoul National University, Mannes School of Music<br>Music Director, Roslyn Gloria Choir since 2022<br>Carnegie Hall · Alice Tully Hall · Suntory Hall",
                 "01 / 01", dark=True, note="연습 끝나면 다과부터 챙기는 지휘자")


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


def trio_v3():
    """12/9 20:00 트리오 수정본 (12/5 결정: 4번 트리오 바이올린 진찬희 → 진요셉)."""
    pid = "2026-12-09-2"
    card(f"{pid}-1", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('ENSEMBLE MENUHA · 앙상블 메누하', color=PALEGOLD, line=PALEGOLD)}</div>
<div class="abs kr" style="left:86px;top:290px;font-size:96px;font-weight:900;line-height:1.25;color:{LIGHT}">피아노, 바이올린,<br>첼로</div>
<div class="abs en" style="left:90px;top:540px;font-size:54px;font-style:italic;color:{PALEGOLD}">Piano · Violin · Cello</div>
<div class="abs" style="left:90px;top:640px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:900px">
<div style="height:300px;background:url({(__import__('build').SRC / 'jihye-yang.jpg').as_uri()}) 50% 25%/cover"></div>
<div style="height:300px;background:url({(__import__('build').SRC / 'joseph-jin-violin.jpg').as_uri()}) 45% 22%/cover"></div>
<div style="height:300px;background:url({(__import__('build').SRC / 'eunae-jin.jpg').as_uri()}) 60% 25%/cover"></div></div>
<div class="abs" style="left:90px;top:960px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;width:900px">
<div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">양지혜</div><div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">진요셉</div><div class="kr" style="font-size:34px;font-weight:700;color:{LIGHT}">진은애</div></div>
<div class="note" style="right:96px;top:1030px;font-size:27px;background:{CREAM};color:{INK};transform:rotate(-2deg)">첼로는 자리를 하나 더 차지합니다</div>
{bar()}""", dark=True, page="01 / 04", bg_extra=NIGHTBG)
    person_slide(f"{pid}-2", "jihye-yang.jpg", "50% 22%", "양지혜", "Jihye Yang", "PIANO · 피아노",
                 "Mannes School of Music, M.M. Classical Piano<br>Carnegie Hall · Alice Tully Hall<br>Accompanist, Roslyn Gloria Choir", "02 / 04")
    person_slide(f"{pid}-3", "joseph-jin-violin.jpg", "50% 10%", "진요셉", "Joseph Jin", "VIOLIN · 바이올린",
                 "Music Director of this concert<br>Seoul National University · Mannes School of Music<br>Carnegie Hall · Alice Tully Hall · Suntory Hall", "03 / 04",
                 note="지휘봉 내려놓고 바이올린 듭니다")
    person_slide(f"{pid}-4", "eunae-jin.jpg", "62% 22%", "진은애", "Eunae Jin", "CELLO · 첼로",
                 "Artist Diploma, Curtis Institute of Music<br>M.M., The Juilliard School<br>Carnegie Hall · Kennedy Center", "04 / 04")


def baritone_v3():
    """12/10 13:00 바리톤 수정본 (12/5 결정: Largo al factotum → Bizet Toreador Song)."""
    pid = "2026-12-10-3"
    person_slide(f"{pid}-1", "hyunwoo-song.jpg", "50% 16%", "송현우", "HyunWoo Song", "BARITONE · 바리톤",
                 "Papageno · Leporello · Dr. Falke<br>Emerging Artist Award, SAS Performing Arts Competition<br>Peabody Institute · Mannes School of Music",
                 "01 / 02", dark=True, note="투우사가 로즐린에 옵니다")
    card(f"{pid}-2", f"""
<div class="abs" style="left:90px;top:230px">{eyebrow('12.20 STAGE · 이날 부르는 노래')}</div>
<div class="abs" style="left:90px;right:90px;top:310px;border-top:3px solid {GOLD2};padding-top:40px">
<div class="cap" style="font-size:28px;color:{GOLD}">BIZET · CARMEN</div>
<div class="en" style="font-size:76px;font-style:italic;font-weight:600;line-height:1.15;color:{INK};margin-top:10px">Toreador Song</div>
<div class="kr" style="font-size:36px;font-weight:700;color:{BODY};margin-top:14px">「카르멘」 투우사의 노래 «Votre toast»</div></div>
<div class="abs" style="left:90px;right:90px;top:640px;border-top:3px solid {GOLD2};padding-top:40px">
<div class="cap" style="font-size:28px;color:{GOLD}">MOZART · DIE ZAUBERFLÖTE</div>
<div class="en" style="font-size:76px;font-style:italic;font-weight:600;line-height:1.15;color:{INK};margin-top:10px">Papageno &amp; Papagena</div>
<div class="kr" style="font-size:36px;font-weight:700;color:{BODY};margin-top:14px">「마술피리」 이중창 · with 소프라노 성주희</div></div>
<div class="note" style="right:96px;top:950px;font-size:28px;background:{INK};color:{LIGHT};transform:rotate(-2deg)">파파게노를 해 본 바리톤입니다</div>
{bar(False)}""", page="02 / 02")


def director_v2():
    """12/15 20:00 음악감독 수정본 (12/8 진요셉 요청: 바이올린 프로필 사진 교체)."""
    pid = "2026-12-15-2"
    person_slide(f"{pid}-1", "joseph-jin-violin.jpg", "50% 10%", "진요셉", "Joseph Jin", "MUSIC DIRECTOR · 음악감독",
                 "Violinist &amp; conductor · Seoul National University, Mannes School of Music<br>Music Director, Roslyn Gloria Choir since 2022<br>Carnegie Hall · Alice Tully Hall · Suntory Hall",
                 "01 / 01", dark=True, note="연습 끝나면 다과부터 챙기는 지휘자")


def all_():
    stories(); story_map(); tenor(); sopranos(); baritone(); trio(); theatre(); livestream(); message()
    dminus7(); invite_card(); director(); invitation(); english(); faq(); tomorrow()


if __name__ == "__main__":
    import sys
    for fn in (sys.argv[1:] or ["all_"]):
        globals()[fn]()
