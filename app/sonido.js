/* Sonidos de Kueri, hechos con Web Audio: sin archivos de audio ni librerías.

   Sonido.toca('bien')     planeta, boton, elegir, bien, mal, estrella, nivel
   Sonido.musica(true)     enciende o apaga la música (true o false)
   Sonido.efectos(true)    enciende o apaga los efectos (true o false)

   La música empieza sola con el primer toque y se pausa al salir de la app. */
const Sonido = (() => {
  // Para ajustar: volumen de la música, de los efectos, y a cuánto baja la música cuando suena un efecto.
  const VOL = {musica: .65, efectos: 1.6, baja: .5};

  // ---------- Notas: todo está en re mayor, así cualquier efecto combina con la música ----------
  const SEMI = {D: -7, E: -5, 'F#': -3, G: -2, A: 0, B: 2};
  const hz = n => 440 * 2 ** ((SEMI[n.slice(0, -1)] + (n.slice(-1) - 4) * 12) / 12);
  const azar = (a, b) => a + Math.random() * (b - a);
  const otro = (lista, usados) => { const l = lista.filter(x => !usados.includes(x)); return l[Math.random() * l.length | 0]; };

  let ctx = null, sal, mus, eco, ruido, onda; // mus: las dos salidas de la música, directa y con eco

  const ganancia = (v, dest) => { const g = ctx.createGain(); g.gain.value = v; g.connect(dest); return g; };
  const paneo = (p, dest) => { if (!ctx.createStereoPanner) return ganancia(1, dest); const s = ctx.createStereoPanner(); s.pan.value = p; s.connect(dest); return s; };

  function prepara(c) {
    ctx = c;
    // Un limitador suave al final: si se juntan muchos sonidos, no se distorsiona.
    const lim = ctx.createDynamicsCompressor(); lim.threshold.value = -9; lim.knee.value = 9; lim.ratio.value = 8; lim.attack.value = .004; lim.release.value = .18; lim.connect(ctx.destination);
    sal = ganancia(1, lim);
    // Eco de sala amplia: ruido que se apaga y se oscurece.
    const n = 3.4 * ctx.sampleRate | 0, b = ctx.createBuffer(2, n, ctx.sampleRate);
    for (let k = 0; k < 2; k++) {
      const d = b.getChannelData(k); let y = 0;
      for (let i = 0; i < n; i++) {
        const t = i / n, x = (Math.random() * 2 - 1) * Math.min(1, i / (ctx.sampleRate * .02)) * (1 - t) * Math.exp(-4.2 * t);
        y += (.42 - .34 * t) * (x - y); d[i] = y;
      }
    }
    eco = ctx.createConvolver(); eco.buffer = b; eco.connect(ganancia(.9, sal));
    mus = [sal, eco].map(d => ganancia(1, ganancia(VOL.musica, d)));
    ruido = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
    const r = ruido.getChannelData(0); for (let i = 0; i < r.length; i++) r[i] = Math.random() * 2 - 1;
    onda = new Float32Array(65).map((_, i) => Math.sin(Math.PI * i / 64) ** 2); // sube y baja sin esquinas
  }

  // ---------- Timbres ----------
  // p: [múltiplo de la nota, fuerza, cuánto dura respecto a la nota]; a: ataque; golpe: toque del mazo
  const TIMBRE = {
    madera:  {p: [[1, 1, 1], [2, .1, .5], [3.95, .16, .22], [9.1, .035, .08]], a: .003, golpe: .1},
    cristal: {p: [[1, 1, 1], [2, .2, .7], [3, .05, .4], [5.2, .035, .16]], a: .006, golpe: 0},
    fieltro: {p: [[1, 1, 1], [2, .3, .6], [3, .09, .4], [4, .035, .25]], a: .018, golpe: .03}
  };

  // Una nota que se golpea y se apaga sola. v: volumen, d: duración, mojado: cuánto eco.
  function nota(tim, t, f, {v, d, pan = 0, seco, mojado}) {
    const T = TIMBRE[tim], p = paneo(pan, seco), envio = ganancia(mojado, eco);
    p.connect(envio);
    for (const [m, k, l] of T.p) {
      const o = ctx.createOscillator(), g = ctx.createGain(), dur = d * l;
      o.frequency.value = f * m;
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v * k, t + T.a);
      g.gain.setTargetAtTime(0, t + T.a, dur / 4);
      o.connect(g); g.connect(p); o.start(t); o.stop(t + T.a + dur * 2);
    }
    if (T.golpe) mazo(t, v * T.golpe * 4, Math.min(f * 3, 2400), p);
    // Suelta todo cuando terminó, para no gastar batería.
    const fin = ctx.createOscillator(); fin.connect(ganancia(0, p)); fin.start(t); fin.stop(t + T.a + d * 2 + .1);
    fin.onended = () => { p.disconnect(); envio.disconnect(); };
  }

  // El roce del mazo al tocar: ruido muy corto y suave.
  function mazo(t, v, f, dest) {
    const s = ctx.createBufferSource(), b = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = ruido; b.type = 'bandpass'; b.frequency.value = f; b.Q.value = .6;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .001); g.gain.setTargetAtTime(0, t + .001, .0067);
    s.connect(b); b.connect(g); g.connect(dest); s.start(t, Math.random() * .5); s.stop(t + .041);
  }

  // Una voz larga que aparece y se va como una nube.
  function capa(t, f, dur, v, bus) {
    const p = paneo(azar(-.4, .4), bus.seco), envio = ganancia(.5, bus.mojado), l = ctx.createBiquadFilter(), g = ctx.createGain();
    p.connect(envio); l.type = 'lowpass'; l.frequency.value = 700; l.Q.value = .3;
    g.gain.value = 0; g.gain.setValueCurveAtTime(onda.map(x => x * v), t, dur); g.connect(l); l.connect(p);
    [['sine', .5, -3], ['sine', .5, 3], ['triangle', .25, azar(-2, 2)]].forEach(([tipo, k, c], i) => {
      const o = ctx.createOscillator();
      o.type = tipo; o.frequency.value = f; o.detune.value = c + azar(-1, 1); o.connect(ganancia(k, g)); o.start(t); o.stop(t + dur);
      if (!i) o.onended = () => { p.disconnect(); envio.disconnect(); };
    });
  }

  // ---------- Música: notas sueltas de piano suave que se componen con azar mientras suenan ----------
  const NOTAS = [['D4', 'F#4', 'A4', 'B4', 'D5', 'E5', 'A5'], ['B3', 'D4', 'E4', 'F#4', 'A4', 'B4', 'F#5'],
                 ['G3', 'D4', 'A4', 'B4', 'D5', 'E5'], ['A3', 'E4', 'F#4', 'B4', 'D5', 'E5', 'B5']];
  const FONDO = [['D3', 'A3'], ['B3', 'F#4'], ['G3', 'D4'], ['A3', 'E4']];

  // Devuelve una función que escribe la música que falta hasta el segundo h.
  function pieza(t0, bus) {
    let t = t0 + .4, tf = t0, g = 0, cambia = t0 + azar(24, 36), usadas = [];
    return h => {
      while (tf < h) { FONDO[g].forEach(n => capa(tf, hz(n), 21, .021, bus)); tf += azar(10, 12); }
      while (t < h) {
        if (t > cambia) { g = otro([0, 1, 2, 3], [g]); cambia = t + azar(22, 38); } // pasa a otro color
        const cuantas = Math.random() < .3 ? 1 : Math.random() < .65 ? 2 : 3;
        for (let k = 0; k < cuantas; k++) {
          const n = otro(NOTAS[g], usadas); usadas = [n, ...usadas].slice(0, 3);
          nota('fieltro', t, hz(n), {v: azar(.029, .05) * (n.endsWith('5') ? .7 : 1), d: azar(3, 4.5), pan: azar(-.5, .5), seco: bus.seco, mojado: .7});
          t += azar(.45, 1.5);
        }
        t += azar(1.6, 4.6); // silencio entre frases
      }
    };
  }

  // ---------- Efectos ----------
  // N(inicio, timbre, segundos después, nota, volumen, duración, eco, lado). dura: cuándo vuelve a subir la música.
  const N = (T, tim, s, n, v, d, mojado = .22, pan = 0) =>
    nota(tim, T + s, hz(n) * 2 ** (azar(-3, 3) / 1200), {v: v * VOL.efectos, d, mojado, pan, seco: sal});
  const EFECTOS = {
    planeta: {dura: .8, suena(T) { N(T, 'cristal', 0, 'A4', .13, 1.1, .4); N(T, 'cristal', .09, 'E5', .1, 1.3, .5); }},
    boton: {dura: .3, suena(T) { N(T, 'madera', 0, 'A4', .15, .22, .12); N(T, 'madera', .06, 'D5', .15, .32, .15); }},
    elegir: {dura: .15, suena(T) { N(T, 'madera', 0, 'F#5', .13, .16, .08); }},
    bien: {dura: .8, suena(T) { N(T, 'madera', 0, 'D5', .15, .45); N(T, 'madera', .1, 'F#5', .15, .5); N(T, 'madera', .2, 'A5', .16, .8, .3); }},
    mal: {dura: .6, suena(T) { N(T, 'madera', 0, 'B4', .13, .3, .2); N(T, 'madera', .15, 'A4', .13, .5, .25); }},
    estrella: {dura: .7, suena(T) { // la segunda y la tercera seguidas suenan más arriba
      serie = T - ultima < 2.5 ? Math.min(2, serie + 1) : 0; ultima = T;
      const n = ['A5', 'B5', 'D6'][serie]; N(T, 'madera', 0, n, .13, .5, .35); N(T, 'cristal', .03, n, .04, .9, .5);
    }},
    nivel: {dura: 2.4, suena(T) {
      ['D4', 'A4', 'D5', 'F#5', 'A5'].forEach((n, i) => N(T, 'madera', i * .13, n, .15 - i * .01, .8 + i * .15, .35, (i - 2) * .15));
      ['D4', 'A4', 'D5', 'E6'].forEach((n, i) => N(T, 'madera', .86 + i * .025, n, [.13, .09, .09, .05][i], 1.8, .5));
    }}
  };
  let serie = 0, ultima = -9; // cuántas estrellas van seguidas

  // ---------- Efectos grabados ----------
  // Cada efecto se fabrica una sola vez, al abrir la app, y se guarda ya listo. Al tocar solo se reproduce:
  // así el teléfono no tiene que calcular decenas de osciladores en cada toque, que era lo que lo hacía tronar.
  const GRABADO = {}, SEG = {planeta: 3.4, boton: 1.6, elegir: 1, bien: 2.8, mal: 2.2, estrella: 2.8, nivel: 5};
  async function graba() {
    const Off = window.OfflineAudioContext || window.webkitOfflineAudioContext; if (!Off) return;
    for (const [clave, cual, paso] of [['elegir', 'elegir'], ['boton', 'boton'], ['planeta', 'planeta'], ['bien', 'bien'], ['mal', 'mal'], ['estrella0', 'estrella', 0], ['estrella1', 'estrella', 1], ['estrella2', 'estrella', 2], ['nivel', 'nivel']]) {
      const antes = [ctx, sal, mus, eco, ruido, onda], o = new Off(2, SEG[cual] * 48000 | 0, 48000);
      prepara(o); if (paso != null) { serie = paso - 1; ultima = 0; } EFECTOS[cual].suena(.004);
      [ctx, sal, mus, eco, ruido, onda] = antes; // la grabación usó su propio contexto; se regresa el de verdad
      const b = await new Promise((si, no) => { o.oncomplete = e => si(e.renderedBuffer); const q = o.startRendering(); if (q && q.catch) q.catch(no); });
      // cierra en silencio, para que no se oiga un corte al final
      for (let k = 0; k < 2; k++) { const d = b.getChannelData(k), n = 4800; for (let i = 0; i < n; i++) d[d.length - 1 - i] *= i / n; }
      GRABADO[clave] = b;
    }
    serie = 0; ultima = -9;
  }
  const grabando = graba().catch(() => {});
  const vivos = [];
  function reproduce(cual, t) {
    let clave = cual;
    if (cual == 'estrella') { serie = t - ultima < 2.5 ? Math.min(2, serie + 1) : 0; ultima = t; clave += serie; }
    const b = GRABADO[clave]; if (!b) return false;
    // si alguien toca muy rápido, el sonido más viejo se apaga suave en lugar de amontonarse
    while (vivos.length > 3) { const v = vivos.shift(); hacia(v.g, 0, t, .03); v.f.stop(t + .2); }
    const f = ctx.createBufferSource(), g = ganancia(1, ctx.destination); f.buffer = b; f.connect(g); f.start(t);
    const v = {f, g}; vivos.push(v); f.onended = () => { g.disconnect(); const i = vivos.indexOf(v); if (i >= 0) vivos.splice(i, 1); };
    return true;
  }

  // ---------- Encendido, apagado y pausa ----------
  let quiereMus = true, quiereEfe = true, tocado = false, sesion = null, reloj = 0;
  const hacia = (g, v, t, s) => g.gain.setTargetAtTime(v, t, s); // cambia de volumen sin brincos
  const escribe = () => { if (sesion) sesion.sigue(ctx.currentTime + 2.5); };

  function empieza() {
    if (sesion) return;
    const t = ctx.currentTime, seco = ganancia(0, mus[0]), mojado = ganancia(0, mus[1]);
    for (const g of [seco, mojado]) hacia(g, 1, t, .8);
    sesion = {seco, mojado, sigue: pieza(t + .1, {seco, mojado})};
    escribe(); reloj = setInterval(escribe, 500);
  }
  function termina() {
    if (!sesion) return;
    const {seco, mojado} = sesion, t = ctx.currentTime; sesion = null; clearInterval(reloj);
    for (const g of [seco, mojado]) { g.gain.cancelScheduledValues(t); hacia(g, 0, t, .35); }
    setTimeout(() => { seco.disconnect(); mojado.disconnect(); }, 2500);
  }

  // El navegador solo deja sonar después de un toque: aquí se enciende todo.
  function despierta() {
    if (document.hidden || !(quiereMus || quiereEfe)) return;
    if (!ctx) {
      const C = window.AudioContext || window.webkitAudioContext; if (!C) return;
      try { if (navigator.audioSession) navigator.audioSession.type = 'ambient'; } catch {} // convive con la música que la persona ya traiga puesta
      prepara(new C({latencyHint: 'balanced'}));
    }
    if (ctx.state != 'running') ctx.resume().catch(() => {});
    if (quiereMus) empieza();
  }
  for (const e of ['pointerdown', 'pointerup', 'touchend', 'click', 'keydown'])
    addEventListener(e, () => { tocado = true; despierta(); }, {capture: true, passive: true});

  // Al salir de la app todo se pausa; al volver, la música regresa poco a poco.
  const sale = () => { if (ctx) ctx.suspend().catch(() => {}); };
  const vuelve = () => {
    if (!ctx || document.hidden) return;
    const t = ctx.currentTime;
    for (const g of mus) { g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(0, t); hacia(g, 1, t, .7); }
    ctx.resume().catch(() => {});
  };
  document.addEventListener('visibilitychange', () => document.hidden ? sale() : vuelve());
  addEventListener('pagehide', sale); addEventListener('pageshow', e => { if (e.persisted) vuelve(); });

  function toca(cual) {
    const e = EFECTOS[cual];
    if (!e || !quiereEfe || !tocado || document.hidden) return;
    despierta(); if (!ctx) return;
    const suena = () => {
      const t = ctx.currentTime + .015;
      if (!reproduce(cual, t)) return;
      for (const g of mus) { g.gain.cancelScheduledValues(t); hacia(g, VOL.baja, t, .05); hacia(g, 1, t + e.dura, .5); }
    };
    if (ctx.state == 'running') return suena();
    const pedido = Date.now(); // recién encendido: espera un instante; si tarda mucho, mejor no suena
    ctx.resume().then(() => { if (Date.now() - pedido < 600) suena(); }, () => {});
  }

  return {
    toca, listos: grabando,
    musica(si) { quiereMus = !!si; if (!si) termina(); else if (tocado) despierta(); },
    efectos(si) { quiereEfe = !!si; }
  };
})();
