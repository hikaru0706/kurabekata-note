# Reporting and testing results from a few training runs: reading notes

Prepared 2026-12-21. Sources 1 and 2 were read in full text (arXiv PDFs, pdftotext). Source 3 is partial (see its section). "NOT VERIFIED" = not seen on a page I opened. "(mine)" = my own remark or calculation, not the authors'.

Context numbers (from the task): 7 seeds, paired AUC differences, mean +0.013, s.d. 0.0135, 95% t-interval about [0.000, 0.025] (6 d.f.), 6 of 7 seeds positive, single runs rank correctly in 31/42 ordered pairs, labelled pixels from 2 contiguous regions.

---

## 1. Agarwal et al. 2021

**Citation.** Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, Marc G. Bellemare. "Deep Reinforcement Learning at the Edge of the Statistical Precipice." NeurIPS 2021 (35th Conference; Outstanding Paper Award per the paper's footnote). arXiv 2108.13264 (v4, 5 Jan 2022). https://arxiv.org/pdf/2108.13264 ; https://proceedings.neurips.cc/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html (proceedings page not opened by me; venue read from the arXiv PDF footer). Code: rliable.

**Question.** How can one compare deep-RL algorithms on a benchmark suite reliably when only 3 to 10 training runs per task are affordable, so that statistical uncertainty is not ignored?

**Setup.**
- Formalism (Sec. 2): M tasks, N runs each, normalized scores x_{m,n}. Aggregate = map from all scores to one scalar.
- Case study (Sec. 3): Atari 100k, 26 games, five algorithms (DER, OTR, DrQ(eps), CURL, SPR), 100 independent runs per algorithm per game; a run's score = mean return over 100 evaluation episodes after training. Then subsampled with replacement to N = 3..100 runs, 100,000 times, to get sampling distributions of point estimates. SimPLe also appears in profiles (its 5 reported runs). Compute (App. A.2): 15,600 + 2,600 extra DER runs = 18,200 runs, "roughly 2400 to 3600 days of GPU training", Tesla P100, 3-5 h/run.
- Re-analysis (Sec. 5): Atari 200M (55 games, sticky actions, 8 algorithms, 5 runs each except M-IQN 3 and DreamerV2 11), DeepMind Control 100k/500k (6 tasks), Procgen (16 tasks, 10 runs).

**Main results (exact numbers, with location).**
- Few runs are the norm. Intro: "3-10 runs are prevalent in deep RL"; 5 runs x 50+ Atari games ">1000 GPU training days". Fig. 1: "Beginning with DQN on the ALE, 5 or less runs are common" (a chart of representative papers, not a survey percentage). Sec. 3: Atari 100k papers used 3 runs [6 cited], 5 runs [9 cited], 10 runs [2 cited], 20 runs [1 cited]. (mine: counting the citations gives 15 of 18 papers at 5 runs or fewer, 83%. The paper itself gives no percentage. I could not find any "share of papers" statistic in the text.)
- Point estimates vary a lot (Fig. 2 left): reported medians sit far from the centre of their own sampling distributions; "our analysis suggests that DER may in fact be better than OTR, unlike what the reported point estimates suggest" (Sec. 3).
- Sample median is biased at small N (Fig. 3, Sec. 3): for SPR the expected median at 5 runs vs 100 runs differs by +0.03, "about 36% of its mean improvement over DrQ(eps) (+0.08 points)"; sign and size of the bias depend on the algorithm. IQM bias is an order of magnitude smaller (Fig. A.17: SPR expected-median difference 0.05 vs expected-IQM difference 0.006, between 3 and 100 runs).
- How many runs are enough (Fig. 2 right, Sec. 3): folk wisdom is 20-30; the 95% CI on the median needs "closer to 50-100 runs" in Atari 100k. IQM CIs are much narrower than median CIs at every N.
- Detecting a known lift (Fig. 4, Sec. 3): two N-run experiments of SPR, one inflated by lift l%. For the median, "statistically defensible improvements" only at 25 runs (l = 25) and 100 runs (l = 10); with l = 0 "even 100 runs are insufficient, with deviations of 20% possible". IQM needs fewer runs than median (Figs. 4, A.15).
- Difference CIs (App. A.2, Fig. A.15): with 5 runs, the median improvement of DrQ(eps) over DER lies in (0.01, 0.21); of SPR over DrQ in (-0.09, 0.18). SPR over DER is "not statistically significant" at 5-15 runs although more runs show it is; "claiming 'no improvement' would be misleading".
- Stratified bootstrap CI coverage (Fig. 6, Sec. 4.1): "percentile CIs provide good interval estimates for as few as N = 10 runs for both median and IQM". The Fig. 6 caption adds that with 3 runs the bootstrap CIs underestimate the true 95% CIs. BCa was worse than percentile in this regime (App. A.5). Per-task (single-task) bootstrap CIs on a mean need 20-30 runs for near-95% coverage (App. A.3, Fig. A.18) versus 5-10 runs for the stratified aggregate CIs (Fig. A.19).
- Evaluation protocol (Fig. 5, Sec. 3): reporting maxima over training inflates scores more than the real gaps between methods; gains of CURL and SUNRISE over DER are "mostly explained" by protocol.
- IQM vs mean vs median (Sec. 4.3, Fig. 9): median ignores magnitude (zero score on nearly half the tasks does not move it); mean is dominated by outliers (e.g. DreamerV2 and M-IQN score above 50 on Jamesbond); IQM is robust yet efficient. Rankings change between metrics (Median vs IQM vs optimality gap).
- Performance profiles (Sec. 4.2, Fig. 7, Eq. 1): run-score distribution, unbiased, an outlier run moves it by at most 1/(MN) at any tau.
- Probability of improvement (Sec. 4.3, App. A.7 Eq. A.2; Fig. 12 right, Procgen): "only a 40-50% chance that UCB-DrAC improves upon PLR"; "a number of improvements reported in the existing literature are only 50-70% likely".
- Changed conclusions: Atari 200M, M-IQN vs Dopamine Rainbow median claim: "interval estimates strikingly overlap"; C51 vs DQN (Adam): overlapping CIs and profiles (Sec. 5). DM Control: "most algorithms do not consistently rank above algorithms they claimed to improve upon ... a lot of the reported improvements are spurious" (Sec. 5, Fig. 11).

**Key formulas.**
- Score distribution (Eq. 1): $\hat F_X(\tau)=\frac1M\sum_{m=1}^M\frac1N\sum_{n=1}^N \mathbf 1[x_{m,n}>\tau]$.
- IQM (verbal in paper: "discards the bottom and top 25% of the runs and calculates the mean score of the remaining 50% (= floor(NM/2) runs)"; formula is my formalization): with pooled sorted scores $x_{(1)}\le\dots\le x_{(K)}$, $K=NM$: $\mathrm{IQM}=\frac{1}{K/2}\sum_{i=\lceil K/4\rceil+1}^{\lfloor 3K/4\rfloor} x_{(i)}$.
- Optimality gap (verbal): amount by which the score falls short of target gamma = 1: $\mathrm{OG}=\frac{1}{K}\sum \max(\gamma-x_i,0)$ (my formalization).
- Probability of improvement (Sec. 4.3 and Eq. A.2): $P(X>Y)=\frac1M\sum_m P(X_m>Y_m)$, with Mann-Whitney $U$ form $P(X_m>Y_m)=\frac1{NK}\sum_{i=1}^N\sum_{j=1}^K S(x_{m,i},y_{m,j})$, $S=1$ if $y<x$, $\tfrac12$ if equal, $0$ if $y>x$. "If the probability of improvement is higher than 0.5 and the CIs do not contain 0.5, then the results are statistically significant"; upper CI > 0.75 is called "statistically meaningful" (Neyman-Pearson criterion of Bouthillier et al.) (App. A.7).
- Stratified bootstrap (Sec. 4.1): resample runs with replacement independently within each task, recompute the statistic, repeat (50,000 resamples for aggregates; 2,000 for bands and probability of improvement, App. A.5); interval = [2.5th, 97.5th] percentiles ("percentile" CI). Basic CI: $(2\hat\theta-\theta^*_{(1-\alpha/2)},\,2\hat\theta-\theta^*_{(\alpha/2)})$ (App. A.5). The median CI in Fig. 2 used the m/n bootstrap (footnote 6).
- Welch's t-test: not used by the authors; they criticize Recht's profile built on it as "only sensible when task score distributions are Gaussian" (App. A.3).

**Paper's recommendations (Table 1, Sec. 4).** Interval estimates via stratified bootstrap CIs rather than point estimates; performance profiles (score distributions) instead of per-task tables; IQM instead of mean/median; add optimality gap and average probability of improvement; report CIs for score differences when CIs overlap; avoid dichotomous significance tests ("we emphasize using statistical thinking but avoid statistical significance tests", Sec. 2 Remark); do not rely on fixed seeds (Sec. 6); release all individual runs; use one evaluation protocol (final score, not a maximum).

**Limitations.** Authors: finding the best aggregate metric "is still an open question and is often dependent on underlying normalized score distribution" (Sec. 4.3); ranking changes with the metric (Sec. 5); probability of improvement ignores size of improvement (Sec. 4.3, Sec. 5); with 3 runs bootstrap CIs undercover (Fig. 6 caption); statistical sophistication can bring new abuses (Societal Impacts). Mine: the whole method needs many tasks (M = 6 to 55) to pool across; with a single task and 7 seeds the stratified bootstrap degenerates to a per-task bootstrap, which they themselves show undercovers until 20-30 runs. The paper never treats paired designs or matched controls. Real RL evaluations only; no spatially correlated test data.

**Verbatim quotes (re-check).**
1. Sec. 1: "Ignoring the statistical uncertainty in deep RL results gives a false impression of fast scientific progress in the field."
2. Sec. 3: "folk wisdom in experimental RL suggests that 20 or 30 runs are enough. By calculating 95% confidence interval on sample medians for a varying number of runs (Figure 2, right), we find that this number is closer to 50-100 runs in Atari 100k". (the PDF has "95% confidence interval^6" with a footnote mark between "interval" and "on")
3. Sec. 4.1: "We find that percentile CIs provide good interval estimates for as few as N = 10 runs for both median and IQM scores".
4. Sec. 2 Remark: "we emphasize using statistical thinking but avoid statistical significance tests (e.g., p-value < 0.05) because of their dichotomous nature".

**Bearing on a paired seed study.**
- Their probability of improvement is the Mann-Whitney statistic over independent runs of X and Y. The analogue for the study here is the share of correct ordered pairs: 31/42 = 0.738 (mine; the 42 = 7 x 6 pairs with i != j). Paired version: 6/7 = 0.857 seeds positive. Under a normal model for paired differences, P(diff > 0) = Phi(0.013/0.0135) = Phi(0.963) = 0.832 (mine). Their "statistically meaningful" bar is an upper CI limit above 0.75 (App. A.7), so 0.74 as a point estimate would not clear it. Their Procgen numbers (50-70% likely) are only 50-70%, so 0.74-0.86 would be strong by comparison.
- Sign-test check (mine): 6 of 7 positive gives exact two-sided p = 2 x 8/128 = 0.125 (one-sided 0.0625); so the sign pattern alone does not reach 95% evidence, while the t-interval [0.0005, 0.0255] barely excludes zero. Say both in the explainer: the lower bound is at the edge.
- IQM, profiles, stratified bootstrap are for many tasks; with one metric and 7 differences the useful transfer is the principle: report an interval for the difference, report the effect, never "significant/not significant" alone, and do not trust a bootstrap of 7 values (their App. A.3 / Fig. A.18 and Colas Sec. 5.1).
- Their "stratification" idea maps to the two labelled regions: resample within each region separately (mine). With only two regions this gives almost no information about between-region variability (mine).

**Explainer hooks.**
- Definitions: run vs seed (footnote 3: fixing a seed may not control all randomness, e.g. GPU non-determinism); point estimate vs interval estimate; sampling distribution; bias of the median; trimmed mean / IQM; stochastic dominance; probability of improvement; coverage of a CI.
- Figures worth redrawing: (a) sampling distribution of a reported median from 3, 5, 10, 25, 100 runs, showing the reported number landing in a tail (Fig. 2 left); (b) CI width for median vs IQM against N, median still wide at 50 runs (Fig. 2 right); (c) "same experiment twice" check: lift l = 0 vs 10 vs 25 and how many runs it takes to tell them apart (Fig. 4); (d) tail-distribution plot with the area-under-curve = mean reading (Fig. 7, 8); (e) probability-of-improvement bars with CI around 0.5 (Fig. 12 right). All redrawn with our own data.

---

## 2. Colas, Sigaud, Oudeyer 2018

**Citation.** Cedric Colas, Olivier Sigaud, Pierre-Yves Oudeyer. "How Many Random Seeds? Statistical Power Analysis in Deep Reinforcement Learning Experiments." arXiv:1806.08295 (v2, 5 Jul 2018). https://arxiv.org/pdf/1806.08295 . No venue stated on the PDF (arXiv-only as read). Code: github.com/flowersteam/rl-difference-testing (per footnote).

**Question.** For two RL algorithms, how does the number of random seeds relate to type I and type II error of a Welch t-test and a bootstrap-CI test, and how many seeds are needed?

**Setup.** Two algorithms on Half-Cheetah (OpenAI Gym). Performance = mean over the last 10 evaluation points (100 evaluation episodes).
- Example 1: both "algorithms" are the same DDPG (OpenAI baselines), N = 5 seeds each: a deliberate false-positive demonstration.
- Example 2: DDPG with action noise (Algo1) vs parameter-space noise (Algo2), pilot n = 5 then N = 10.
- Example 3 / Sec. 5.1: type I error measured empirically from 42 runs of one algorithm, randomly split into two groups of N (N = 2..21), 1000 repetitions (T = 1000 suggested).
- Sec. 5.2: simulated normal variables (sigma = 1, means 3 and 3 + eps) to show the effect of mis-estimating s.d. from a pilot of n = 5.

**Main results (location).**
- Ex. 1 (Sec. 3.2): N = 5, same algorithm twice: Welch p = 0.031, bootstrap CI for mean difference [259, 1564]; both tests "passed", which is a type-I error (known because it is the same algorithm). Sec. 5.1 puts the chance of this at "around 10% for the bootstrap test and above 5% for the Welch's t-test" at N = 5.
- Ex. 2 pilot (Sec. 4.1), n = 5: means (3523, 4905), s.d. (1341, 990), x_diff = 1382; Welch p = 0.1 (does not reject), bootstrap CI [795, 2692] (rejects). The two tests disagree.
- Power (Sec. 4.2, Fig. 4), alpha = 0.05, s = (1341, 990), eps = 1382: beta = 0.51 at N = 5 (49% power); beta = 0.19 at N = 10 (meets beta <= 0.2). Fig. 4 shows beta falling with N and rising for smaller eps (curves for eps = 0.1x to 1.0x of x1).
- Ex. 2 full run (Sec. 4.3), N = 10: means (3690, 5323), s.d. (1086, 1454); Welch p = 0.0037; bootstrap CI [732, 2612]; both reject.
- Type I error vs N (Sec. 5.1, Fig. 6): empirical false-positive rates are "much larger than the supposedly enforced value alpha = 0.05" for small N. Bootstrap test at small N: "the probability of type-I error (about 10%) is under-evaluated by the test (5%)". Welch test is closer to nominal because t_alpha is large at small N, but still "slightly under-evaluated" (their data look bimodal).
- Sample-size pitfall (Sec. 5.2, Figs. 7-8): s.d. from n = 5 underestimates sigma on average (mean error -0.059; one standard deviation worse, -0.40). For eps = 0.9, beta = 0.2 needs N = 17 with correct s.d. but only N = 7 with s.d. under-estimated by 0.40, i.e. power planning from a small pilot understates needed N.
- Recommended numbers (Conclusion): bootstrap test not with fewer than N = 20 samples; pilot of at least n = 20; N larger than the power analysis prescribes. (Internal inconsistency: Sec. 5.1 says "< 10" for the bootstrap test; Message 4 and the Conclusion say 20.)
- Multiple comparisons: false positives grow linearly with the number of experiments; use Bonferroni alpha/N_E (Sec. 2.2).

**Key formulas.**
- Mean and s.d.: $\bar x=\frac1N\sum x_i$, $s=\sqrt{\frac1{N-1}\sum(x_i-\bar x)^2}$ (Eq. 1). Difference of independent normals: $\sigma_{diff}=(\sigma_1^2+\sigma_2^2)^{1/2}$.
- Welch's t and Welch-Satterthwaite d.f. (Eq. 4): $t=\dfrac{\bar x_{diff}}{\sqrt{s_1^2/N_1+s_2^2/N_2}}$, $\nu\approx\dfrac{(s_1^2/N_1+s_2^2/N_2)^2}{\frac{s_1^4}{N_1^2(N_1-1)}+\frac{s_2^4}{N_2^2(N_2-1)}}$.
- p-value (Eq. 5): $p=1-\int_{-\infty}^t T^\nu_{distrib}(\tau)d\tau$.
- Type II error (Eqs. 6-8): $\beta=\mathrm{CDF}_{H_0}(t_\alpha-t_\epsilon)=\int_{-\infty}^{t_\alpha-t_\epsilon}T^\nu_{distrib}(\tau)\,d\tau$, power $=1-\beta$; $t_\epsilon$ is the t-value of the effect size eps (computed from eps and the same standard error). No closed form for N: beta is evaluated numerically over N.
- Bootstrap CI test (Sec. 3.2): draw B (> 1000) resamples of size N with replacement from each algorithm's sample, difference of means each time, take the 100(alpha/2) and 100(1-alpha/2) percentiles; reject if 0 is outside.
- (mine) Reproduction check of their numbers with a one-sided noncentral-t calculation: beta = 0.486 at N = 5 (paper 0.51) and 0.193 at N = 10 (paper 0.19); close, differences from their central-t shift approximation and d.f.

**Paper's recommendations.** See "Final recommendations" in Conclusion: use Welch's t-test over the bootstrap CI test; alpha < 0.05 to keep true false-positive rate under 5%; correct for multiple comparisons; pilot study n >= 20; N larger than power analysis says. Also: report both error types, estimate alpha empirically from your own data.

**Limitations.** Authors: tests assume independence, normality (data may be bimodal), enough samples; s.d. estimates from small pilots are poor; bootstrap needs a sample that represents the distribution. Mine: one environment, one algorithm for the empirical alpha study (42 runs); tests are two-sample (unpaired); their s_diff = sqrt(s1^2+s2^2) assumes independent runs, which is not true for matched seeds; no venue/peer review seen; Kolmogorov-Smirnov dismissed in a footnote with a brief reason only.

**Verbatim quotes.**
1. Sec. 5.1: "the bootstrap confidence interval test should not be used with small sample sizes (< 10)."
2. Conclusion: "the bootstrap test should not be used with less than N = 20 samples and tighter significance level should be used to enforce a reasonable false positive rate (< 0.05)."
3. Sec. 3.1: "t < t_alpha does not mean there is no difference between the performances of both algorithms. It only means there is not enough evidence to prove its existence".
4. Final recommendations: "Use larger sample size N than the one prescribed by the power analysis."

**Bearing on a paired seed study.** (mine, arithmetic from numpy/scipy, run with an existing venv, no installs)
- The paired design is the one-sample case on differences (they themselves reduce to H0: mu_diff = 0, Sec. 2.1), with s_diff = 0.0135 directly (no sqrt(s1^2+s2^2)). t = 0.013 / (0.0135/sqrt 7) = 0.013 / 0.005103 = 2.548; two-sided p = 0.0436 (6 d.f.). 95% interval: t_{0.975,6} = 2.447, half-width 2.447 x 0.005103 = 0.01249, so [0.0005, 0.0255], matching the stated [0.000, 0.025].
- Power with N = 7 seeds, two-sided alpha = 0.05, noncentral t, assuming the true effect and s.d. equal the observed: 0.57 (one-sided 0.73). Beta ~ 0.43 is far above their 0.2 requirement. N needed for 80% power: 11 seeds (power 0.77 at 10, 0.86 at 12).
- If the true effect is half as large (0.0065): power at 7 seeds 0.19; 80% needs 36 seeds. For 0.0095: power 0.35, 80% needs 18.
- Their Sec. 5.2 warning applies fully: s.d. from 7 differences has a 95% interval of [0.0087, 0.0297] (chi-square, 6 d.f.); power at 7 seeds is 0.91 / 0.57 / 0.17 for s.d. 0.0087 / 0.0135 / 0.0297. So "7 seeds are enough for 0.013" is not supported: the result is a borderline detection, and any prospective plan from this pilot should add seeds (their advice: more than prescribed, pilot >= 20).
- Bootstrap over 7 paired differences: not recommended by both papers (Colas bootstrap type I about 10% at N around 5; Agarwal per-task bootstrap CIs undercover until 20-30 runs). Use the t-interval for the seed axis; keep the bootstrap for the spatial axis only.
- Reading the p = 0.044 correctly: Colas Message 1, a significant difference is not absolute truth; Agarwal avoids the dichotomy; report the interval and effect size.
- Multiple comparisons: if several training changes are tested, Bonferroni alpha/N_E (Sec. 2.2).

**Explainer hooks.**
- Definitions: null/alternative hypothesis, p-value, type I (false positive), type II (false negative), power = 1 - beta, effect size, Welch's test, bootstrap CI, why alpha is "enforced" only under assumptions.
- Figures to redraw: beta vs N for several effect sizes with the 0.2 line (Fig. 4), here with our numbers (effect 0.013, s.d. 0.0135, power curve 0.57 at N = 7, 0.77 at 10, 0.86 at 12); empirical false-positive rate vs N for t and bootstrap (Fig. 6); the "same algorithm twice looks different" demonstration (Fig. 1 / Ex. 1) as a null simulation with our own seeds; s.d. estimate scatter at n = 5 vs 20 (Fig. 7).

---

## 3. Short textbook-level sources

**Paired t-interval.** Highline College, "9.2: Paired Samples for Two Means" (Kozak, Statistics Using Technology, LibreTexts), https://stats.libretexts.org/Courses/Highline_College/Statistics_Using_Technology_(Kozak)/09%3A_Two-Sample_Interference/9.02%3A_Paired_Samples_for_Two_Means . Opened and read. It says: the interval is "d-bar - E < mu_d < d-bar + E" with "E = t_c s_d / sqrt(n)", where "t_c is the critical value where degrees of freedom df = n - 1" (n = number of pairs). Assumptions: "A random sample of n pairs is taken"; "The population of the difference between random variables is normally distributed"; "the t-test is fairly robust to the assumption if the sample size is large". Application: n = 7 pairs, df 6, t_c = 2.447, as computed above. Caveat (mine): with n = 7 the normality of differences cannot be checked well, and the "large sample" robustness does not help. Other candidates (Penn State STAT 500 page 7.3, Sheffield note) appeared only in search snippets; Penn State page failed to open (certificate error); NOT VERIFIED beyond the snippet.

**Moving-block bootstrap.** Primary: H. R. Kunsch (1989), "The Jackknife and the Bootstrap for General Stationary Observations," Annals of Statistics 17(3):1217-1241, doi 10.1214/aos/1176347265. NOT VERIFIED from the primary: the Project Euclid page and PDF were blocked or empty for me; what follows is from a search-engine summary of its abstract only: replicates are built by drawing blocks of length l at random with replacement from the overlapping blocks; consistency under suitable conditions when l = l(n) goes to infinity and l(n)/n goes to 0. A secondary source I did open states the algorithm explicitly: Pilavakis, Paparoditis, Sapatinas, arXiv 1711.01070, Sec. 2.2: "split the data into overlapping blocks of length b and ... obtain the bootstrapped pseudo-time series by joining together the k independently and randomly selected blocks"; "for weakly dependent time series" it imitates the dependence "if the block length b increases to infinity, at some appropriate rate, as the sample size n increases".
Caveat (mine): this theory is for one-dimensional stationary sequences. Applying it to 2-D pixel blocks is an extension I have no source for here, and with only two contiguous labelled regions the number of effectively independent units is tiny; a block bootstrap interval will reflect within-region variation but cannot show how the result would change on a third region. State that in the explainer.

---

## 4. Check against ~/personal/research-notes/paper-b/related/variance.md (not edited)

- **agarwal2021precipice**: "NeurIPS 2021. Few-run point estimates mislead; use interval estimates, performance profiles, IQM (rliable)." MATCHES. (Venue and rliable name confirmed in the PDF; the proceedings URL itself I did not open. The note omits probability of improvement, optimality gap and the 50-100-run finding, which are also central.)
- **colas2018seeds**: "arXiv 1806.08295 (no venue on page). Tutorial on number of seeds vs. type I/II error for t-test and bootstrap CI; no explicit seed count in abstract." MATCHES. (Abstract indeed gives no seed count; the body does: N = 10 in the worked example, bootstrap test not under 20 samples, pilot n >= 20. The abstract says "tutorial paper", consistent.)

## 5. Findings most useful for the explainer
1. The paired result is borderline by both papers' standards: t = 2.55, p = 0.044, interval [0.0005, 0.0255]; sign test 6/7 gives p = 0.125; power at 7 seeds is only about 0.57 for the observed effect (80% needs 11 seeds; 36 if the true effect is half).
2. Both papers warn against a bootstrap on a handful of runs (Colas: about 10% false positives at N around 5, advises 20+; Agarwal: per-task bootstrap needs 20-30 runs), so use the t-interval over seeds and reserve the block bootstrap for the spatial axis.
3. Small-N s.d. estimates are the trap (Colas Fig. 8: needed N 17 vs 7): the s.d. 0.0135 itself has a 95% interval [0.0087, 0.0297].
4. Agarwal's probability of improvement has a direct analogue here: 31/42 = 0.74 (single runs) vs 6/7 = 0.86 (paired); they say published claims are often only 50-70% likely.
5. Künsch's block bootstrap primary text could not be opened; only a secondary explicit algorithm was verified.
