"""Genera el interior (24 págs., 8,5 x 11 in) y la cubierta de «Teo pinta Montmartre»."""
import os, sys, textwrap
sys.path.insert(0, os.path.dirname(__file__))
import dibujos as d
from dibujos import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 850, 1100            # 100 unidades = 1 pulgada (8,5 x 11 in)
F = "'Inter','Liberation Sans',sans-serif"
STROKE = 'fill="#fff" stroke="#000" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'

def svg(body, w=W, h=H, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w/100}in" height="{h/100}in">'
            f'<rect width="{w}" height="{h}" fill="#fff"/>{extra}<g {STROKE}>{body}</g></svg>')

def txt(s, x, y, size=30, weight=400, anchor="start", fill="#000", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{F}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}" stroke="none" {extra}>{s}</text>'

def parrafo(s, x, y, size=29, chars=44, lh=1.55, weight=400, anchor="start"):
    out, yy = [], y
    for p in s.split("\n"):
        for line in textwrap.wrap(p, chars):
            out.append(txt(line, x, yy, size, weight, anchor))
            yy += size*lh
        yy += size*0.5
    return "".join(out), yy

def titulo_hueco(s, x, y, size=64):
    return f'<text x="{x}" y="{y}" font-family="{F}" font-size="{size}" font-weight="900" text-anchor="middle" fill="#fff" stroke="#000" stroke-width="4" letter-spacing="1">{s}</text>'

def lamina(body, pie):
    marco = '<rect x="45" y="45" width="760" height="1010" rx="28" fill="none" stroke-width="5"/>'
    pie_svg = (f'<rect x="215" y="1003" width="420" height="46" rx="23" fill="#fff" stroke-width="4"/>'
               + txt(pie, 425, 1035, 24, 700, "middle"))
    return svg(body + marco + pie_svg)

# ---------------- historia ----------------
CAPS = [
 ("Un sueño muy grande",
  "Teo tenía un sueño muy grande: quería ser artista. Dibujaba en cuadernos, en servilletas… ¡y hasta en la arena!\n"
  "Un día, mamá le dio una sorpresa: «¡Nos vamos a París!».\n"
  "Al llegar, subieron las escaleras de Montmartre, una colina llena de calles empinadas, faroles y pintores. Arriba, la basílica del Sagrado Corazón brillaba blanca como una nube.",
  "Un artista mira con atención",
  "Antes de dibujar, observa las formas, los colores y los detalles. ¿Cuántas farolas hay en el dibujo de al lado? Cuéntalas y escribe el número:"),
 ("La plaza de los pintores",
  "En la plaza de los pintores había caballetes por todas partes. Un pintor de boina y barba blanca, el señor Pierre, le prestó un pincel a Teo.\n"
  "—Con tres colores puedes hacer muchos más —le dijo guiñándole un ojo—. Rojo, amarillo y azul son los colores mágicos.",
  "Mezcla colores",
  "Colorea los dos primeros círculos de cada fila. ¿Qué color sale al mezclarlos? Pinta el resultado."),
 ("La casita rosa",
  "Calle abajo encontraron una casita rosa con contraventanas verdes y flores en las ventanas.\n"
  "—Parece muy difícil de dibujar —suspiró Teo.\n"
  "—Mira bien —dijo mamá—. Solo son formas: un rectángulo, un triángulo y muchos cuadraditos.\n"
  "¡Y era verdad!",
  "Todo se dibuja con formas sencillas",
  "Mira cómo un cuadrado y un triángulo forman una casa. ¡Ahora dibuja tú la tuya en el recuadro!"),
 ("El viento del molino",
  "Junto al viejo molino de la Galette, Teo dibujaba muy concentrado cuando… ¡fiuuu! El viento sopló fuerte y se llevó su dibujo.\n"
  "Teo se puso triste, pero mamá le dio una hoja nueva:\n"
  "—Ahora ya conoces el molino. ¡El segundo dibujo te saldrá aún mejor!\n"
  "Y así fue.",
  "Equivocarse también es aprender",
  "Los artistas practican mucho y lo intentan otra vez. ¡A este molino se le han volado las aspas! Dibújale cuatro nuevas."),
 ("Mi primer cuadro",
  "Al atardecer, desde lo alto de la colina, Teo pintó su primer cuadro: los tejados de París, las chimeneas y, a lo lejos, la torre Eiffel.\n"
  "—Ya eres un artista, Teo —dijo mamá con una sonrisa.\n"
  "Teo supo entonces que el arte no estaba solo en París: estaba en sus ojos, en sus manos y en su corazón.",
  "Tu mirada es única",
  "Los grandes artistas firman sus cuadros. Practica aquí tu firma de artista:"),
]

