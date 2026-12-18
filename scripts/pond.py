#!/usr/bin/env python3
"""Compose the koi animation into Oishi's own after-school garden pond scene."""
import base64
from pathlib import Path

gif = base64.b64encode(Path("koi/koi.gif").read_bytes()).decode()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="250" viewBox="0 0 1000 250">
<defs>
 <linearGradient id="water" x2="0" y2="1"><stop stop-color="#7db9a2"/><stop offset="1" stop-color="#275e61"/></linearGradient>
 <pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" opacity=".18"/></pattern>
 <clipPath id="clip"><rect x="7" y="7" width="986" height="236" rx="10"/></clipPath>
</defs>
<rect width="1000" height="250" rx="14" fill="#fff4d6"/>
<g clip-path="url(#clip)">
 <rect x="7" y="7" width="986" height="236" fill="url(#water)"/><rect x="7" y="7" width="986" height="236" fill="url(#dots)"/>
 <g fill="#2f7550" stroke="#174e38" stroke-width="2"><path d="M20 243Q48 148 91 117Q91 189 20 243ZM42 243Q99 161 145 155Q125 214 42 243ZM970 243Q927 148 884 117Q884 189 970 243ZM948 243Q891 161 845 155Q865 214 948 243Z"/></g>
 <g fill="#ffd66b"><circle cx="86" cy="130" r="8"/><circle cx="912" cy="129" r="8"/><circle cx="128" cy="165" r="6"/><circle cx="870" cy="165" r="6"/></g>
 <g fill="none" stroke="#d7f0d8" opacity=".55" stroke-width="2"><path d="M210 70q50-12 100 0t100 0M620 185q45-10 90 0t90 0"/></g>
 <image x="340" y="5" width="320" height="235" href="data:image/gif;base64,{gif}"/>
 <g fill="none" stroke="#e8fbff" stroke-width="1.5" opacity=".45"><ellipse cx="265" cy="95" rx="28" ry="8"><animate attributeName="rx" values="3;28;3" dur="6s" repeatCount="indefinite"/></ellipse><ellipse cx="755" cy="205" rx="34" ry="10"><animate attributeName="rx" values="3;34;3" dur="7s" begin="2s" repeatCount="indefinite"/></ellipse></g>
</g>
<g font-family="monospace" font-weight="bold" fill="#275e61" letter-spacing="3"><text x="26" y="35" font-size="12">THE AFTER-SCHOOL POND CLUB</text><text x="824" y="229" font-size="10">EST. OISHI</text></g>
<rect x="7" y="7" width="986" height="236" rx="10" fill="none" stroke="#f7c83f" stroke-width="3"/>
</svg>'''
Path("assets/pond.svg").write_text(svg)
