"""ページの「試す」の数字を標準ライブラリで出す（tamesu.js と同じ式）。  python3 -I tools/verify.py"""
import math, random, statistics as st
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
        11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086}
tq = lambda df: T975.get(df, 1.96 + 2.4 / df)
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
P = {'tile': (0.013, 0.018, 0.0135, 7), 'dense': (0.0, 0.018, 0.0094, 7), 'prize': (0.005, 0.018, 0.0135, 7)}
rng = random.Random(1)
for k, (d, sb, sd, n) in P.items():
    unp = Phi(d / math.sqrt(2 * sb * sb + sd * sd)); pair = Phi(d / sd); half = tq(n - 1) * sd / math.sqrt(n)
    need = next((m for m in range(2, 400) if d and tq(m - 1) * sd / math.sqrt(m) < d), None)
    R, pw = 40000, 0
    for _ in range(R):
        x = [d + sd * rng.gauss(0, 1) for _ in range(n)]
        if st.mean(x) - tq(n - 1) * st.stdev(x) / math.sqrt(n) > 0: pw += 1
    print(f"{k}: d={d} sb={sb} sd={sd} n={n}  unpaired {unp:.3f}  paired {pair:.3f}  half ±{half:.4f}  need {need}  power {pw / R:.3f}")

# 区間のページ（kukan）の数字: 対の t、符号の数え、検出力と要る本数
xs = None
d, sd, n = 0.0126, 0.0135, 7
se = sd / math.sqrt(n); t = d / se
print(f"t = {t:.2f}, half = {tq(6) * se:.4f}, sign test p (6/7, two-sided) = {2 * (1 + 7) / 128:.3f}")
print("sd 95% interval (chi2 6 df: 1.237, 14.449):", round(sd * math.sqrt(6 / 14.449), 4), round(sd * math.sqrt(6 / 1.237), 4))
def power(dd, s, m, R=20000):
    hit = 0
    for _ in range(R):
        x = [dd + s * rng.gauss(0, 1) for _ in range(m)]
        if st.mean(x) - tq(m - 1) * st.stdev(x) / math.sqrt(m) > 0: hit += 1
    return hit / R
for dd in (0.013, 0.0065):
    need = next(m for m in range(3, 80) if power(dd, 0.0135, m, 8000) >= 0.8)
    print(f"d={dd}: power at 7 = {power(dd, 0.0135, 7):.2f}; 80% power needs about {need} seeds")
