"""Genera carrusel-asociaciones.svg: los logos van apareciendo uno cada SEG segundos.

El SVG lleva los logos incrustados (base64), porque un SVG cargado como imagen
no puede cargar archivos externos. Uso: python generar_carrusel.py
"""
import base64
import os

H = os.path.dirname(os.path.abspath(__file__))
LOGOS = ['aes-horizontal.png', 'euskalcubing-horizontal.svg', 'barakaldo-horizontal.png', 'wca-horizontal.svg']
SEG = 5      # segundos que se ve cada logo
FUNDIDO = 0.6  # segundos de fundido de entrada y de salida
W, HT = 1000, 340

n = len(LOGOS)
ciclo = SEG * n
a = FUNDIDO / ciclo * 100   # % del ciclo que dura un fundido
v = SEG / ciclo * 100       # % del ciclo que se ve cada logo
css = (f'@keyframes c{{0%{{opacity:0}}{a:.3f}%{{opacity:1}}{v:.3f}%{{opacity:1}}'
       f'{v + a:.3f}%{{opacity:0}}100%{{opacity:0}}}}'
       f'image{{opacity:0;animation:c {ciclo}s linear infinite both}}')
imgs = []
for i, f in enumerate(LOGOS):
    tipo = 'image/svg+xml' if f.endswith('.svg') else 'image/png'
    datos = base64.b64encode(open(os.path.join(H, f), 'rb').read()).decode()
    imgs.append(f'<image x="0" y="0" width="{W}" height="{HT}" preserveAspectRatio="xMidYMid meet" '
                f'style="animation-delay:{i * SEG}s" href="data:{tipo};base64,{datos}"/>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" width="{W}" height="{HT}">'
       f'<style>{css}</style>' + ''.join(imgs) + '</svg>')
open(os.path.join(H, 'carrusel-asociaciones.svg'), 'w', encoding='utf8', newline='\n').write(svg)
print('ok', len(svg) // 1024, 'KB')
