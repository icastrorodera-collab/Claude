"""Componentes vectoriales (línea para colorear o color para la cubierta)."""
import math

PALETA = None  # None = modo colorear (todo blanco); dict = modo color

def col(name):
    if PALETA is None:
        return "#fff"
    return PALETA.get(name, "#fff")

def g(content, x=0, y=0, s=1, rot=0, extra=""):
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({s})" {extra}>{content}</g>'

def blob(circles, fill_name, sw=6):
    """Silueta unida de varios círculos (nubes, copas de árbol, arbustos)."""
    out = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="{sw*2}"/>' for cx, cy, r in circles)
    out += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="none" fill="{col(fill_name)}"/>' for cx, cy, r in circles)
    return f'<g fill="{col(fill_name)}">{out}</g>'

def star(cx, cy, r, name="star"):
    pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5
        rr = r if i % 2 == 0 else r*0.45
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon fill="{col(name)}" points="{" ".join(pts)}"/>'

def heart(cx, cy, s, name="heart"):
    def p(x, y): return f"{cx+x*s:.1f},{cy+y*s:.1f}"
    return (f'<path fill="{col(name)}" d="M{p(0,1)} C{p(-1,0.35)} {p(-1.15,-0.55)} {p(-0.55,-0.75)} '
            f'C{p(-0.25,-0.85)} {p(-0.05,-0.65)} {p(0,-0.45)} C{p(0.05,-0.65)} {p(0.25,-0.85)} {p(0.55,-0.75)} '
            f'C{p(1.15,-0.55)} {p(1,0.35)} {p(0,1)} Z"/>')

def cloud(x, y, s=1):
    return g(blob([(-60, 0, 35), (-15, -25, 45), (40, -10, 40), (75, 10, 28), (10, 10, 38)], "cloud"), x, y, s)

def bird(x, y, s=1):
    return g('<path d="M-20,0 Q-10,-12 0,0 Q10,-12 20,0" fill="none" stroke-width="4"/>', x, y, s)

def flower(x, y, r=12):
    petals = "".join(f'<circle cx="{x+r*1.5*math.cos(a):.1f}" cy="{y+r*1.5*math.sin(a):.1f}" r="{r}" fill="{col("petal")}"/>'
                     for a in [i*2*math.pi/5 - math.pi/2 for i in range(5)])
    return (f'<path d="M{x},{y+r} Q{x+6},{y+50} {x},{y+70}" fill="none" stroke-width="4"/>'
            f'<path fill="{col("leaf")}" d="M{x+3},{y+45} q20,-16 28,-4 q-13,11 -28,4z" stroke-width="4"/>' + petals +
            f'<circle cx="{x}" cy="{y}" r="{r*0.9}" fill="{col("petalc")}"/>')

def tree(x, y, s=1):
    c = f'<rect x="-14" y="-140" width="28" height="140" rx="8" fill="{col("trunk")}"/>'
    c += blob([(-50, -170, 50), (45, -170, 50), (0, -220, 60), (0, -160, 55), (-20, -205, 45), (30, -205, 45)], "leaf")
    return g(c, x, y, s)

def bush(x, y, s=1):
    return g(blob([(-40, -25, 32), (0, -40, 40), (42, -25, 32)], "leaf") +
             f'<path d="M-72,0 H74" stroke-width="6"/>', x, y, s)

def sun(x, y, r=60):
    rays = "".join(f'<path d="M{x+r*1.3*math.cos(a):.1f},{y+r*1.3*math.sin(a):.1f} L{x+r*1.75*math.cos(a):.1f},{y+r*1.75*math.sin(a):.1f}" stroke-width="{max(2.5, r/10):.1f}"/>'
                   for a in [i*math.pi/6 for i in range(12)])
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col("sun")}"/>'