def actividad(n, y):
    """Dibujo de la actividad de cada lección, dentro de la caja (y = parte superior libre)."""
    if n == 0:
        return (farola(300, y+125, 0.3) + txt("Hay", 360, y+75, 30, 700) +
                f'<rect x="430" y="{y+25}" width="90" height="70" rx="14"/>' + txt("farolas.", 540, y+75, 30, 700))
    if n == 1:
        out = ""
        filas = [("rojo", "amarillo"), ("amarillo", "azul"), ("azul", "rojo")]
        for i, (a, b) in enumerate(filas):
            yy = y + 22 + i*50
            out += f'<circle cx="190" cy="{yy}" r="20"/>' + txt("+", 245, yy+11, 34, 700, "middle")
            out += f'<circle cx="300" cy="{yy}" r="20"/>' + txt("=", 355, yy+11, 34, 700, "middle")
            out += f'<circle cx="410" cy="{yy}" r="20" stroke-dasharray="6 8"/>'
            out += txt(f"{a} + {b}", 460, yy+9, 22)
        return out
    if n == 2:
        return (f'<rect x="150" y="{y+70}" width="70" height="70"/>' + txt("+", 250, y+115, 34, 700, "middle") +
                f'<path d="M280,{y+130} L320,{y+60} L360,{y+130} Z"/>' + txt("=", 390, y+115, 34, 700, "middle") +
                f'<path d="M150,{y+20} " fill="none"/>'
                f'<g transform="translate(0,{y})"><rect x="425" y="90" width="70" height="60"/><path d="M415,90 L460,40 L505,90 Z"/><rect x="450" y="115" width="20" height="35"/></g>'
                f'<rect x="555" y="{y}" width="140" height="140" rx="10" stroke-dasharray="10 9"/>' + txt("¡Tu casa!", 625, y+168, 22, 700, "middle"))
    if n == 3:
        return molino(425, 995, min(0.55, (995 - y - 10) / 300), aspas=False)
    if n == 4:
        return f'<path d="M180,{y+80} H670" stroke-width="4"/>' + txt("Firma:", 180, y+60, 24, 700)
    return ""

def pagina_historia(n, titulo, texto, leccion, consigna):
    b = [f'<circle cx="425" cy="120" r="40"/>', txt(str(n+1), 425, 136, 44, 900, "middle"),
         txt(titulo, 425, 222, 44, 800, "middle")]
    p, yy = parrafo(texto, 105, 285, 26, 52, 1.45)
    b.append(p)
    top = max(560, int(yy - 26*1.95) + 45)
    assert top <= 660, (titulo, top)
    b.append(f'<rect x="95" y="{top}" width="660" height="{1010-top}" rx="26" stroke-width="4"/>')
    b.append(f'<path d="M95,{top+92} H755" stroke-width="3"/>')
    b.append(txt(f"LECCIÓN DE ARTISTA N.º {n+1}", 425, top+36, 18, 700, "middle", extra='letter-spacing="2"'))
    b.append(txt(leccion, 425, top+74, 28, 800, "middle"))
    p2, yy2 = parrafo(consigna, 125, top+132, 22, 56, 1.4)
    b.append(p2)
    b.append(actividad(n, yy2 - 5))
    return svg("".join(b))

# ---------------- láminas ----------------
def escena1():
    b = [cloud(170, 190, 1.0), cloud(680, 160, 0.8), bird(600, 260), bird(640, 240, 0.7), bird(250, 290, 0.8)]
    b.append(f'<path fill="{col("grass")}" d="M45,470 Q200,420 425,440 Q650,420 805,470 V1000 H45 Z" stroke-width="5"/>')
    b.append(sacre_coeur(425, 455, 0.95))
    b.append(tree(150, 520, 0.9) + tree(700, 520, 0.9))
    b.append(escalera(455, 985, 190, 640))
    for x, y in [(150, 640), (700, 640), (110, 820), (740, 820)]:
        b.append(bush(x, y, 0.9))
    b.append(farola(275, 640, 0.45) + farola(575, 640, 0.45) + farola(150, 985, 0.95) + farola(700, 985, 0.95))
    b.append(teo(355, 985, 0.85, "sketch"))
    b.append(mama(500, 985, 0.85, "point"))
    return lamina("".join(b), "Las escaleras de Montmartre")

