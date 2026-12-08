"""Chromium redondea el ancho del PDF a múltiplos de 1/75 in: fijamos el MediaBox a la medida exacta de KDP."""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
ruta, ancho_in, alto_in = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
r = PdfReader(ruta); w = PdfWriter()
for p in r.pages:
    p.mediabox = RectangleObject([0, 0, ancho_in*72, alto_in*72]); p.cropbox = p.mediabox
    w.add_page(p)
w.write(ruta)
print("cubierta:", ancho_in, "x", alto_in, "in")