# ---------------- personajes ----------------
def teo(x, y, s=1, item="sketch", beret=True, arm_r="down"):
    c = []
    c.append(f'<rect x="-38" y="-112" width="32" height="104" rx="10" fill="{col("skin")}"/>'
             f'<rect x="6" y="-112" width="32" height="104" rx="10" fill="{col("skin")}"/>')
    c.append(f'<ellipse cx="-26" cy="-8" rx="30" ry="14" fill="{col("shoe")}"/><ellipse cx="26" cy="-8" rx="30" ry="14" fill="{col("shoe")}"/>')
    c.append(f'<path fill="{col("shorts")}" d="M-48,-152 L48,-152 L50,-96 L4,-96 L0,-118 L-4,-96 L-50,-96 Z"/>')
    # brazos detrás del cuerpo
    c.append(f'<path fill="{col("shirt")}" d="M-46,-232 Q-82,-195 -74,-150 L-56,-150 Q-62,-188 -36,-214 Z"/>'
             f'<circle cx="-65" cy="-140" r="13" fill="{col("skin")}"/>')
    if arm_r == "up":
        c.append(f'<path fill="{col("shirt")}" d="M44,-232 Q90,-252 102,-292 L86,-300 Q74,-262 38,-212 Z"/>')
    else:
        c.append(f'<path fill="{col("shirt")}" d="M46,-232 Q82,-195 74,-150 L56,-150 Q62,-188 36,-214 Z"/>')
    c.append(f'<path fill="{col("shirt")}" d="M-50,-238 Q0,-252 50,-238 L56,-148 L-56,-148 Z"/>')
    for yy in (-222, -204, -186, -168):
        c.append(f'<path d="M-52,{yy} H52" stroke-width="4" fill="none" stroke="{col("stripe") if PALETA else "#000"}"/>')
    c.append(f'<rect x="-10" y="-262" width="20" height="26" rx="5" fill="{col("skin")}"/>')
    c.append(f'<circle cx="-55" cy="-300" r="11" fill="{col("skin")}"/><circle cx="55" cy="-300" r="11" fill="{col("skin")}"/>')
    c.append(f'<circle cx="0" cy="-305" r="55" fill="{col("skin")}"/>')
    c.append(f'<path fill="{col("hair")}" d="M-56,-305 C-62,-372 62,-378 56,-305 C46,-338 20,-344 0,-334 C-20,-348 -46,-340 -56,-305 Z"/>')
    if beret:
        c.append(f'<ellipse cx="4" cy="-352" rx="54" ry="17" transform="rotate(-10 4 -352)" fill="{col("beret")}"/>'
                 f'<path d="M4,-369 l3,-12" stroke-width="6"/>')
    c.append('<circle cx="-20" cy="-302" r="6" fill="#000"/><circle cx="20" cy="-302" r="6" fill="#000"/>')
    c.append('<path d="M-5,-290 q5,6 10,0" fill="none" stroke-width="4"/>')
    c.append('<path d="M-20,-276 Q0,-260 20,-276" fill="none" stroke-width="5"/>')
    c.append(f'<circle cx="-36" cy="-282" r="9" stroke-width="3" fill="{col("cheek")}"/><circle cx="36" cy="-282" r="9" stroke-width="3" fill="{col("cheek")}"/>')
    if arm_r == "up":
        c.append(f'<circle cx="96" cy="-304" r="14" fill="{col("skin")}"/>')
        if item == "brush":
            c.append(f'<path d="M98,-310 L124,-368" stroke-width="7" stroke-linecap="round"/>'
                     f'<path d="M98,-310 L124,-368" stroke-width="2" stroke="{col("brush")}"/>'
                     f'<path fill="{col("paint")}" d="M120,-366 q8,-20 12,-24 q2,12 -4,28 z"/>')
    else:
        if item == "sketch":
            c.append(f'<rect x="44" y="-190" width="62" height="80" rx="5" transform="rotate(-8 75 -150)" fill="{col("paper")}"/>'
                     f'<path d="M50,-188 h50" transform="rotate(-8 75 -150)" stroke-dasharray="4 7" stroke-width="5"/>')
        c.append(f'<circle cx="65" cy="-140" r="13" fill="{col("skin")}"/>')
    if item == "palette":
        c.append(f'<path fill="{col("palette")}" d="M-130,-150 C-140,-190 -70,-200 -50,-170 C-40,-150 -60,-145 -70,-140 C-80,-135 -70,-115 -95,-115 C-120,-115 -125,-130 -130,-150 Z"/>'
                 f'<circle cx="-110" cy="-168" r="7" fill="{col("p1")}" stroke-width="3"/><circle cx="-88" cy="-178" r="7" fill="{col("p2")}" stroke-width="3"/>'
                 f'<circle cx="-68" cy="-172" r="7" fill="{col("p3")}" stroke-width="3"/><circle cx="-112" cy="-140" r="7" fill="{col("p4")}" stroke-width="3"/>'
                 f'<circle cx="-65" cy="-140" r="13" fill="{col("skin")}"/>')
    return g("".join(c), x, y, s)

