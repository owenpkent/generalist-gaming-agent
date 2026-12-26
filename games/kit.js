// Shared kit for our own practice games: canvas, input, seeded look, menus, game over, score.
// Kit.run(def): def.create(rng, look) makes one run: {update(dt, input), draw(g), score, over, state()}.
'use strict';
const Kit = (() => {
  const W = 800, H = 500;
  // The runner seeds Math.random, so everything below follows from the seed.
  const seed = Math.floor(Math.random() * 2 ** 32);
  const stream = s => () => {
    s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const tools = next => ({
    next, range: (a, b) => a + (b - a) * next(), int: (a, b) => a + Math.floor((b - a + 1) * next()),
    pick: list => list[Math.floor(next() * list.length)]
  });
  const style = tools(stream(seed)), hue = style.int(0, 359), dark = style.next() < 0.6;
  const look = {
    hue, dark,
    font: style.pick(['system-ui, sans-serif', 'Georgia, serif', 'monospace']),
    back: `hsl(${hue} 35% ${dark ? 12 : 88}%)`, far: `hsl(${hue} 30% ${dark ? 20 : 78}%)`,
    ink: dark ? '#f2f2f2' : '#1c1c1c', solid: `hsl(${(hue + 40) % 360} 35% ${dark ? 45 : 40}%)`,
    hero: `hsl(${(hue + 180) % 360} 85% ${dark ? 62 : 45}%)`, prize: `hsl(${(hue + 120) % 360} 80% ${dark ? 60 : 40}%)`,
    round: style.pick([0, 6, 14])
  };

  const canvas = document.createElement('canvas'), g = canvas.getContext('2d');
  canvas.width = W; canvas.height = H;
  document.documentElement.style.cssText = document.body.style.cssText =
    `margin:0;height:100%;overflow:hidden;background:${look.back}`;
  document.body.append(canvas);

  const input = {held: new Set(), pressed: [], x: 0, y: 0, left: false, downs: [], ups: []};
  addEventListener('keydown', e => {
    if (!e.repeat) input.pressed.push(e.key.length === 1 ? e.key.toLowerCase() : e.key);
    input.held.add(e.code); e.preventDefault();
  });
  addEventListener('keyup', e => input.held.delete(e.code));
  addEventListener('blur', () => input.held.clear());
  addEventListener('contextmenu', e => e.preventDefault());
  const point = e => { const r = canvas.getBoundingClientRect(); input.x = e.clientX - r.left; input.y = e.clientY - r.top; };
  addEventListener('mousemove', point);
  addEventListener('mousedown', e => { point(e); input.left ||= e.button === 0; input.downs.push({x: input.x, y: input.y, button: e.button}); });
  addEventListener('mouseup', e => { point(e); if (e.button === 0) input.left = false; input.ups.push({x: input.x, y: input.y, button: e.button}); });

  const text = (s, x, y, size, color = look.ink, align = 'center') => {
    g.font = `${size}px ${look.font}`; g.textAlign = align; g.textBaseline = 'middle'; g.fillStyle = color; g.fillText(s, x, y);
  };
  const box = (x, y, w, h, color, r = look.round) => {
    g.fillStyle = color; g.beginPath(); g.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2)); g.fill();
  };
  const button = b => { box(b.x - 90, b.y - 21, 180, 42, look.solid); text(b.label, b.x, b.y + 1, 20, '#fff'); };
  const hit = (b, p) => Math.abs(p.x - b.x) <= 90 && Math.abs(p.y - b.y) <= 21;

  function run(def) {
    let state = 'menu', page = null, world = null, runs = 0, since = 0, clock = 0, last = null;
    const start = () => { world = def.create(tools(stream(seed + 7919 * ++runs)), look); state = 'playing'; since = clock; };
    const wants = how => how.key ? input.pressed.includes(how.key)
      : how.keys ? input.pressed.some(k => how.keys.includes(k))
      : how.click ? input.downs.some(d => d.button === 0)
      : input.downs.some(d => d.button === 0 && hit(how.button, d));

    function menu() {
      if (page) {                                              // a side page, with a way back
        if (input.downs.some(d => hit({x: 400, y: 435}, d)) || input.pressed.includes('Escape')) page = null;
        return;
      }
      const other = (def.menu.others || []).find(b => input.downs.some(d => hit(b, d)));
      if (other) page = other;
      else if (wants(def.menu)) start();
    }
    function over() {
      if (def.over.back) { if (clock - since > def.over.back) state = 'menu'; }
      else if (clock - since > 0.5 && wants(def.over)) start();
    }
    function backdrop() {
      for (let i = 0; i < 14; i++) box((i * 97 + clock * (20 + i * 3)) % 860 - 40, (i * 61) % H, 26, 26, look.far);
    }
    function draw() {
      g.fillStyle = look.back; g.fillRect(0, 0, W, H);
      if (state === 'menu') {
        backdrop();
        if (page) { text(page.label, 400, 90, 36); page.lines.forEach((s, i) => text(s, 400, 170 + 34 * i, 20)); button({x: 400, y: 435, label: 'BACK'}); return; }
        text(def.title, 400, 100, 48, look.hero); text(def.menu.say, 400, 165, 20);
        for (const b of [...(def.menu.others || []), ...(def.menu.button ? [def.menu.button] : [])]) button(b);
        return;
      }
      if (state === 'over' && def.over.panel) {                 // looks nothing like the menu, and keeps moving
        for (let i = 0; i < 60; i++) box((i * 53) % W, (i * 37 + clock * (60 + i)) % (H + 20) - 20, 8, 14, `hsl(${i * 40} 70% 55%)`, 0);
        text(def.over.panel, 230, 190, 56); text('Score ' + world.score, 230, 260, 30); button(def.over.button); return;
      }
      world.draw(g);
      text('Score ' + world.score, 14, 20, 20, look.ink, 'left');
      if (state === 'over') { text(def.over.say, 400, H - 24, 18); if (def.over.back) text('GAME OVER', 400, 230, 48); }
    }
    function frame(now) {
      const dt = last === null ? 0 : Math.min(0.1, Math.max(0, (now - last) / 1000));
      last = now; clock += dt;
      if (state === 'menu') menu();
      else if (state === 'over') over();
      else { world.update(dt, input); if (world.over) { state = 'over'; since = clock; } }
      input.pressed.length = input.downs.length = input.ups.length = 0;
      draw();
      requestAnimationFrame(frame);
    }
    // For our score reader and scripted players only. Nothing here is drawn.
    globalThis.__ours = {
      read: () => ({state: state === 'over' ? 'terminal' : state, value: world ? world.score : 0}),
      state: () => ({state, page: page && page.label, runs, over_for: clock - since, menu: def.menu, end: def.over, ...(world ? world.state() : {})})
    };
    requestAnimationFrame(frame);
  }
  return {W, H, look, text, box, run};
})();
