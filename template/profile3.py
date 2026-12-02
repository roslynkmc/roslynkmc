#!/usr/bin/env python3
"""@roslynkmc 프로필 사진 v3: 고급스럽고 심플하게 (얇은 명조, 단색, 넓은 자간)."""
from build import render, INK
S = dict(w=1080, h=1080)
DEEP = "#171A33"; GOLDL = "#D9BC86"; IVORY = "#F7F3EC"; NAVY = "#1E2244"
def two(c, bg_line):
    return ('<div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
            f'<div class="kr" style="font-size:180px;font-weight:500;letter-spacing:.14em;margin-right:-.14em;color:{c};line-height:1.2">로즐린</div>'
            f'<div style="width:120px;height:2px;background:{bg_line};margin:38px 0 40px"></div>'
            f'<div class="kr" style="font-size:118px;font-weight:500;letter-spacing:.22em;margin-right:-.22em;color:{c};line-height:1.2">한인교회</div></div>')
render("profile3-A", two(GOLDL, "rgba(217,188,134,.7)"), bg=DEEP, **S)
render("profile3-B", two(NAVY, "rgba(30,34,68,.45)"), bg=IVORY, **S)
render("profile3-C", '<div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
       f'<div class="kr" style="font-size:236px;font-weight:500;letter-spacing:.06em;margin-right:-.06em;color:{IVORY};line-height:1.15">로즐린</div>'
       f'<div class="kr" style="font-size:74px;font-weight:500;letter-spacing:.6em;margin-right:-.6em;color:{GOLDL};margin-top:34px">한인교회</div></div>', bg=DEEP, **S)