def mama(x, y, s=1, pose="normal"):
    c = []
    c.append(f'<rect x="-28" y="-125" width="22" height="115" rx="8" fill="{col("skin")}"/><rect x="6" y="-125" width="22" height="115" rx="8" fill="{col("skin")}"/>')
    c.append(f'<ellipse cx="-19" cy="-8" rx="24" ry="11" fill="{col("shoe2")}"/><ellipse cx="19" cy="-8" rx="24" ry="11" fill="{col("shoe2")}"/>')
    c.append(f'<path fill="{col("hair2")}" d="M-56,-400 Q-70,-318 -46,-292 L46,-292 Q70,-318 56,-400 Z"/>')
    # brazo izquierdo (del espectador)
    c.append(f'<path fill="{col("dress")}" d="M-42,-326 Q-76,-262 -70,-202 L-54,-202 Q-58,-258 -30,-305 Z"/><circle cx="-62" cy="-193" r="11" fill="{col("skin")}"/>')
    if pose == "point":
        arm = f'<path fill="{col("dress")}" d="M40,-326 Q100,-345 142,-372 L132,-388 Q92,-362 34,-302 Z"/>'
        hand = f'<circle cx="146" cy="-382" r="11" fill="{col("skin")}"/>'
    elif pose == "shoulder":
        arm = f'<path fill="{col("dress")}" d="M40,-326 Q110,-305 132,-252 L116,-244 Q96,-290 32,-302 Z"/>'
        hand = f'<circle cx="126" cy="-240" r="11" fill="{col("skin")}"/>'
    else:
        arm = f'<path fill="{col("dress")}" d="M42,-326 Q76,-262 70,-202 L54,-202 Q58,-258 30,-305 Z"/>'
        hand = f'<circle cx="62" cy="-193" r="11" fill="{col("skin")}"/>'
    c.append(arm)
    c.append(f'<path fill="{col("dress")}" d="M-44,-332 Q0,-346 44,-332 L92,-112 Q0,-92 -92,-112 Z"/>')
    c.append(f'<path d="M-52,-245 Q0,-235 52,-245" fill="none" stroke-width="5"/>')
    if pose != "shoulder":
        c.append(f'<path d="M30,-330 L78,-210" stroke-width="5" fill="none"/><rect x="58" y="-222" width="48" height="42" rx="9" fill="{col("bag")}"/>')
    c.append(f'<rect x="-9" y="-360" width="18" height="30" rx="5" fill="{col("skin")}"/>')
    c.append(f'<circle cx="0" cy="-400" r="45" fill="{col("skin")}"/>')
    c.append(f'<path fill="{col("hair2")}" d="M-47,-400 C-44,-458 44,-458 47,-400 C28,-428 -8,-426 -47,-400 Z"/>')
    c.append(f'<path fill="{col("scarf")}" d="M-30,-338 Q0,-322 30,-338 L28,-322 Q0,-306 -28,-322 Z"/><rect x="6" y="-326" width="16" height="62" rx="5" fill="{col("scarf")}"/>')
    c.append('<circle cx="-15" cy="-402" r="5" fill="#000"/><circle cx="15" cy="-402" r="5" fill="#000"/>')
    c.append('<path d="M-14,-381 Q0,-370 14,-381" fill="none" stroke-width="5"/>')
    c.append(f'<circle cx="-28" cy="-385" r="7" stroke-width="3" fill="{col("cheek")}"/><circle cx="28" cy="-385" r="7" stroke-width="3" fill="{col("cheek")}"/>')
    c.append(hand)
    return g("".join(c), x, y, s)