def escena2():
    b = [cloud(420, 120, 0.7), bird(250, 120), bird(290, 100, 0.7)]
    for i, (x, w, h) in enumerate([(45, 200, 360), (245, 180, 400), (425, 200, 350), (625, 180, 390)]):
        b.append(edificio(x, 580, w, h, 3, cafe=(i % 2 == 0)))
    b.append(f'<path d="M45,580 H805" stroke-width="5"/>')
    b.append(adoquines(48, 582, 802, 1000))
    b.append(tree(560, 640, 0.75))
    b.append(mama(720, 930, 0.75, "normal"))
    lienzo = (sacre_coeur(0, -150, 0.3) + '<path d="M-95,-150 H95" stroke-width="3"/>' + heart(-60, -260, 18))
    b.append(caballete(190, 985, 1.0, lienzo))
    b.append(pintor(420, 985, 1.0))
    b.append(teo(590, 985, 0.85, "brush", arm_r="up"))
    return lamina("".join(b), "La plaza de los pintores")

def escena3():
    b = [cloud(160, 160, 0.8), bird(300, 130), bird(340, 110, 0.7), sun(700, 150, 45)]
    b.append(f'<path d="M45,900 H805" stroke-width="5"/>')
    # casa rosa
    hx, hy, hw, hh = 330, 900, 420, 460
    b.append(f'<rect x="{hx}" y="{hy-hh}" width="{hw}" height="{hh}" fill="{col("pink")}"/>')
    b.append(f'<path fill="{col("roof")}" d="M{hx-20},{hy-hh} L{hx+60},{hy-hh-90} L{hx+hw-60},{hy-hh-90} L{hx+hw+20},{hy-hh} Z"/>')
    b.append(f'<rect x="{hx+hw-120}" y="{hy-hh-140}" width="34" height="60" fill="{col("chimney")}"/>')
    for row in range(2):
        for k in range(2):
            b.append(ventana(hx+80+k*200, hy-hh+50+row*150, 56, 80, True, maceta=True))
    b.append(f'<path fill="{col("door")}" d="M{hx+hw/2-38},{hy} V{hy-110} A38,38 0 0 1 {hx+hw/2+38},{hy-110} V{hy} Z"/><circle cx="{hx+hw/2+22}" cy="{hy-60}" r="5" fill="#000"/>')
    b.append(bush(hx+hw/2-95, hy, 0.6) + bush(hx+hw/2+95, hy, 0.6))
    b.append(f'<rect x="{hx+hw/2-60}" y="{hy-hh+18}" width="120" height="0" />')
    b.append(adoquines(48, 902, 802, 1000))
    b.append(gato(700, 905, 0.55))
    b.append(teo(120, 985, 0.8, "sketch"))
    b.append(mama(215, 985, 0.8, "point"))
    b.append(flower(780, 830, 10))
    return lamina("".join(b), "La casita rosa")

