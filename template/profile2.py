#!/usr/bin/env python3
"""@roslynkmc 프로필 사진 v2: 로고 없이 교회 이름만 (1080x1080, 원형 크롭 기준)."""
from build import render, INK, CREAM, GOLD, PALEGOLD, LIGHT
S = dict(w=1080, h=1080)
def name(top, bottom, c1, c2, en=None, ce=None, ring=None):
    r = f'<div class="abs" style="left:60px;top:60px;width:960px;height:960px;border-radius:50%;border:5px solid {ring}"></div>' if ring else ""
    e = f'<div class="en" style="font-size:58px;font-weight:600;letter-spacing:.22em;color:{ce};margin-top:34px">{en}</div>' if en else ""
    return (r + '<div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
            f'<div class="kr" style="font-size:230px;font-weight:900;line-height:1.1;color:{c1};letter-spacing:-.02em">{top}</div>'
            f'<div class="kr" style="font-size:150px;font-weight:700;line-height:1.15;color:{c2};letter-spacing:.02em">{bottom}</div>{e}</div>')
render("profile2-A", name("로즐린", "한인교회", LIGHT, PALEGOLD, "ROSLYN KMC", PALEGOLD, "rgba(242,217,166,.45)"), bg=INK, **S)
render("profile2-B", name("로즐린", "한인교회", INK, GOLD, "ROSLYN KMC", GOLD, "rgba(169,116,46,.45)"), bg=CREAM, **S)
render("profile2-C", name("로즐린", "한인교회", PALEGOLD, LIGHT), bg=INK, **S)
