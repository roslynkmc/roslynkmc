#!/usr/bin/env python3
"""비서 관제탑 페이지 생성기. 사용: python3 tower.py data.json out.html
data.json: {"updated","system":[{name,state(ok|warn|bad),note}],"todo":[{who,what,where,link,urgency(high|mid|low)}],
 "schedule":[{when,acct,title,state}],"routines":[{name,when,home,state,note}],"sessions":[{title,state,next,where}],"log":[str]}"""
import json, sys, html
d = json.load(open(sys.argv[1], encoding="utf-8")); E = lambda s: html.escape(str(s or ""))
def chip(s):
    m = {"ok": "정상", "warn": "주의", "bad": "막힘", "high": "급함", "mid": "이번 주", "low": "여유", "on": "켜짐", "off": "꺼짐",
         "wait": "자료 대기", "scheduled": "예약됨", "done": "완료", "blocked": "답 필요", "working": "작업 중", "ready": "검토"}
    return f'<span class="chip {E(s)}">{E(m.get(s, s))}</span>'
sys_rows = "".join(f'<div class="sys"><div class="dot {E(x["state"])}"></div><div><b>{E(x["name"])}</b><p>{E(x["note"])}</p></div></div>' for x in d["system"])
todo = "".join(f'<li class="{E(t["urgency"])}">{chip(t["urgency"])}<div><b>{E(t["what"])}</b><p>{E(t["where"])}{(" · <a href=" + chr(34) + E(t["link"]) + chr(34) + ">열기</a>") if t.get("link") else ""}</p></div></li>' for t in d["todo"])
sched = "".join(f'<tr><td class="when">{E(s["when"])}</td><td><span class="acct {E(s["acct"])}">{E(s["acct"])}</span></td><td>{E(s["title"])}</td><td>{chip(s["state"])}</td></tr>' for s in d["schedule"])
rout = "".join(f'<tr><td><b>{E(r["name"])}</b><p class="sub">{E(r["note"])}</p></td><td class="when">{E(r["when"])}</td><td>{E(r["home"])}</td><td>{chip(r["state"])}</td></tr>' for r in d["routines"])
sess = "".join(f'<tr><td><b>{E(s["title"])}</b><p class="sub">{E(s["where"])}</p></td><td>{chip(s["state"])}</td><td>{E(s["next"])}</td></tr>' for s in d["sessions"])
log = "".join(f"<li>{E(x)}</li>" for x in d.get("log", []))
n_high = sum(1 for t in d["todo"] if t["urgency"] == "high")
page = f"""<title>비서 관제탑</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;600;700&family=Noto+Serif+KR:wght@600;700&display=swap" rel="stylesheet">
<style>
/* VOICE work: 요셉 님 비서 운영 상황판
   IDEA 공연장 무대감독 콘솔 — 지금 결정할 것, 오늘 큐, 장비(루틴) 상태
   PICTURE 상단 '지금 할 일' 큐와 시스템 신호등
   COLOUR 종이 흰색, 잉크, 신호색 3개(초록·호박·빨강) + 로즐린 골드 포인트
   TYPE Noto Serif KR 제목 + Noto Sans KR 본문
   LAYOUT 노트북: 할 일 | 신호등 2열, 아래 표 / 휴대폰: 1열 */
:root{{color-scheme:light dark;--bg:light-dark(#faf8f4,#121317);--card:light-dark(#fff,#1b1d23);--ink:light-dark(#1e2244,#eceaf2);--mute:light-dark(#5d6078,#a3a6b8);--line:light-dark(#e6e1d8,#2c2f38);--gold:light-dark(#a9742e,#d9b072);--ok:#2f8f5b;--warn:#c98a12;--bad:#c4402f}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 "Noto Sans KR",system-ui,sans-serif;overflow-x:clip}}
.wrap{{max-width:1180px;margin:0 auto;padding:28px max(5vw,16px,env(safe-area-inset-left,0px)) 56px max(5vw,16px,env(safe-area-inset-right,0px))}}
h1{{font-family:"Noto Serif KR",serif;font-size:clamp(28px,4vw,40px);line-height:1.1;letter-spacing:-.02em;margin:0}}
.top{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px 20px;margin-bottom:22px}}
.top p{{margin:4px 0 0;color:var(--mute)}}
.big{{font-family:"Noto Serif KR",serif;font-size:44px;font-weight:700;color:var(--bad);line-height:1}}
.grid{{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:20px}}
@media(max-width:820px){{.grid{{grid-template-columns:1fr}}}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px}}
h2{{font-family:"Noto Serif KR",serif;font-size:19px;margin:0 0 12px}}
ul.todo{{list-style:none;margin:0;padding:0}}
ul.todo li{{display:flex;gap:12px;align-items:flex-start;padding:11px 0;border-top:1px solid var(--line)}}
ul.todo li:first-child{{border-top:0}}
ul.todo b{{font-weight:600}} ul.todo p,.sys p,.sub{{margin:2px 0 0;color:var(--mute);font-size:13px}}
a{{color:var(--gold)}}
.chip{{display:inline-block;flex:none;font-size:12px;font-weight:700;padding:3px 9px;border-radius:999px;white-space:nowrap;background:color-mix(in srgb,var(--mute) 16%,transparent);color:var(--mute)}}
.chip.high,.chip.bad,.chip.blocked{{background:color-mix(in srgb,var(--bad) 16%,transparent);color:var(--bad)}}
.chip.mid,.chip.warn,.chip.wait{{background:color-mix(in srgb,var(--warn) 18%,transparent);color:var(--warn)}}
.chip.ok,.chip.on,.chip.done,.chip.scheduled{{background:color-mix(in srgb,var(--ok) 16%,transparent);color:var(--ok)}}
.sys{{display:flex;gap:12px;padding:10px 0;border-top:1px solid var(--line)}} .sys:first-of-type{{border-top:0}}
.dot{{width:12px;height:12px;border-radius:50%;margin-top:5px;flex:none;background:var(--mute)}} .dot.ok{{background:var(--ok)}} .dot.warn{{background:var(--warn)}} .dot.bad{{background:var(--bad)}}
section{{margin-top:20px}}
.scroll{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:14px}}
th{{text-align:left;font-size:12px;color:var(--mute);font-weight:600;padding:6px 10px;border-bottom:1px solid var(--line)}}
td{{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}}
td.when{{white-space:nowrap;font-variant-numeric:tabular-nums;color:var(--mute)}}
.acct{{font-size:12px;font-weight:700;padding:2px 8px;border-radius:6px;white-space:nowrap;background:color-mix(in srgb,var(--gold) 16%,transparent);color:var(--gold)}}
.acct.메누하{{background:color-mix(in srgb,#e4572e 16%,transparent);color:#d1502a}}
ul.log{{margin:0;padding-left:18px;color:var(--mute);font-size:13px}}
@media(max-width:600px){{td,th{{padding:8px 6px}}table{{font-size:13px}}}}
@media print{{@page{{size:letter;margin:12mm}}:root{{color-scheme:light}}body{{background:#fff;font-size:12px}}.grid{{display:block}}.card{{break-inside:auto;box-shadow:none;margin:0 0 10px;padding:12px 14px}}section{{margin-top:10px}}h2{{break-after:avoid;font-size:15px;margin:0 0 6px}}td,th{{padding-top:4px!important;padding-bottom:4px!important}}td small,td p,.todo p{{margin:0}}.scroll{{overflow:visible}}tr{{break-inside:avoid}}a{{color:inherit}}}}
</style>
<div class="wrap">
<div class="top"><div><h1>비서 관제탑</h1><p>최근 갱신 {E(d["updated"])} · 매일 오전 8:45 · 오후 6:45 자동 갱신</p></div>
<div style="text-align:right"><div class="big">{n_high}</div><p style="margin:0;color:var(--mute)">급한 결정</p></div></div>
<div class="grid">
<div class="card"><h2>지금 요셉 님이 할 일</h2><ul class="todo">{todo}</ul></div>
<div class="card"><h2>시스템 신호등</h2>{sys_rows}</div>
</div>
<section class="card"><h2>다가오는 게시 (7일)</h2><div class="scroll"><table><thead><tr><th>언제(뉴욕)</th><th>계정</th><th>게시물</th><th>상태</th></tr></thead><tbody>{sched}</tbody></table></div></section>
<section class="card"><h2>자동 루틴</h2><div class="scroll"><table><thead><tr><th>루틴</th><th>언제</th><th>어디서</th><th>상태</th></tr></thead><tbody>{rout}</tbody></table></div></section>
<section class="card"><h2>세션 현황</h2><div class="scroll"><table><thead><tr><th>세션</th><th>상태</th><th>다음 할 일</th></tr></thead><tbody>{sess}</tbody></table></div></section>
<section class="card"><h2>관제탑이 처리한 일</h2><ul class="log">{log}</ul></section>
</div>"""
open(sys.argv[2], "w", encoding="utf-8").write(page)
print("ok")