def escena4():
    b = [cloud(140, 170, 0.75), bird(220, 300), bird(260, 280, 0.7)]
    for k, (x, y) in enumerate([(120, 330), (600, 420)]):
        b.append(f'<path d="M{x},{y} q40,-30 80,0 t80,0" fill="none" stroke-width="4"/><path d="M{x+20},{y+30} q30,-20 60,0 t60,0" fill="none" stroke-width="4"/>')
    b.append(f'<path fill="{col("grass")}" d="M45,800 Q240,640 430,650 Q620,640 805,790 V1000 H45 Z" stroke-width="5"/>')
    b.append(molino(430, 660, 1.15))
    b.append(tree(110, 790, 0.8) + tree(740, 780, 0.75))
    # valla
    b.append('<path d="M60,860 H790 M60,895 H790" stroke-width="5"/>')
    for x in range(70, 800, 40):
        b.append(f'<path fill="{col("wood")}" d="M{x},920 V850 L{x+10},838 L{x+20},850 V920 Z" stroke-width="4"/>')
    # dibujo volando
    b.append(g(f'<rect x="-45" y="-58" width="90" height="116" rx="4" fill="{col("paper")}"/>'
               '<path d="M-20,30 L-14,-20 L14,-20 L20,30 Z M-30,-28 L30,-2 M30,-28 L-30,-2" stroke-width="3" fill="none"/>', 690, 220, 1, 22))
    b.append(f'<path d="M610,280 q-30,20 -10,40 M640,300 q-20,20 0,40" fill="none" stroke-width="3" stroke-dasharray="6 8"/>')
    b.append(flower(330, 940, 10) + flower(520, 950, 10))
    b.append(mama(220, 990, 0.8, "normal"))
    b.append(teo(610, 990, 0.8, "none", beret=True, arm_r="up"))
    return lamina("".join(b), "El molino de la Galette")

def escena5():
    b = [sun(220, 230, 70), cloud(560, 150, 0.7), bird(420, 220), bird(460, 200, 0.7), bird(700, 280, 0.8)]
    b.append(eiffel(640, 520, 0.95))
    b.append(tejados(48, 800, 600, seed=7))
    # balaustrada
    b.append(f'<rect x="45" y="600" width="760" height="26" fill="{col("stone")}"/>')
    for x in range(70, 800, 44):
        b.append(f'<path fill="{col("stone")}" d="M{x-12},626 Q{x-16},648 {x-6},660 Q{x-18},680 {x-12},702 H{x+12} Q{x+18},680 {x+6},660 Q{x+16},648 {x+12},626 Z" stroke-width="4"/>')
    b.append(f'<rect x="45" y="702" width="760" height="20" fill="{col("stone")}"/>')
    b.append(adoquines(48, 724, 802, 1000))
    lienzo = (tejados(-96, 96, -135, seed=7).replace('stroke-width="3"', 'stroke-width="2"') +
              eiffel(40, -185, 0.32) + sun(-55, -255, 14)).replace("<rect", "<rect stroke-width=\"3\"")
    b.append(f'<clipPath id="lz"><rect x="-100" y="-300" width="200" height="175"/></clipPath>')
    b.append(caballete(650, 990, 1.05, f'<g clip-path="url(#lz)">{lienzo}</g><rect x="-100" y="-300" width="200" height="175" fill="none" stroke-width="7"/>'))
    b.append(mama(305, 990, 0.85, "shoulder"))
    b.append(teo(445, 990, 0.85, "brush", arm_r="up"))
    return lamina("".join(b), "Mi primer cuadro")

ESCENAS = [escena1, escena2, escena3, escena4, escena5]

# ---------------- páginas fijas ----------------
def portadilla():
    b = [titulo_hueco("Teo pinta", 425, 300, 96), titulo_hueco("Montmartre", 425, 410, 96),
         txt("Una aventura de arte en París", 425, 480, 30, 500, "middle"),
         txt("Libro para colorear", 425, 525, 26, 400, "middle"),
         sacre_coeur(425, 860, 0.8), teo(250, 990, 0.7, "palette"), farola(620, 990, 0.7),
         '<path d="M90,990 H760" stroke-width="5"/>']
    return svg("".join(b))

def creditos():
    lineas = ["Teo pinta Montmartre", "Una aventura de arte en París · Libro para colorear", "",
              "© 2026. Texto e ilustraciones originales.", "Todos los derechos reservados.",
              "Ninguna parte de este libro puede reproducirse sin permiso del autor,",
              "salvo las páginas para colorear, que se pueden fotocopiar para uso",
              "personal o en el aula.", "",
              "Los lugares de Montmartre que aparecen en el libro existen de verdad.",
              "Los personajes y la historia son inventados.", "", "Primera edición: 2026"]
    b = [txt(l, 110, 760 + i*30, 19, 700 if i == 0 else 400) for i, l in enumerate(lineas)]
    return svg("".join(b))