def pintor(x, y, s=1):
    """El señor Pierre, pintor de la plaza (mira hacia la izquierda, hacia su caballete)."""
    c = []
    c.append(f'<rect x="-30" y="-140" width="26" height="130" rx="8" fill="{col("trousers")}"/><rect x="4" y="-140" width="26" height="130" rx="8" fill="{col("trousers")}"/>')
    c.append(f'<ellipse cx="-22" cy="-8" rx="28" ry="12" fill="{col("shoe")}"/><ellipse cx="22" cy="-8" rx="28" ry="12" fill="{col("shoe")}"/>')
    # brazo derecho (del espectador) sujeta la paleta
    c.append(f'<path fill="{col("smock")}" d="M44,-330 Q80,-270 70,-215 L52,-215 Q60,-262 32,-305 Z"/>')
    c.append(f'<path fill="{col("smock")}" d="M-48,-336 Q0,-350 48,-336 L70,-140 Q0,-125 -70,-140 Z"/>')
    c.append(f'<path d="M-35,-300 L-30,-150 M35,-300 L30,-150" stroke-width="3" fill="none"/>')
    c.append(f'<path fill="{col("palette")}" d="M40,-230 C35,-270 110,-280 128,-250 C138,-230 118,-225 108,-220 C98,-215 108,-195 83,-195 C58,-195 45,-210 40,-230 Z"/>'
             f'<circle cx="60" cy="-245" r="7" stroke-width="3" fill="{col("p1")}"/><circle cx="84" cy="-255" r="7" stroke-width="3" fill="{col("p2")}"/><circle cx="106" cy="-248" r="7" stroke-width="3" fill="{col("p3")}"/>'
             f'<circle cx="62" cy="-208" r="12" fill="{col("skin")}"/>')
    # brazo izquierdo extendido con el pincel
    c.append(f'<path fill="{col("smock")}" d="M-40,-330 Q-95,-320 -130,-292 L-120,-276 Q-88,-300 -34,-300 Z"/>'
             f'<path d="M-132,-284 L-185,-300" stroke-width="7"/><path fill="{col("paint")}" d="M-182,-296 q-16,-10 -22,-6 q8,10 22,10 z"/>'
             f'<circle cx="-130" cy="-284" r="12" fill="{col("skin")}"/>')
    c.append(f'<rect x="-10" y="-368" width="20" height="30" rx="5" fill="{col("skin")}"/>')
    c.append(f'<circle cx="0" cy="-405" r="46" fill="{col("skin")}"/>')
    c.append(f'<path fill="{col("beard")}" d="M-44,-410 Q-50,-330 0,-322 Q50,-330 44,-410 Q30,-372 0,-372 Q-30,-372 -44,-410 Z"/>')
    c.append(f'<path fill="{col("beard")}" d="M-24,-378 Q-12,-392 0,-382 Q12,-392 24,-378 Q12,-372 0,-376 Q-12,-372 -24,-378 Z"/>')
    c.append(f'<ellipse cx="0" cy="-448" rx="56" ry="18" transform="rotate(8 0 -448)" fill="{col("beret2")}"/><path d="M0,-466 l-2,-12" stroke-width="6"/>')
    c.append('<circle cx="-16" cy="-410" r="5" fill="#000"/><circle cx="16" cy="-410" r="5" fill="#000"/>')
    c.append('<path d="M-28,-424 q12,-8 22,0 M6,-424 q12,-8 22,0" fill="none" stroke-width="4"/>')
    return g("".join(c), x, y, s)

def gato(x, y, s=1):
    c = (f'<path fill="{col("cat")}" d="M30,-10 Q90,-20 70,-70 Q60,-90 75,-100" fill="none" stroke-width="10"/>'
         f'<path d="M30,-10 Q90,-20 70,-70 Q60,-90 75,-100" stroke="{col("cat")}" stroke-width="0"/>'
         f'<path fill="{col("cat")}" d="M-40,0 Q-50,-70 -15,-90 L15,-90 Q50,-70 40,0 Z"/>'
         f'<path fill="{col("cat")}" d="M-30,-120 L-34,-160 L-10,-138 L10,-138 L34,-160 L30,-120 Q35,-85 0,-82 Q-35,-85 -30,-120 Z"/>'
         '<circle cx="-12" cy="-118" r="4" fill="#000"/><circle cx="12" cy="-118" r="4" fill="#000"/>'
         '<path d="M-4,-106 l4,4 l4,-4 M-34,-106 h-18 M34,-106 h18" stroke-width="3" fill="none"/>')
    return g(c, x, y, s)

