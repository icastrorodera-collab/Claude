// Genera los PDF de KDP a partir de los SVG: node exportar.js <carpeta_svg> <carpeta_salida>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [dir, out] = process.argv.slice(2);
  const pags = fs.readdirSync(path.join(dir, 'paginas')).filter(f => f.endsWith('.svg')).sort();
  const b = await chromium.launch(); const p = await b.newPage();
  const css = (w, h) => `<style>@page{size:${w}in ${h}in;margin:0}html,body{margin:0}svg{display:block;page-break-after:always}</style>`;
  await p.setContent('<html><head>' + css(8.5, 11) + '</head><body>' +
    pags.map(f => fs.readFileSync(path.join(dir, 'paginas', f), 'utf8')).join('') + '</body></html>');
  await p.pdf({ path: path.join(out, 'interior-teo-pinta-montmartre.pdf'), width: '8.5in', height: '11in', printBackground: true });
  const cub = fs.readFileSync(path.join(dir, 'cubierta.svg'), 'utf8');
  const w = parseFloat(cub.match(/width="([\d.]+)in"/)[1]), h = parseFloat(cub.match(/height="([\d.]+)in"/)[1]);
  await p.setContent('<html><head>' + css(w, h).replace('page-break-after:always', '') + '</head><body>' + cub + '</body></html>');
  await p.pdf({ path: path.join(out, 'cubierta-teo-pinta-montmartre.pdf'), width: w + 'in', height: h + 'in', printBackground: true });
  await p.setViewportSize({ width: Math.round(w * 100), height: Math.round(h * 100) });
  await p.setContent('<html><body style="margin:0">' + cub.replace(/width="[\d.]+in" height="[\d.]+in"/, `width="${Math.round(w*100)}" height="${Math.round(h*100)}"`) + '</body></html>');
  await p.screenshot({ path: path.join(out, 'vista-previa-cubierta.png') });
  await b.close();
})();