def pertenece():
    b = [titulo_hueco("Este libro pertenece a", 425, 260, 54),
         '<rect x="125" y="330" width="600" height="420" rx="30" stroke-dasharray="14 12"/>',
         txt("Dibuja aquí tu retrato de artista", 425, 560, 26, 400, "middle", "#888"),
         '<path d="M160,850 H690" stroke-width="4"/>', txt("Nombre", 425, 890, 22, 400, "middle"),
         '<path d="M260,950 H590" stroke-width="4"/>', txt("Edad", 425, 990, 22, 400, "middle"),
         star(130, 160, 26), star(720, 160, 26), star(130, 880, 18), star(720, 880, 18)]
    return svg("".join(b))

def en_blanco():
    return svg(txt("Esta página se ha dejado en blanco para que los colores no traspasen.", 425, 1040, 15, 400, "middle", "#999"))

def obra_maestra():
    b = [titulo_hueco("Mi obra maestra", 425, 140, 62),
         txt("Dibuja tu lugar favorito, como Teo pintó París.", 425, 195, 24, 400, "middle"),
         '<rect x="95" y="240" width="660" height="720" rx="10" stroke-width="10"/>',
         '<rect x="135" y="280" width="580" height="640" stroke-width="4"/>']
    for x, y in [(95, 240), (755, 240), (95, 960), (755, 960)]:
        b.append(f'<circle cx="{x}" cy="{y}" r="24"/>' + star(x, y, 14))
    b.append('<path d="M330,1000 H520" stroke-width="3"/>' + txt("Título del cuadro", 425, 1030, 18, 400, "middle"))
    return svg("".join(b))

def postal():
    b = [titulo_hueco("Una postal desde París", 425, 140, 54),
         txt("Dibuja delante lo que más te ha gustado y escribe detrás a quien tú quieras.", 425, 195, 21, 400, "middle"),
         '<rect x="95" y="240" width="660" height="370" rx="18"/>',
         txt("DIBUJO", 425, 430, 22, 700, "middle", "#bbb"),
         '<rect x="95" y="650" width="660" height="370" rx="18"/>',
         '<path d="M425,680 V990" stroke-width="3"/>',
         '<rect x="620" y="680" width="100" height="120" stroke-dasharray="6 6"/>', heart(670, 742, 26),
         ''.join(f'<path d="M450,{y} H730" stroke-width="3"/>' for y in (850, 900, 950)),
         ''.join(f'<path d="M125,{y} H395" stroke-width="3"/>' for y in (720, 770, 820, 870, 920, 970))]
    return svg("".join(b))

def une_puntos():
    pts = [(-95,0),(-70,-40),(-45,-90),(-28,-150),(-20,-220),(-12,-285),(0,-310),(12,-285),(20,-220),(28,-150),
           (45,-90),(70,-40),(95,0),(62,0),(30,-50),(0,-64),(-30,-50),(-62,0)]
    cx, cy, k = 425, 960, 2.2
    b = [titulo_hueco("Une los puntos", 425, 140, 62),
         txt("Une los números del 1 al 18, vuelve al 1 y descubre un monumento de París.", 425, 195, 21, 400, "middle"),
         '<path d="M90,960 H760" stroke-width="4"/>', cloud(170, 330, 0.7), cloud(690, 420, 0.6), bird(640, 300), bird(680, 280, 0.7)]
    for i, (x, y) in enumerate(pts, 1):
        X, Y = cx + x*k, cy + y*k
        dx = -26 if x < 0 else (26 if x > 0 else 0)
        dy = 34 if y == 0 else (-16 if x == 0 else 8)
        if y == 0: dx = 0
        b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="7" fill="#000"/>' + txt(str(i), X+dx, Y+dy, 22, 700, "middle"))
    return svg("".join(b))

def diploma():
    b = ['<rect x="80" y="90" width="690" height="920" rx="20" stroke-width="10"/>',
         '<rect x="105" y="115" width="640" height="870" rx="12" stroke-width="3"/>',
         titulo_hueco("DIPLOMA", 425, 240, 80),
         txt("de Artista de Montmartre", 425, 300, 32, 700, "middle"),
         txt("Se concede a", 425, 400, 24, 400, "middle"),
         '<path d="M190,480 H660" stroke-width="4"/>',
         txt("por mirar con atención, mezclar colores,", 425, 550, 24, 400, "middle"),
         txt("dibujar con formas, no rendirse nunca", 425, 585, 24, 400, "middle"),
         txt("y pintar con el corazón.", 425, 620, 24, 400, "middle"),
         g(f'<circle r="70" fill="{col("star")}"/>' + star(0, 0, 50), 425, 750),
         '<path d="M150,900 H390 M460,900 H700" stroke-width="3"/>',
         txt("Fecha", 270, 935, 20, 400, "middle"), txt("Firma", 580, 935, 20, 400, "middle")]
    return svg("".join(b))