# ---------------- escenarios ----------------
def farola(x, y, s=1):
    c = (f'<rect x="-6" y="-300" width="12" height="270" fill="{col("iron")}"/>'
         f'<path fill="{col("iron")}" d="M-24,0 L24,0 L14,-42 L-14,-42 Z"/>'
         f'<rect x="-12" y="-170" width="24" height="12" rx="3" fill="{col("iron")}"/>'
         f'<path fill="{col("lamp")}" d="M-26,-348 L26,-348 L16,-300 L-16,-300 Z"/><path d="M0,-348 V-300" stroke-width="3"/>'
         f'<path fill="{col("iron")}" d="M-34,-348 L0,-378 L34,-348 Z"/><circle cx="0" cy="-386" r="7" fill="{col("iron")}"/>')
    return g(c, x, y, s)

def sacre_coeur(x, y, s=1):
    W = col("stone")
    c = []
    c.append(f'<rect x="108" y="-300" width="44" height="200" fill="{W}"/><path fill="{W}" d="M104,-300 Q130,-356 156,-300 Z"/><path d="M130,-345 V-372" stroke-width="5"/>'
             f'<rect x="122" y="-270" width="16" height="34" rx="8" fill="{W}"/>')
    for sx in (-1, 1):
        cx = sx*125
        c.append(f'<rect x="{cx-26}" y="-172" width="52" height="64" fill="{W}"/><path fill="{W}" d="M{cx-31},-172 Q{cx},-236 {cx+31},-172 Z"/>'
                 f'<rect x="{cx-6}" y="-246" width="12" height="20" fill="{W}"/><path fill="{W}" d="M{cx-8},-246 Q{cx},-262 {cx+8},-246 Z"/>')
    c.append(f'<rect x="-172" y="-110" width="344" height="110" fill="{W}"/>')
    c.append(f'<rect x="-62" y="-212" width="124" height="104" fill="{W}"/>')
    c.append('<path d="M-40,-205 V-116 M-20,-205 V-116 M0,-205 V-116 M20,-205 V-116 M40,-205 V-116" stroke-width="3"/>')
    c.append(f'<path fill="{W}" d="M-72,-212 Q-72,-300 0,-312 Q72,-300 72,-212 Z"/>')
    c.append(f'<rect x="-14" y="-346" width="28" height="36" fill="{W}"/><path fill="{W}" d="M-17,-346 Q0,-372 17,-346 Z"/><path d="M0,-370 V-392" stroke-width="5"/>')
    c.append(f'<rect x="-102" y="-112" width="204" height="112" fill="{W}"/>')
    for ax in (-62, 0, 62):
        c.append(f'<path fill="{col("door")}" d="M{ax-20},0 V-50 A20,20 0 0 1 {ax+20},-50 V0 Z"/>')
    c.append(f'<path fill="{W}" d="M-102,-112 Q-80,-150 -58,-112 Z"/><path fill="{W}" d="M58,-112 Q80,-150 102,-112 Z"/>')
    return g("".join(c), x, y, s)

def escalera(top_y, bot_y, top_w, bot_w, cx=425, n=16):
    c = [f'<path fill="{col("step")}" d="M{cx-top_w/2},{top_y} L{cx+top_w/2},{top_y} L{cx+bot_w/2},{bot_y} L{cx-bot_w/2},{bot_y} Z"/>']
    for i in range(1, n):
        t = (i/n)**1.5
        yy = top_y + (bot_y-top_y)*t
        w = top_w + (bot_w-top_w)*((yy-top_y)/(bot_y-top_y))
        c.append(f'<path d="M{cx-w/2:.1f},{yy:.1f} H{cx+w/2:.1f}" stroke-width="3.5"/>')
    c.append(f'<path d="M{cx-4},{top_y} L{cx-8},{bot_y} M{cx+4},{top_y} L{cx+8},{bot_y}" stroke-width="5"/>')
    return "".join(c)

