// Graba el simulador real funcionando, fotograma a fotograma (30 fps), con subtítulos.
// uso: node grabar_demo.js RAIZ_NPM_GLOBAL SIMULADOR.html FICHA.csv CARPETA_FOTOGRAMAS
const path = require('path'), fs = require('fs');
const [, , groot, sim, csv, out] = process.argv;
const { chromium } = require(path.join(groot, 'playwright'));
const FPS = 30;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5, colorScheme: 'light', reducedMotion: 'no-preference' });
  const page = await ctx.newPage();
  await page.goto('file:///' + sim.replace(/\\/g, '/'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(600);
  await page.evaluate(() => {
    const st = document.createElement('style');
    st.textContent = '#capDemo{position:fixed;left:0;right:0;bottom:0;padding:16px 40px;background:rgba(42,33,28,.94);color:#F6F0E4;font:600 25px/1.3 "IBM Plex Sans","Segoe UI",Arial,sans-serif;z-index:99;pointer-events:none;text-align:center}' +
      '#curDemo{position:fixed;width:22px;height:22px;border-radius:50%;background:rgba(168,64,31,.85);border:2px solid #fff;z-index:100;pointer-events:none;transform:translate(-50%,-50%);left:-50px;top:-50px}';
    document.head.appendChild(st);
    const c = document.createElement('div'); c.id = 'capDemo'; document.body.appendChild(c);
    const k = document.createElement('div'); k.id = 'curDemo'; document.body.appendChild(k);
    document.documentElement.style.scrollBehavior = 'auto';
  });
  let n = 0;
  const shot = async () => { await page.screenshot({ path: path.join(out, 'f' + String(n++).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 }); };
  const cap = t => page.evaluate(x => { document.getElementById('capDemo').textContent = x; }, t);
  const cursor = async (x, y) => { await page.mouse.move(x, y); await page.evaluate(([a, b]) => { const k = document.getElementById('curDemo'); k.style.left = a + 'px'; k.style.top = b + 'px'; }, [x, y]); };
  const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  const hold = async (sec, fn) => { const N = Math.round(sec * FPS); for (let i = 0; i < N; i++) { if (fn) await fn(N > 1 ? i / (N - 1) : 1, i); await shot(); } };
  const top = sel => page.evaluate(s => document.querySelector(s).getBoundingClientRect().top + window.scrollY, sel);
  const scrollTo = async (y, sec) => { const y0 = await page.evaluate(() => window.scrollY); await hold(sec, async t => { await page.evaluate(v => window.scrollTo(0, v), y0 + (y - y0) * ease(t)); }); };
  const hide = () => page.evaluate(() => { const k = document.getElementById('curDemo'); k.style.left = '-50px'; });

  // 1. Portada de la aplicación
  await cap("Ch'eqaq Yupay: el simulador, funcionando");
  await hold(3.5);
  // 2. El modelo con nudos y subtotales; el cursor recorre las cuerdas
  await cap('El modelo de Huánuco con sus nudos. Bajo cada grupo, su subtotal');
  await scrollTo((await top('#tA')) - 70, 1.2);
  const rA = await page.evaluate(() => { const r = document.getElementById('cA').getBoundingClientRect(); return { l: r.left, t: r.top }; });
  await hold(6.3, async t => { await cursor(rA.l + 26 + ease(t) * 1140, rA.t + 150); });
  // 3. Cargar un quipu real
  await hide();
  await cap('Cargamos un quipu real del corpus: QU0333, de Nazca, con 332 cuerdas');
  await scrollTo((await top('#sel')) - 90, 1.5);
  await hold(1.0);
  await page.setInputFiles('#file', csv);
  await page.waitForFunction(() => document.getElementById('tB').textContent.includes('QU0333'));
  await hold(1.5);
  await hold(3.0, async t => { await page.evaluate(v => { document.querySelectorAll('.strip')[1].scrollLeft = v; }, ease(t) * 900); });
  // 4. Barajar
  await cap('Barajamos sus cuerdas y volvemos a medir, una y otra vez');
  await hold(0.8);
  await hold(6.5, async (t, i) => { if (i % 5 === 0) await page.evaluate(() => once()); });
  await page.evaluate(() => showReal());
  await hold(1.2);
  // 5. La tabla
  await cap('Cada rasgo, real frente al promedio de 999 barajados');
  await scrollTo((await top('#tT')) - 30, 1.6);
  await hold(6.0);
  // 6. Dos tipos de azar
  await cap('Dos tipos de azar. Con el estricto, solo dentro de cada grupo, la respuesta cambia');
  await scrollTo((await top('#nulo')) - 300, 1.4);
  await hold(0.8);
  await page.selectOption('#nulo', 'grupo');
  await hold(1.4);
  await scrollTo((await top('#tT')) - 30, 1.4);
  await hold(4.5);
  // 7. Verificación de las sumas
  await cap('Las sumas del modelo, verificadas: 2.000 estatales y 1.880 locales');
  await scrollTo((await top('#tV')) - 30, 1.6);
  await hold(6.0);
  // 8. Cierre
  await cap('Código abierto: github.com/Twynzen/cheqaq-yupay');
  await scrollTo(0, 1.6);
  await hold(3.6);
  console.log('fotogramas', n, 'segundos', (n / FPS).toFixed(1));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