def fin():
    b = [titulo_hueco("¡Fin!", 425, 260, 110),
         txt("Ahora te toca a ti: coge tus lápices", 425, 350, 30, 500, "middle"),
         txt("y sal a descubrir el mundo con ojos de artista.", 425, 395, 30, 500, "middle"),
         cloud(200, 520, 0.8), cloud(650, 500, 0.7),
         eiffel(620, 950, 0.9), teo(330, 950, 1.0, "palette", arm_r="up"),
         '<path d="M90,950 H760" stroke-width="5"/>', flower(160, 900, 11), flower(470, 905, 9)]
    return svg("".join(b))

def interior():
    pags = [portadilla(), creditos(), pertenece()]
    for i, (t, x, l, c) in enumerate(CAPS):
        pags.append(pagina_historia(i, t, x, l, c))   # izquierda (par)
        pags.append(ESCENAS[i]())                      # derecha (impar)
    pags += [en_blanco(), obra_maestra(), en_blanco(), postal(), en_blanco(), une_puntos(), en_blanco(), diploma(), en_blanco(), fin(), en_blanco()]
    return pags

# ---------------- cubierta (color, con sangrado) ----------------
AUTOR = ""          # nombre que aparecerá en la cubierta; vacío = sin nombre
PAGINAS = 24
LOMO = PAGINAS * 0.2252          # papel blanco: 0,002252 in por página (en unidades de 1/100 in)
SANG = 12.5                      # sangrado de 0,125 in
CW, CH = 2*SANG + 2*W + LOMO, H + 2*SANG

COLORES = dict(skin="#f6d2b8", shoe="#6b3e26", shoe2="#8e2b3c", shorts="#2f4a7a", shirt="#ffffff", stripe="#1f3d7a",
    hair="#7a4a22", hair2="#3b2416", beret="#d8343a", beret2="#2b2b2b", cheek="#f3a0a0", paper="#ffffff", brush="#c58a4a",
    paint="#3a7bd5", palette="#e3b778", p1="#e53935", p2="#fdd835", p3="#1e88e5", p4="#43a047", dress="#5aa36f",
    bag="#c0703a", scarf="#f2c94c", stone="#fbf7ee", door="#7a5a3a", iron="#2d3a3a", lamp="#ffe9a3", leaf="#6fbf73",
    trunk="#8d5a35", cloud="#ffffff", grass="#9ad08a", step="#e9e1d2", roof="#6c7a99", wall="#f4e3c8", chimney="#c96f4a",
    glass="#bfe3f2", sun="#ffd54f", star="#ffd54f", petal="#ff8fb1", petalc="#ffd54f", tower="#8a6d5a", heart="#e53935",
    pot="#c96f4a", shutter="#4f9a6a", pink="#f6b8c8", cobble="#d9d2c5", canvas="#ffffff", wood="#b98252", sail="#f3ead8")