def adoquines(x0, y0, x1, y1, rows=7):
    c = []
    y = y0
    h = 14
    i = 0
    while y < y1:
        w = 28 + (y - y0) * 0.08
        off = (w/2) if i % 2 else 0
        x = x0 - off
        while x < x1:
            c.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{w-6:.1f}" height="{h-4:.1f}" rx="{h/3:.1f}" stroke-width="2.5"/>')
            x += w
        y += h + 2
        h += 2.2
        i += 1
    return f'<g fill="{col("cobble")}"><clipPath id="cp{x0}{y0}"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath><g clip-path="url(#cp{x0}{y0})">{"".join(c)}</g></g>'

def ventana(x, y, w=44, h=64, contraventanas=True, maceta=False):
    c = ""
    if contraventanas:
        for sx in (x - w*0.55, x + w + 2):
            c += f'<rect x="{sx-w*0.45+w*0.45:.1f}" y="{y}" width="{w*0.5:.1f}" height="{h}" fill="{col("shutter")}"/>'
            c += "".join(f'<path d="M{sx+3:.1f},{y+k} h{w*0.5-6:.1f}" stroke-width="2.5"/>' for k in range(10, int(h), 10))
    c += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col("glass")}"/><path d="M{x+w/2},{y} V{y+h} M{x},{y+h*0.45} H{x+w}" stroke-width="3"/>'
    if maceta:
        c += blob([(x+8, y+h+2, 12), (x+w/2, y+h-4, 14), (x+w-8, y+h+2, 12)], "petal", 4)
        c += f'<rect x="{x-6}" y="{y+h+2}" width="{w+12}" height="18" rx="3" fill="{col("pot")}"/>'
    return c

