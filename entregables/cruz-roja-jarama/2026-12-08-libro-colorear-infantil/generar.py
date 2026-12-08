import math, sys, os
OUT = sys.argv[1]
W, H = 800, 1131
FONT = "'Arial Rounded MT Bold','Arial Black','Inter','DejaVu Sans',sans-serif"

def star(cx, cy, r, ri=None):
    ri = ri or r * 0.45
    pts = []
    for i in range(10):
        a = -math.pi/2 + i * math.pi/5
        rr = r if i % 2 == 0 else ri
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}"/>'

def heart(cx, cy, s):
    # heart roughly 2s wide, top at cy - 0.9s, tip at cy + s
    def p(x, y): return f"{cx+x*s:.1f},{cy+y*s:.1f}"
    return (f'<path d="M{p(0,1)} C{p(-1,0.35)} {p(-1.15,-0.55)} {p(-0.55,-0.75)} '
            f'C{p(-0.25,-0.85)} {p(-0.05,-0.65)} {p(0,-0.45)} '
            f'C{p(0.05,-0.65)} {p(0.25,-0.85)} {p(0.55,-0.75)} '
            f'C{p(1.15,-0.55)} {p(1,0.35)} {p(0,1)} Z"/>')

def cloud(x, y, s=1):
    return (f'<path transform="translate({x},{y}) scale({s})" d="M-80,20 C-110,20 -110,-20 -78,-22 '
            'C-75,-55 -30,-60 -15,-38 C0,-70 55,-65 58,-28 C90,-30 100,20 70,20 Z"/>')

def flower(x, y, r=14):
    petals = "".join(f'<circle cx="{x+r*1.5*math.cos(a):.1f}" cy="{y+r*1.5*math.sin(a):.1f}" r="{r}"/>'
                     for a in [i*2*math.pi/5 - math.pi/2 for i in range(5)])
    return (f'<path d="M{x},{y+r} Q{x+6},{y+60} {x},{y+80}" fill="none"/>'
            f'<path d="M{x+3},{y+55} q22,-18 30,-4 q-14,12 -30,4z"/>' + petals + f'<circle cx="{x}" cy="{y}" r="{r*0.9}"/>')

