#!/usr/bin/env python3
"""@roslynkmc 프로필 사진 시안 (1080x1080, 인스타가 원형으로 자름)."""
from build import render, star, photo, INK, CREAM, GOLD, GOLD2, PALEGOLD, LIGHT
def mark(size, fg, door):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 32 32" aria-hidden="true"><g fill="{fg}">'
            '<rect x="14.6" y="3" width="2.8" height="7"/><rect x="12.5" y="5" width="7" height="2.2"/>'
            '<path d="M16 10l8 7H8z"/><rect x="10" y="17" width="12" height="10"/></g>'
            f'<rect x="14" y="20" width="4" height="7" rx="2" fill="{door}"/></svg>')
C = lambda inner: f'<div class="abs" style="inset:0;display:flex;align-items:center;justify-content:center">{inner}</div>'
S = dict(w=1080, h=1080)
# A 네이비 + 금색 교회 마크 (웹사이트 파비콘과 같은 모양) + 얇은 금색 원
render("profile-A", C(f'<div style="width:960px;height:960px;border-radius:50%;border:5px solid rgba(242,217,166,.5);display:flex;align-items:center;justify-content:center;padding-bottom:40px">{mark(900, PALEGOLD, INK)}</div>'), bg=INK, **S)
# B 크림 + 네이비 교회 마크 + 금색 별
render("profile-B", C(f'<div style="position:relative">{mark(600, INK, CREAM)}<div class="abs" style="right:-40px;top:-10px">{star(150, GOLD2)}</div></div>'), bg=CREAM, **S)
# C 네이비 + 골드 이니셜 R + 별 (모노그램)
render("profile-C", C(f'<div style="position:relative"><div class="en" style="font-size:760px;font-weight:600;line-height:1;color:{PALEGOLD};margin-top:-60px">R</div><div class="abs" style="right:-70px;top:40px">{star(170, GOLD2)}</div></div>'), bg=INK, **S)
# D 눈 덮인 교회 실사진 (종탑 중심)
render("profile-D", photo('church-snow.jpg', 0, 0, 1080, 1080, '32% 30%') + '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(30,34,68,.15),rgba(30,34,68,.35))"></div>', bg=INK, **S)