def edificio(x, base, w, h, pisos=3, cafe=False):
    c = [f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col("wall")}"/>']
    roof_h = 46
    c.append(f'<path fill="{col("roof")}" d="M{x-6},{base-h} L{x+14},{base-h-roof_h} L{x+w-14},{base-h-roof_h} L{x+w+6},{base-h} Z"/>')
    c.append(f'<rect x="{x+w*0.7}" y="{base-h-roof_h-34}" width="26" height="40" fill="{col("chimney")}"/><rect x="{x+w*0.7-4}" y="{base-h-roof_h-42}" width="34" height="10" fill="{col("chimney")}"/>')
    c.append(f'<rect x="{x+w*0.42}" y="{base-h-roof_h+8}" width="24" height="30" rx="10" fill="{col("glass")}"/>')
    fl_h = (h - 90) / pisos if cafe else h / (pisos + 0.4)
    cols = max(2, int(w // 70))
    ww = 30
    gap = (w - cols*ww) / (cols + 1)
    for p in range(pisos):
        yy = base - h + 22 + p*fl_h
        for k in range(cols):
            xx = x + gap + k*(ww+gap)
            c.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{ww}" height="{fl_h*0.6:.1f}" fill="{col("glass")}"/>'
                     f'<path d="M{xx:.1f},{yy+fl_h*0.6+4:.1f} h{ww}" stroke-width="5"/>')
    if cafe:
        c.append(f'<path fill="{col("awning")}" d="M{x+8},{base-92} H{x+w-8} L{x+w},{base-62} ' +
                 " ".join(f'Q{x+w-(i+0.5)*(w/6):.1f},{base-46} {x+w-(i+1)*(w/6):.1f},{base-62}' for i in range(6)) + ' Z"/>')
        for i in range(1, 6):
            c.append(f'<path d="M{x+8+i*(w-16)/6:.1f},{base-92} L{x+i*w/6:.1f},{base-62}" stroke-width="3"/>')
        c.append(f'<rect x="{x+16}" y="{base-55}" width="{w*0.45}" height="55" fill="{col("glass")}"/><rect x="{x+w*0.62}" y="{base-58}" width="34" height="58" fill="{col("door")}"/>')
    return "".join(c)

def caballete(x, y, s=1, lienzo=""):
    c = (f'<path d="M-60,0 L-10,-330 M60,0 L10,-330 M0,-30 L0,-300" stroke-width="12"/>'
         f'<path d="M-60,0 L-10,-330 M60,0 L10,-330 M0,-30 L0,-300" stroke-width="2" stroke="{col("wood")}"/>'
         f'<rect x="-95" y="-125" width="190" height="14" rx="4" fill="{col("wood")}"/>'
         f'<rect x="-100" y="-300" width="200" height="175" fill="{col("canvas")}" stroke-width="7"/>' + lienzo)
    return g(c, x, y, s)

def molino(x, y, s=1, aspas=True):
    c = []
    if aspas:
        for a in (25, 115, 205, 295):
            sail = (f'<rect x="-6" y="-215" width="12" height="215" fill="{col("wood")}"/>'
                    f'<rect x="6" y="-205" width="42" height="160" fill="{col("sail")}"/>' +
                    "".join(f'<path d="M6,{yy} h42" stroke-width="3"/>' for yy in range(-185, -45, 20)) +
                    '<path d="M27,-205 V-45" stroke-width="3"/>')
            c.append(f'<g transform="translate(0,-250) rotate({a})">{sail}</g>')
    c.insert(0, f'<path fill="{col("wood")}" d="M-62,0 L62,0 L46,-225 L-46,-225 Z"/>' +
             "".join(f'<path d="M{-62+16*(k/9):.1f},{-k*25} H{62-16*(k/9):.1f}" stroke-width="2.5"/>' for k in range(1, 9)) +
             f'<path fill="{col("door")}" d="M-18,0 V-50 A18,18 0 0 1 18,-50 V0 Z"/>'
             f'<rect x="-78" y="-128" width="156" height="12" fill="{col("wood")}"/>' +
             "".join(f'<path d="M{xx},-128 V-152" stroke-width="3"/>' for xx in range(-74, 80, 16)) +
             '<path d="M-78,-152 H78" stroke-width="4"/>'
             f'<path fill="{col("roof")}" d="M-56,-222 L56,-222 L42,-272 Q0,-296 -42,-272 Z"/>')
    c.append(f'<circle cx="0" cy="-250" r="14" fill="{col("iron")}"/>')
    return g("".join(c), x, y, s)

def eiffel(x, y, s=1):
    c = (f'<path fill="{col("tower")}" d="M-95,0 Q-45,-80 -28,-150 L-12,-285 L0,-310 L12,-285 L28,-150 Q45,-80 95,0 L62,0 Q30,-62 0,-64 Q-30,-62 -62,0 Z"/>'
         '<path d="M-58,-72 H58 M-30,-150 H30 M-14,-250 H14" stroke-width="6"/>'
         '<path d="M-40,-75 L-22,-148 M40,-75 L22,-148 M-40,-140 L28,-80 M40,-140 L-28,-80 M-22,-150 L12,-250 M22,-150 L-12,-250" stroke-width="2.5"/>'
         '<path d="M0,-310 V-335" stroke-width="5"/>')
    return g(c, x, y, s)

def tejados(x0, x1, base, seed=3):
    import random
    r = random.Random(seed)
    c = []
    x = x0
    while x < x1:
        w = r.randint(70, 120)
        h = r.randint(60, 120)
        c.append(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col("wall")}"/>')
        c.append(f'<path fill="{col("roof")}" d="M{x-4},{base-h} L{x+10},{base-h-30} L{x+w-10},{base-h-30} L{x+w+4},{base-h} Z"/>')
        cx = x + r.randint(14, max(15, w-34))
        c.append(f'<rect x="{cx}" y="{base-h-52}" width="18" height="24" fill="{col("chimney")}"/>'
                 + "".join(f'<rect x="{cx+2+k*6}" y="{base-h-62}" width="5" height="10" stroke-width="2.5" fill="{col("chimney")}"/>' for k in range(2)))
        for k in range(int(w // 34)):
            c.append(f'<rect x="{x+10+k*34}" y="{base-h+18}" width="16" height="22" stroke-width="3" fill="{col("glass")}"/>')
        x += w
    return "".join(c)