def cubierta():
    d.PALETA = COLORES
    fx = SANG + W + LOMO     # origen del panel frontal
    defs = ('<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#8fd3f4"/><stop offset="0.6" stop-color="#cdeefd"/><stop offset="1" stop-color="#fde2c4"/></linearGradient></defs>')
    fondo = (f'<rect width="{CW}" height="{CH}" fill="url(#cielo)" stroke="none"/>'
             f'<rect x="-10" y="{SANG+1000}" width="{CW+20}" height="200" fill="{col("cobble")}" stroke-width="5"/>')
    # ---- frontal ----
    f = [cloud(140, 470, 0.75), cloud(720, 450, 0.65), bird(610, 520), bird(650, 500, 0.7),
         f'<path fill="{col("grass")}" stroke="none" d="M0,790 Q200,730 425,745 Q650,730 870,790 V1000 H0 Z"/>',
         '<path d="M0,790 Q200,730 425,745 Q650,730 870,790" fill="none" stroke-width="5"/>',
         sacre_coeur(425, 790, 0.92), tree(110, 820, 0.85), tree(745, 820, 0.85),
         caballete(620, 1040, 1.0, sacre_coeur(0, -150, 0.3) + heart(-60, -265, 16)),
         farola(120, 1040, 0.95), teo(360, 1040, 1.0, "brush", arm_r="up")]
    titulo = (f'<rect x="70" y="55" width="710" height="235" rx="40" fill="#ffffff" stroke="#1f3d7a" stroke-width="8" opacity="0.95"/>'
              f'<text x="425" y="150" font-family="{F}" font-size="82" font-weight="900" text-anchor="middle" fill="#d8343a" stroke="#1f3d7a" stroke-width="3">Teo pinta</text>'
              f'<text x="425" y="235" font-family="{F}" font-size="82" font-weight="900" text-anchor="middle" fill="#1f3d7a" stroke="none">Montmartre</text>'
              f'<rect x="215" y="270" width="420" height="48" rx="24" fill="#d8343a" stroke="#fff" stroke-width="4"/>'
              f'<text x="425" y="303" font-family="{F}" font-size="24" font-weight="800" text-anchor="middle" fill="#fff" stroke="none">LIBRO PARA COLOREAR</text>'
              f'<text x="425" y="368" font-family="{F}" font-size="30" font-weight="700" text-anchor="middle" fill="#1f3d7a" stroke="none">Una aventura de arte en París</text>')
    if AUTOR:
        titulo += f'<text x="425" y="1075" font-family="{F}" font-size="30" font-weight="700" text-anchor="middle" fill="#fff" stroke="#1f3d7a" stroke-width="1">{AUTOR}</text>'
    frontal = f'<g transform="translate({fx},{SANG})">{"".join(f)}{titulo}</g>'
    # ---- contracubierta ----
    sinopsis = ("Teo tiene un sueño: quiere ser artista. Un día viaja con su mamá a París y recorre las calles "
                "de Montmartre: sube sus escaleras, conoce a los pintores de la plaza, dibuja una casita rosa, "
                "persigue un dibujo junto al molino y, al atardecer, pinta su primer cuadro.")
    lineas, yy = [], 240
    for l in textwrap.wrap(sinopsis, 46):
        lineas.append(f'<text x="110" y="{yy}" font-family="{F}" font-size="27" fill="#1f3d7a" stroke="none">{l}</text>'); yy += 40
    puntos = ["5 escenas para colorear con su historia", "5 lecciones de artista con actividades",
              "Une los puntos, postal, «Mi obra maestra»", "y un diploma de Artista de Montmartre", "Para niños y niñas de 4 a 8 años"]
    yy += 20
    for ptxt in puntos:
        lineas.append(star(118, yy-9, 13) + f'<text x="145" y="{yy}" font-family="{F}" font-size="25" font-weight="700" fill="#1f3d7a" stroke="none">{ptxt}</text>'); yy += 44
    back = [f'<rect x="70" y="150" width="710" height="{yy-120}" rx="34" fill="#ffffff" stroke="#1f3d7a" stroke-width="6" opacity="0.95"/>',
            f'<text x="425" y="120" font-family="{F}" font-size="44" font-weight="900" text-anchor="middle" fill="#1f3d7a" stroke="none">¡Ven a pintar París con Teo!</text>']
    back += lineas
    back += [eiffel(160, 1000, 0.85), mama(330, 1010, 0.6, "shoulder"), teo(420, 1010, 0.6, "sketch")]
    contra = f'<g transform="translate({SANG},{SANG})">{"".join(back)}</g>'
    d.PALETA = None
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW:.2f} {CH}" width="{CW/100:.4f}in" height="{CH/100}in">{defs}'
            f'<g {STROKE}>{fondo}{contra}{frontal}</g></svg>')

if __name__ == "__main__":
    pags = interior()
    os.makedirs(os.path.join(OUT, "paginas"), exist_ok=True)
    for i, p in enumerate(pags, 1):
        open(os.path.join(OUT, "paginas", f"p{i:02d}.svg"), "w").write(p)
    open(os.path.join(OUT, "cubierta.svg"), "w").write(cubierta())
    print(len(pags), "páginas; cubierta", round(CW/100, 4), "x", CH/100, "in")
