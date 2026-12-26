// The rules of our own games, without a browser: node tests/test_games.mjs
import {readFileSync} from 'node:fs';
import vm from 'node:vm';

const dir = new URL('../games/', import.meta.url), ids = Object.keys(JSON.parse(readFileSync(new URL('games.json', dir))));
const failed = [], check = (ok, why) => { if (!ok) failed.push(why); };

function load(id, seed, {kit = s => s, html = s => s} = {}) {
  const on = {}, drawn = [];
  let next = null, now = 0, s = seed;
  const g = new Proxy({}, {get: (t, k) => t[k] ?? (k === 'fillText' ? (...a) => drawn.push(a[0]) : () => {}), set: (t, k, v) => { t[k] = v; if (k === 'fillStyle') drawn.push(v); return true; }});
  const canvas = {getContext: () => g, getBoundingClientRect: () => ({left: 0, top: 0})};
  const math = Object.create(Math, {random: {value: () => (s = (s * 16807) % 2147483647) / 2147483647}});
  const box = {Math: math, console, addEventListener: (k, f) => { on[k] = f; }, requestAnimationFrame: f => { next = f; },
               document: {createElement: () => canvas, documentElement: {style: {}}, body: {style: {}, append() {}}}};
  box.globalThis = box;
  const page = readFileSync(new URL(id + '.html', dir), 'utf8').split('<script>')[1].split('</script>')[0];
  vm.runInNewContext(kit(readFileSync(new URL('kit.js', dir), 'utf8')) + '\n;' + html(page), box);
  const step = (n = 1) => { while (n--) { drawn.length = 0; const f = next; now += 50; f(now); } };
  const key = (k, code = k) => { on.keydown({key: k, code, preventDefault() {}}); step(); on.keyup({code}); };
  const click = (x, y, button = 0) => { on.mousedown({clientX: x, clientY: y, button}); step(); on.mouseup({clientX: x, clientY: y, button}); step(); };
  const begin = () => { const m = box.__ours.state().menu; m.button ? click(m.button.x, m.button.y) : m.click ? click(5, 5) : key(m.key || m.keys[0]); };
  const read = () => box.__ours.read(), state = () => JSON.parse(JSON.stringify(box.__ours.state()));
  return {step, key, click, begin, read, state, on, drawn};
}

for (const id of ids) {
  const a = load(id, 11), b = load(id, 11), c = load(id, 12);
  for (const x of [a, b, c]) { x.step(5); check(x.read().state === 'menu', id + ': does not wait in its menu'); x.begin(); x.step(20); }
  check(a.read().state === 'playing', id + ': did not start');
  check(JSON.stringify(a.state()) === JSON.stringify(b.state()), id + ': same seed, different game');
  check(JSON.stringify(a.state()) !== JSON.stringify(c.state()), id + ': another seed, same game');
  check(JSON.stringify(a.drawn) !== JSON.stringify(c.drawn), id + ': another seed, same look');
  a.step(20 * 600);
  check(a.read().value === 0, id + ': doing nothing scored ' + a.read().value);
  if (id !== 'ice_burrow') check(a.read().state !== 'playing', id + ': doing nothing never ended it');
}

// A turn-based game: still while we wait, still against a rock, finishable by its own plan, and only N restarts it.
const ice = load('ice_burrow', 5); ice.begin(); ice.step(10);
const before = JSON.stringify(ice.state().me); ice.step(200);
check(JSON.stringify(ice.state().me) === before, 'ice_burrow: moved by itself');
for (let i = 0; i < 40 && ice.state().level < 4; i++) { ice.key(ice.state().plan[0]); ice.step(15); }
check(ice.state().level === 4 && ice.read().value === 9, 'ice_burrow: its own plan does not finish levels');
for (let i = 0; i < 400 && ice.read().state === 'playing'; i++) { ice.key(['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'][i % 4]); ice.step(15); }
const last = ice.read(); ice.key('Enter'); ice.key('r'); ice.step(20);
check(last.state === 'terminal' && ice.read().state === 'terminal', 'ice_burrow: ended wrongly');
ice.key('n'); ice.step(3);
check(ice.read().state === 'playing' && ice.read().value === 0, 'ice_burrow: score kept after a restart');

// Gem Swap: a listed move scores, a swap that makes no line is undone, side pages have a way back.
const gem = load('gem_swap', 3); gem.click(400, 370); check(gem.state().page === 'SETTINGS', 'gem_swap: no settings page');
gem.click(400, 435); gem.begin(); gem.step(5);
const m = gem.state().moves[0]; gem.click(m.a.x, m.a.y); gem.click(m.b.x, m.b.y); gem.step(10);
check(gem.read().value >= 30, 'gem_swap: a good swap did not score');
const won = gem.read().value; gem.step(20 * 95); check(gem.read().state === 'terminal' && gem.read().value === won, 'gem_swap: end');
gem.click(400, 305); gem.step(); check(gem.read().state === 'terminal', 'gem_swap: old Play button still works at the end');
gem.click(650, 420); check(gem.read().state === 'playing' && gem.read().value === 0, 'gem_swap: AGAIN does not restart from 0');

// Cargo Sort: the right bay scores, the wrong one costs a life, right-click only for cracked crates.
let good = 0, cracked = 0;
const cargo = load('cargo_sort', 9); cargo.begin();
for (let i = 0; i < 900 && (good < 3 || !cracked) && cargo.read().state === 'playing'; i++) {
  cargo.step(); const st = cargo.state(), k = st.crates[0], was = cargo.read().value;
  if (!k || k.x > 700) continue;
  if (k.cracked) { cargo.click(k.x, st.belt, 2); cracked += cargo.read().value - was; continue; }
  const bay = st.bays.find(b => b.mark === k.mark);
  cargo.on.mousedown({clientX: k.x, clientY: st.belt, button: 0}); cargo.step(2);
  cargo.on.mousemove({clientX: bay.x, clientY: bay.y}); cargo.on.mouseup({clientX: bay.x, clientY: bay.y, button: 0}); cargo.step();
  good += cargo.read().value - was;
}
check(good >= 3 && cracked >= 1 && cargo.state().lives === 3, `cargo_sort: ${good} sorted, ${cracked} cracked, ${cargo.state().lives} lives`);

// Rooftop Run: a jump near each edge gets further than running straight on.
const run = load('rooftop_run', 4); run.begin();
for (let i = 0; i < 4000 && run.read().state === 'playing'; i++) {
  const st = run.state(), r = st.roofs.find(r => r.x + r.w > st.x - 15);
  if (st.ground && r.x + r.w - st.x < st.speed * 0.1) { run.on.keydown({key: ' ', code: 'Space', preventDefault() {}}); run.step(4); run.on.keyup({code: 'Space'}); }
  run.step();
}
check(run.read().value >= 5, 'rooftop_run: simple jumping reached only ' + run.read().value);
console.log('rooftop_run simple jumper:', run.read().value);

// Planted mistake: a kit that keeps the old score must be caught by the check used above.
const bad = load('gem_swap', 3, {html: s => s.replace("score: 0, over", 'score: globalThis.kept || 0, over').replace('world.score += 10 * gone.size;', 'world.score += 10 * gone.size; globalThis.kept = world.score;')});
bad.begin(); bad.step(5); const bm = bad.state().moves[0]; bad.click(bm.a.x, bm.a.y); bad.click(bm.b.x, bm.b.y); bad.step(20 * 95); bad.click(650, 420);
check(bad.read().state === 'playing' && bad.read().value !== 0, 'the planted mistake went unnoticed');

console.log(failed.join('\n') || 'games ok');
process.exit(failed.length ? 1 : 0);
