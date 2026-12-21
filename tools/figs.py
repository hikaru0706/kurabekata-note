"""図を src/fig/*.svg に書き出す。数字は ~/personal/vesuvius-ink/out/results.jsonl（読むだけ）。
  python3 -I tools/figs.py
"""
import json
import math
import pathlib
import statistics as st

ROOT = pathlib.Path(__file__).resolve().parent.parent
RES = pathlib.Path.home() / 'personal/vesuvius-ink/out/results.jsonl'
SEEDS = [('s42', 'ink9um-s42'), ('s43', 'ink9um-s43'), ('r42', 'run1-075000'), ('s44', 'base-s44'),
         ('s45', 'base-s45'), ('s46', 'base-s46'), ('s47', 'base-s47')]
# 受賞作が説明ページに書いた差（AUC）。jushou.html と同じ値。
PRIZE = [('Argus V3 − reader-v3（w058）', 0.004), ('Rectina m4 − reader-v3（14 区画の平均）', 0.0056),
         ('Argus V3 − reader-v3（w060）', 0.015)]
T6 = 2.447

rev = {}
for line in RES.open():
    r = json.loads(line)
    if r.get('order') == '_reverse':
        rev[(r['model'], r['winding'])] = r['auc']
m = lambda name: (rev[(name, 'w058')] + rev[(name, 'w060')]) / 2


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def hikaku():
    base = [m(n) for _, n in SEEDS]
    mu = st.mean(base)
    tile = [m('p384-' + s) - m('c128-' + s) for s, _ in SEEDS]
    dense = [m('ft1-dense-' + s) - m('ft1-ctrl-' + s) for s, _ in SEEDS]
    W, L, R = 720, 250, 700
    span = 0.04
    X = lambda v: L + (v + span) / (2 * span) * (R - L)
    rows = [('種による揺れ', '元のモデル 7 本（平均からのずれ）'), ('受賞作の差', '説明ページに書かれた差'),
            ('大きいタイル', '同じ種どうしの差 7 つ'), ('密なラベル', '同じ種どうしの差 7 つ')]
    top, rh = 34, 60
    H = top + rh * len(rows) + 30
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="種による揺れ・受賞作の差・2 つの工夫の差を同じ物差しで並べた図">']
    for v in (-0.04, -0.02, 0, 0.02, 0.04):
        o.append(f'<line x1="{X(v):.1f}" y1="{top - 10}" x2="{X(v):.1f}" y2="{top + rh * len(rows) - 14}" class="{"ln" if v == 0 else "ln2"}"/>')
        o.append(f'<text x="{X(v):.1f}" y="{top + rh * len(rows) + 4}" font-size="11" text-anchor="middle" class="mono">{"0" if v == 0 else f"{v:+.2f}"}</text>')
    o.append(f'<text x="{(L + R) / 2:.0f}" y="{top + rh * len(rows) + 20}" font-size="11.5" text-anchor="middle">PHerc1447 の AUC（2 区画の平均）の差</text>')
    for i, (t, sub) in enumerate(rows):
        y = top + i * rh + 10
        o.append(f'<text x="10" y="{y}" font-size="14" font-weight="700">{t}</text>')
        o.append(f'<text x="10" y="{y + 17}" font-size="11" fill="currentColor" style="fill:var(--muted)">{sub}</text>')
        if i == 0:
            lo, hi = min(base) - mu, max(base) - mu
            o.append(f'<line x1="{X(lo):.1f}" y1="{y + 4}" x2="{X(hi):.1f}" y2="{y + 4}" style="stroke:var(--ink)" stroke-width="1"/>')
            for b in base:
                o.append(f'<circle cx="{X(b - mu):.1f}" cy="{y + 4}" r="4.2" style="fill:var(--ink)"/>')
            o.append(f'<text x="{X(hi) + 8:.1f}" y="{y + 8}" font-size="11.5" class="mono">幅 {max(base) - min(base):.3f}</text>')
        elif i == 1:
            for _, v in PRIZE:
                o.append(f'<path d="M{X(v):.1f} {y - 4} l-4.5 -7 h9 z" style="fill:var(--ai)"/>')
            o.append(f'<text x="{X(0.016) + 8:.1f}" y="{y + 2}" font-size="11.5" class="mono">+0.004〜+0.015</text>')
        else:
            xs = tile if i == 2 else dense
            mean, sd = st.mean(xs), st.stdev(xs)
            h = T6 * sd / math.sqrt(len(xs))
            for x in xs:
                o.append(f'<circle cx="{X(x):.1f}" cy="{y + 4}" r="3.6" style="fill:none;stroke:var(--ink)" stroke-width="1.2"/>')
            o.append(f'<line x1="{X(mean - h):.1f}" y1="{y + 16}" x2="{X(mean + h):.1f}" y2="{y + 16}" style="stroke:var(--shu)" stroke-width="2.4"/>')
            o.append(f'<circle cx="{X(mean):.1f}" cy="{y + 16}" r="4.2" style="fill:var(--shu)"/>')
            sg = lambda v: '0.000' if abs(v) < 0.0005 else f'{v:+.3f}'
            o.append(f'<text x="10" y="{y + 33}" font-size="11.5" class="mono" style="fill:var(--shu)">{sg(mean)}［{sg(mean - h)}, {sg(mean + h)}］</text>')
    o.append('</svg>')
    return '\n'.join(o), dict(spread=max(base) - min(base), sd=st.stdev(base), tile=(st.mean(tile), st.stdev(tile)),
                              dense=(st.mean(dense), st.stdev(dense)))


