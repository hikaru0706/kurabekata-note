// やり直しを試す: 同じ比べを何度もやり直したら、区間と「1 回だけの比べ」はどう揺れるか。
// 点の作り方: 点(種 s, 方法 m) = μ + b_s + d·[m = 工夫あり] + ε_{s,m}
//   b_s ~ N(0, σ_b²)  種による揺れ（工夫あり・なしの両方に同じだけ乗る）
//   ε ~ N(0, σ_e²)    同じ種でも残る揺れ。同じ種どうしの差の標準偏差は σ_d = √2·σ_e
(function () {
  const $ = (id) => document.getElementById(id);
  const root = $('tm');
  if (!root) return;
  const T975 = [0, 12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228, 2.201, 2.179, 2.160, 2.145,
    2.131, 2.120, 2.110, 2.101, 2.093, 2.086, 2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042];
  const tq = (df) => (df < T975.length ? T975[df] : 1.96 + 2.4 / df);
  const PRESETS = {
    tile: { d: 0.013, sb: 0.018, sd: 0.0135, n: 7 },
    dense: { d: 0.000, sb: 0.018, sd: 0.0094, n: 7 },
    prize: { d: 0.005, sb: 0.018, sd: 0.0135, n: 7 },
  };
  const S = Object.assign({}, PRESETS.tile);
  let seed = 20261221;
  function rnd() { // mulberry32
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  function gauss() {
    let u = 0; while (u === 0) u = rnd();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rnd());
  }
  function Phi(x) { // 標準正規の分布関数（Abramowitz–Stegun 7.1.26）
    const s = x < 0 ? -1 : 1, z = Math.abs(x) / Math.SQRT2, t = 1 / (1 + 0.3275911 * z);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-z * z);
    return 0.5 * (1 + s * y);
  }
  // 1 回の研究: n 本の種で、工夫あり・なしを同じ種から作る
  function study(n) {
    const se = S.sd / Math.SQRT2, diffs = [], A = [], B = [];
    for (let i = 0; i < n; i++) {
      const b = S.sb * gauss();
      const a = b + S.d + se * gauss(), c = b + se * gauss();
      A.push(a); B.push(c); diffs.push(a - c);
    }
    const m = diffs.reduce((x, y) => x + y, 0) / n;
    const v = n > 1 ? diffs.reduce((x, y) => x + (y - m) ** 2, 0) / (n - 1) : 0;
    const h = n > 1 ? tq(n - 1) * Math.sqrt(v / n) : Infinity;
    return { m, lo: m - h, hi: m + h, A, B };
  }
  const fmt = (x, k = 3) => (x >= 0 ? '+' : '−') + Math.abs(x).toFixed(k);
  const pct = (x) => Math.round(100 * x) + '%';

  function draw() {
    const W = 720, rows = 20, top = 28, rh = 15, H = top + rows * rh + 74;
    const span = Math.max(0.04, S.d + 3.2 * S.sd / Math.sqrt(Math.max(S.n, 2)) * 1.6);
    const x0 = 70, x1 = W - 24, X = (v) => x0 + (v + span) / (2 * span) * (x1 - x0);
    let svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="同じ比べを 20 回やり直したときの区間">`;
    // 目盛り
    for (const v of [-span, -span / 2, 0, span / 2, span]) {
      svg += `<line x1="${X(v)}" y1="${top - 8}" x2="${X(v)}" y2="${top + rows * rh}" class="ln2"/>`;
      svg += `<text x="${X(v)}" y="${top - 12}" font-size="11" text-anchor="middle" class="mono">${v === 0 ? '0' : fmt(v)}</text>`;
    }
    svg += `<line x1="${X(0)}" y1="${top - 8}" x2="${X(0)}" y2="${top + rows * rh}" stroke="currentColor" stroke-width="1.4" style="color:var(--ink)"/>`;
    svg += `<line x1="${X(S.d)}" y1="${top - 8}" x2="${X(S.d)}" y2="${top + rows * rh}" stroke="var(--shu)" stroke-width="1.4" stroke-dasharray="5 3"/>`;
    svg += `<text x="${X(S.d) + 4}" y="${top + rows * rh + 13}" font-size="11" class="shu">本当の差 ${fmt(S.d)}</text>`;
    let hit = 0, wrong = 0;
    for (let r = 0; r < rows; r++) {
      const s = study(S.n), y = top + r * rh + rh / 2;
      const ex = s.lo > 0, bad = s.hi < 0;
      if (ex) hit++; if (bad) wrong++;
      const col = ex ? 'var(--shu)' : bad ? 'var(--ai)' : 'var(--muted)';
      const lo = Math.max(s.lo, -span), hi = Math.min(s.hi, span);
      svg += `<text x="8" y="${y + 4}" font-size="10.5" class="mono">${String(r + 1).padStart(2, ' ')}回目</text>`;
      svg += `<line x1="${X(lo)}" y1="${y}" x2="${X(hi)}" y2="${y}" stroke="${col}" stroke-width="2"/>`;
      svg += `<circle cx="${X(Math.max(-span, Math.min(span, s.m)))}" cy="${y}" r="3.6" fill="${col}"/>`;
    }
    // 1 回だけの比べ（違う種）を 42 回
    const yb = top + rows * rh + 34;
    svg += `<text x="8" y="${yb + 4}" font-size="11">1 回だけ・違う種で 42 回比べると</text>`;
    let ok = 0;
    for (let k = 0; k < 42; k++) {
      const a = S.sb * gauss() + S.d + S.sd / Math.SQRT2 * gauss(), b = S.sb * gauss() + S.sd / Math.SQRT2 * gauss();
      const good = a > b; if (good) ok++;
      const cx = 228 + k * 11.3;
      svg += good ? `<rect x="${cx}" y="${yb - 5}" width="8" height="10" fill="var(--shu)"/>`
                  : `<rect x="${cx + .5}" y="${yb - 4.5}" width="7" height="9" fill="none" stroke="var(--ink)"/>`;
    }
    svg += `<text x="${W - 24}" y="${yb + 22}" font-size="11" text-anchor="end" class="mono">塗り = 工夫ありが上に出た ${ok}/42</text>`;
    svg += '</svg>';
    $('tm-fig').innerHTML = svg;
    $('tm-run').textContent = `この 20 回で、区間が 0 より上に出たのは ${hit} 回、0 より下に出たのは ${wrong} 回。`;
  }

  function stats() {
    const pUnp = Phi(S.d / Math.sqrt(2 * S.sb * S.sb + S.sd * S.sd));
    const pPair = Phi(S.d / S.sd);
    const half = tq(S.n - 1) * S.sd / Math.sqrt(S.n);
    let need = null;
    for (let n = 2; n <= 400; n++) if (tq(n - 1) * S.sd / Math.sqrt(n) < Math.abs(S.d)) { need = n; break; }
    // 区間が 0 より上に出る確率（4000 回のやり直し）
    const keep = seed; seed = 7; let pw = 0; const R = 4000;
    for (let r = 0; r < R; r++) if (study(S.n).lo > 0) pw++;
    seed = keep;
    $('tm-unp').textContent = pct(pUnp);
    $('tm-pair').textContent = pct(pPair);
    $('tm-half').textContent = '±' + half.toFixed(3);
    $('tm-pow').textContent = pct(pw / R);
    $('tm-need').textContent = S.d === 0 ? '—（差が 0）' : need ? need + ' 本' : '400 本より多い';
    for (const el of root.querySelectorAll('[data-k]')) {
      const k = el.dataset.k, v = S[k];
      root.querySelector(`[data-v="${k}"]`).textContent = k === 'n' ? v + ' 本' : (k === 'd' ? fmt(v) : v.toFixed(4));
    }
  }
  function sync() {
    for (const el of root.querySelectorAll('[data-k]')) el.value = S[el.dataset.k];
  }
  root.addEventListener('input', (e) => {
    const k = e.target.dataset && e.target.dataset.k;
    if (!k) return;
    S[k] = k === 'n' ? parseInt(e.target.value, 10) : parseFloat(e.target.value);
    for (const b of root.querySelectorAll('[data-preset]')) b.setAttribute('aria-pressed', 'false');
    stats(); draw();
  });
  for (const b of root.querySelectorAll('[data-preset]')) {
    b.addEventListener('click', () => {
      Object.assign(S, PRESETS[b.dataset.preset]);
      for (const c of root.querySelectorAll('[data-preset]')) c.setAttribute('aria-pressed', String(c === b));
      sync(); stats(); draw();
    });
  }
  $('tm-again').addEventListener('click', draw);
  sync(); stats(); draw();
})();
