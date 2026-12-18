#!/usr/bin/env python3
"""Compose a quiet koi pond around the daily koi animation."""
import base64
from pathlib import Path
gif = base64.b64encode(Path("koi/koi.gif").read_bytes()).decode()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300">
<defs><linearGradient id="water" x2="0" y2="1"><stop stop-color="#176f77"/><stop offset="1" stop-color="#092f49"/></linearGradient><radialGradient id="light"><stop stop-color="#8bd8ce" stop-opacity=".28"/><stop offset="1" stop-color="#8bd8ce" stop-opacity="0"/></radialGradient><clipPath id="clip"><rect width="1000" height="300" rx="18"/></clipPath></defs>
<g clip-path="url(#clip)"><rect width="1000" height="300" fill="url(#water)"/><ellipse cx="500" cy="140" rx="410" ry="190" fill="url(#light)"/>
<g fill="none" stroke="#b4e9df" stroke-width="1.5" opacity=".4"><path d="M80 95q45-12 90 0t90 0"/><path d="M690 220q50-14 100 0t100 0"/><path d="M360 52q34-9 68 0t68 0"/></g>
<g fill="#2f8f4e" stroke="#174e38" stroke-width="2"><path d="M75 300Q100 210 135 160Q154 225 75 300Z"/><path d="M105 300Q145 215 190 185Q180 255 105 300Z"/><path d="M925 300Q890 215 855 160Q836 225 925 300Z"/><path d="M895 300Q855 215 810 185Q820 255 895 300Z"/></g>
<g fill="#ffb3cc" stroke="#fff" stroke-opacity=".4"><circle cx="135" cy="160" r="9"/><circle cx="855" cy="160" r="9"/></g>
<image x="350" y="20" width="300" height="260" href="data:image/gif;base64,{gif}"/>
<g fill="none" stroke="#e8fbff" stroke-width="1.5" opacity=".55"><ellipse cx="265" cy="95" rx="28" ry="8"><animate attributeName="rx" values="3;28;3" dur="6s" repeatCount="indefinite"/></ellipse><ellipse cx="755" cy="205" rx="34" ry="10"><animate attributeName="rx" values="3;34;3" dur="7s" begin="2s" repeatCount="indefinite"/></ellipse></g></g>
<rect x="1.5" y="1.5" width="997" height="297" rx="17" fill="none" stroke="#FFD400" stroke-width="3"/></svg>'''
Path("assets/pond.svg").write_text(svg)