def maki():
    """巻物の断面 → 1 巻きをなぞって平らにする → 表面に沿った層の束（surface volume）"""
    o = ['<svg viewBox="0 0 720 250" role="img" aria-label="巻物の断面から 1 巻きをなぞり、平らにして、表面に沿った層の束を作る流れ">',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--ink)"/></marker></defs>']
    cx, cy = 110, 118
    pts, hi = [], []
    for i in range(0, 1300):
        t = i / 100
        r = 8 + 6.2 * t
        x, y = cx + r * math.cos(t) * 1.05, cy + r * math.sin(t) * 0.82
        pts.append(f'{x:.1f},{y:.1f}')
        if 7.2 <= t <= 11.8:
            hi.append(f'{x:.1f},{y:.1f}')
    o.append(f'<polyline points="{" ".join(pts)}" style="fill:none;stroke:var(--ink)" stroke-width="2.2"/>')
    o.append(f'<polyline points="{" ".join(hi)}" style="fill:none;stroke:var(--shu)" stroke-width="4"/>')
    o.append(f'<text x="{cx}" y="228" font-size="12.5" text-anchor="middle">① CT の断面（焦げて潰れた巻物）</text>')
    o.append(f'<text x="{cx}" y="244" font-size="11" text-anchor="middle" style="fill:var(--muted)">朱 = なぞった 1 巻きの表面</text>')
    o.append('<line x1="215" y1="118" x2="262" y2="118" class="ar"/>')
    # 平らにした 1 枚
    o.append('<rect x="275" y="70" width="170" height="96" style="fill:var(--paper);stroke:var(--shu)" stroke-width="2"/>')
    for k, w in enumerate((120, 92, 134, 70)):
        o.append(f'<line x1="290" y1="{90 + k * 20}" x2="{290 + w}" y2="{90 + k * 20}" style="stroke:var(--muted)" stroke-width="5" stroke-dasharray="7 4"/>')
    o.append('<text x="360" y="228" font-size="12.5" text-anchor="middle">② 平らにした表面（u, v）</text>')
    o.append('<text x="360" y="244" font-size="11" text-anchor="middle" style="fill:var(--muted)">このままでは墨はほとんど見えない</text>')
    o.append('<line x1="455" y1="118" x2="502" y2="118" class="ar"/>')
    # 層の束
    for k in range(7):
        x, y = 520 + k * 9, 62 + k * 9
        o.append(f'<path d="M{x} {y} h130 l0 0 v74 h-130 z" style="fill:var(--paper2);stroke:var(--ink)" stroke-width="1"/>')
    o.append('<path d="M574 116 h40" style="stroke:var(--shu)" stroke-width="6"/>')
    o.append('<text x="610" y="228" font-size="12.5" text-anchor="middle">③ 表面に沿った層の束</text>')
    o.append('<text x="610" y="244" font-size="11" text-anchor="middle" style="fill:var(--muted)">ink_9um は 17 層を読み、墨の確率を 1 枚出す</text>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    svg, info = hikaku()
    (ROOT / 'src/fig/hikaku.svg').write_text(svg, encoding='utf-8')
    (ROOT / 'src/fig/maki.svg').write_text(maki(), encoding='utf-8')
    print('hikaku.svg', {k: (round(v, 4) if isinstance(v, float) else tuple(round(x, 4) for x in v)) for k, v in info.items()})