def page(title, body, tip, title_size=70):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="210mm" height="297mm">
<rect width="{W}" height="{H}" fill="#fff"/>
<g fill="#fff" stroke="#000" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
<rect x="22" y="22" width="{W-44}" height="{H-44}" rx="40" fill="none" stroke-width="5"/>
<text x="{W/2}" y="128" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="{title_size}" stroke-width="4" letter-spacing="2">{title}</text>
{body}
</g>
<g font-family="{FONT}" fill="#000">
<text x="70" y="1025" font-size="28" font-weight="700">Me llamo: ________________________</text>
<text x="{W/2}" y="1064" text-anchor="middle" font-size="17">{tip[0]}</text>
<text x="{W/2}" y="1086" text-anchor="middle" font-size="17">{tip[1]}</text>
</g>
</svg>'''

# ---------- Página 1: 112 ----------
p1 = f'''
{cloud(660, 240, 0.9)}
<path d="M40,935 Q200,915 400,935 T760,930" fill="none"/>
{flower(640, 860)}{flower(720, 880, 11)}{flower(90, 880, 11)}
<!-- bocadillo -->
<path d="M120,180 h300 a40,40 0 0 1 40,40 v40 a40,40 0 0 1 -40,40 h-110 l-30,40 l-5,-40 h-155 a40,40 0 0 1 -40,-40 v-40 a40,40 0 0 1 40,-40 z"/>
<text x="270" y="255" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="36" fill="#000" stroke="none">¡Necesito ayuda!</text>
<!-- teléfono -->
<rect x="440" y="330" width="240" height="430" rx="36"/>
<rect x="465" y="390" width="190" height="280" rx="14"/>
<rect x="525" y="355" width="70" height="12" rx="6"/>
<circle cx="560" cy="715" r="22"/>
<text x="560" y="565" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="104" stroke-width="5">112</text>
<!-- niña/niño -->
<circle cx="190" cy="445" r="17"/><circle cx="350" cy="445" r="17"/>
<rect x="250" y="505" width="40" height="40" rx="8"/>
<circle cx="270" cy="430" r="85"/>
<path d="M186,425 C175,330 255,318 270,348 C292,312 372,330 354,425 C340,385 305,372 272,390 C240,372 202,385 186,425 Z"/>
<circle cx="240" cy="440" r="8" fill="#000"/><circle cx="300" cy="440" r="8" fill="#000"/>
<path d="M238,474 Q270,505 302,474" fill="none"/>
<circle cx="215" cy="470" r="12" stroke-width="3"/><circle cx="325" cy="470" r="12" stroke-width="3"/>
<rect x="198" y="760" width="68" height="150" rx="14"/><rect x="274" y="760" width="68" height="150" rx="14"/>
<ellipse cx="225" cy="918" rx="48" ry="22"/><ellipse cx="318" cy="918" rx="48" ry="22"/>
<path d="M195,560 Q205,532 270,532 Q335,532 345,560 L365,770 L175,770 Z"/>
{star(270, 655, 45)}
<path d="M200,572 Q150,640 158,735 L192,735 Q188,655 220,605 Z"/>
<circle cx="175" cy="752" r="22"/>
<path d="M338,572 Q400,555 450,575 L446,615 Q395,600 342,622 Z"/>
<circle cx="458" cy="595" r="24"/>
'''

# ---------- Página 2: botiquín ----------
def tirita(cx, cy, ang):
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="3" fill="#000" stroke="none"/>' for dx in (-70, -55, 55, 70) for dy in (-10, 10))
    return (f'<g transform="translate({cx},{cy}) rotate({ang})"><rect x="-95" y="-32" width="190" height="64" rx="32"/>'
            f'<rect x="-32" y="-24" width="64" height="48" rx="8"/>{dots}</g>')

p2 = f'''
{star(90, 210, 28)}{star(710, 215, 22)}{star(700, 330, 14)}{star(110, 340, 14)}
<!-- asa -->
<path fill-rule="evenodd" d="M330,375 v-50 a30,30 0 0 1 30,-30 h80 a30,30 0 0 1 30,30 v50 z M358,375 v-38 a12,12 0 0 1 12,-12 h60 a12,12 0 0 1 12,12 v38 z"/>
<!-- caja -->
<rect x="205" y="370" width="390" height="310" rx="32"/>
<path d="M205,435 H595" fill="none"/>
<rect x="250" y="418" width="44" height="34" rx="8"/><rect x="506" y="418" width="44" height="34" rx="8"/>
{heart(400, 560, 82)}
<!-- suero -->
<rect x="58" y="430" width="90" height="185" rx="18"/>
<rect x="80" y="400" width="46" height="36" rx="6"/>
<rect x="74" y="378" width="58" height="26" rx="6"/>
<rect x="72" y="490" width="62" height="70" rx="8"/>
<!-- termómetro -->
<g transform="translate(690,505) rotate(10)">
<path d="M-10,60 L-6,120 Q0,130 6,120 L10,60 Z"/>
<rect x="-32" y="-110" width="64" height="175" rx="26"/>
<rect x="-20" y="-85" width="40" height="55" rx="6"/>
<circle cx="0" cy="20" r="13"/>
</g>
<!-- tirita, venda, gasas -->
{tirita(170, 800, -18)}
<g transform="translate(400,805)">
<path d="M10,-60 h120 v40 h-120 z"/>
<circle cx="0" cy="0" r="66"/><circle cx="0" cy="0" r="40" fill="none" stroke-width="4"/><circle cx="0" cy="0" r="18"/>
</g>
<g transform="translate(640,800) rotate(8)">
<rect x="-62" y="-62" width="124" height="124" rx="10"/>
<path d="M-62,-20 h124 M-62,20 h124 M-20,-62 v124 M20,-62 v124" fill="none" stroke-width="3"/>
</g>
<g font-family="{FONT}" font-weight="700" font-size="30" fill="#000" stroke="none" text-anchor="middle">
<text x="103" y="660">suero</text><text x="688" y="660" font-size="26">termómetro</text>
<text x="170" y="905">tirita</text><text x="440" y="905">venda</text><text x="640" y="905">gasas</text>
</g>
'''

# ---------- Página 3: héroe ----------
p3 = f'''
{star(100, 220, 32)}{star(700, 230, 26)}{star(130, 420, 18)}{star(560, 290, 20)}{star(90, 700, 22)}{star(715, 690, 28)}
<!-- capa -->
<path d="M285,505 Q170,660 210,840 Q300,800 400,840 Q500,800 590,840 Q630,660 515,505 Z"/>
<!-- piernas -->
<rect x="340" y="730" width="50" height="140" rx="16"/><rect x="410" y="730" width="50" height="140" rx="16"/>
<ellipse cx="352" cy="878" rx="50" ry="22"/><ellipse cx="448" cy="878" rx="50" ry="22"/>
<!-- brazo levantado -->
<path d="M240,520 Q190,430 205,330 L240,325 Q235,420 282,485 Z"/>
<circle cx="222" cy="315" r="30"/>
<!-- brazo en jarra -->
<path d="M555,560 Q630,545 655,470 L688,482 Q665,580 565,605 Z"/>
<circle cx="675" cy="458" r="30"/>
<!-- corazón -->
{heart(400, 560, 200)}
<!-- antifaz -->
<path d="M300,500 Q330,465 380,485 Q400,495 420,485 Q470,465 500,500 Q490,545 440,535 Q400,525 360,535 Q310,545 300,500 Z"/>
<ellipse cx="350" cy="505" rx="18" ry="14" fill="#fff"/><ellipse cx="450" cy="505" rx="18" ry="14" fill="#fff"/>
<circle cx="353" cy="507" r="7" fill="#000"/><circle cx="447" cy="507" r="7" fill="#000"/>
<path d="M350,590 Q400,640 450,590" fill="none"/>
<circle cx="305" cy="580" r="16" stroke-width="3"/><circle cx="495" cy="580" r="16" stroke-width="3"/>
{star(400, 680, 36)}
<g font-family="{FONT}" font-weight="700" font-size="30" fill="#000" stroke="none" text-anchor="middle">
<text x="400" y="942">Si alguien se hace daño, aviso a un adulto</text>
<text x="400" y="980">y, si hace falta, llamamos al 112.</text>
</g>
'''

pages = [
    ("pagina-1-llamo-al-112", "¡Sé llamar al 112!", p1,
     ("Para mayores: en una emergencia se llama al 112, que es gratuito.", "Solo en emergencias de verdad, nunca para jugar. Enseñadle a decir dónde está.")),
    ("pagina-2-mi-botiquin", "Mi botiquín", p2,
     ("Para mayores: guardad el botiquín en un sitio conocido", "y fuera del alcance de los más pequeños.")),
    ("pagina-3-pequenos-heroes", "¡Pequeños héroes!", p3,
     ("Para mayores: ayudar empieza por pedir ayuda.", "Practicad juntos qué decir, sin marcar de verdad.")),
]
for slug, t, b, tip in pages:
    with open(os.path.join(OUT, slug + ".svg"), "w") as f:
        f.write(page(t, b, tip))
print("ok")
