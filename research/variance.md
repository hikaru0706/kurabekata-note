# Run-to-run (seed) variance: verified reading notes

Read 2026-12-21 from the full PDF text of each paper (arXiv PDFs downloaded and converted with pdftotext). Nothing here is filled from memory. Items marked **NOT VERIFIED** were not visible as text on a page I opened (typically numbers that exist only inside figures). "[mine]" marks my own inference, not the authors'.

Context numbers used in "Bearing on a paired seed study" (from the task brief, not from the papers): 7 seeds per setting; base models differ by 0.046 AUC (s.d. 0.018) on an unseen scroll; "larger tiles" +0.013 AUC mean, 95% t-interval about [0.000, 0.025], positive in 6/7 seeds; single runs rank the two settings correctly in 31/42 ordered pairs; same-seed runs differ too (GPU nondeterminism).

---

## 1. Bouthillier et al. 2021, "Accounting for Variance in Machine Learning Benchmarks"

**Citation.** Xavier Bouthillier, Pierre Delaunay, Mirko Bronzi, Assya Trofimov, Brennan Nichyporuk, Justin Szeto, Naz Sepah, Edward Raff, Kanika Madan, Vikram Voleti, Samira Ebrahimi Kahou, Vincent Michalski, Dmitriy Serdyuk, Tal Arbel, Chris Pal, Gaël Varoquaux, Pascal Vincent. *Accounting for Variance in Machine Learning Benchmarks.* Proceedings of Machine Learning and Systems (MLSys) 3, 2021, pp. 747-769. arXiv:2103.03098. https://arxiv.org/abs/2103.03098 (PDF read: https://arxiv.org/pdf/2103.03098, v1, 1 Mar 2021).
Venue note: the v1 PDF footer reads "Proceedings of the 3rd MLSys Conference, Austin, TX, USA, 2020"; the "vol. 3, 2021, pp. 747-769" form is taken from Picard's reference list (paper 3), not from an MLSys page I opened.

**Question.** If you compare learning algorithm A to B, how much of the measured gap is noise from data sampling, initialization, data order, hyperparameter optimization (HPO) etc., and how should you estimate performance and decide "A beats B" on a limited compute budget?

**Setup (Sec. 2.2, App. D).** Five case studies: CIFAR-10 / VGG11; PascalVOC segmentation / FCN with pretrained ResNet18; GLUE-SST2 and GLUE-RTE / BERT; MHC-I peptide binding / shallow MLP. About 8 GPU-years in total (Sec. 2.2). Sources of variation in the learning procedure xi_O: data sampling (bootstrap, out-of-bootstrap error), data augmentation, weight init, dropout, data visit order. Plus xi_H: HPO (random search, noisy grid search, Bayesian optimization). Protocol: fix hyperparameters to "reasonable" values, then for each source randomize its seed 200 times with everything else fixed; "numerical noise" = 200 runs with all seeds fixed (Sec. 2.2, Fig. 1). For HPO: all xi_O fixed, 20 independent HPO runs, budget 200 trials each (Sec. 2.2). Estimator study: k = 1..100 samples; ideal estimator is run once, biased estimators repeated 20 times (Sec. 3.3).

**Main results.**
- Data sampling (bootstrap) is the biggest source; weight init is "generally less than 50% of the variance of bootstrap, on par with the visit order of SGD"; HPO variance is not negligible: the three HPO methods "induce on average as much variance as the commonly studied weights initialization" (Sec. 2.2, Fig. 1). Exact per-source s.d. values: **NOT VERIFIED** (Fig. 1 is a bar chart; no numbers in the text).
- Data-sampling noise is well modeled by a binomial on the test set (n' = 277 for RTE with tau about 0.66, 872 for SST-2 with about 0.95, 10,000 for CIFAR-10 with about 0.91 as drawn in Fig. 2); empirical bootstrap s.d. matches it (Sec. 2.2, Fig. 2). So test-set size is the limiting factor.
- Variance is of the same order as published SOTA increments on CIFAR-10 and SST-2 (paperswithcode points vs. estimated sigma; Sec. 2.2, Fig. 3). Per-point numbers: NOT VERIFIED (figure).
- Estimators (Sec. 3.3, Fig. 5, H.4): randomizing only init (FixHOptEst(k,Init), the status quo) "converges to the equivalent of mu-hat(k=2)" at best (Glue-RTE); bootstrapping data only gives equivalent of ideal k=2 to k=10; randomizing everything except HPO (FixHOptEst(k,All)) gives equivalent of ideal k=2 to k=100. Cost: IdealEst(k=100) = 1,070 h vs 21 h for each FixHOptEst(k=100), i.e. the "51x" of the abstract; the whole study paid 6.4 GPU-years (Sec. 3.3).
- Decision criteria in simulation, k = 50 (Sec. 4.2, Fig. 6): single-point comparison: false positives about 10%, false negatives about 75%. Comparing averages with threshold delta = 1.9952 sigma (fit to paperswithcode improvements): false positives < 5%, false negatives about 90%. Probability of outperforming with gamma = 0.75: false positives about 5%, false negatives about 30%, even with the biased (cheap) estimator.
- Minimum number of runs to detect P(A>B) > gamma with alpha = beta = 0.05: 29 runs at gamma = 0.75; below gamma = 0.6 is "unpractical" (> 700 trainings below 0.55) (App. C.3, Fig. C.1).

**Key formulas.**
- Pipeline: learning procedure Opt is random through xi_O; full pipeline $h^*_{S^{tv}} = \mathrm{Opt}(S^t, \mathrm{HOpt}(S^{tv}))$ (Eq. 3). Target performance $\mu = \hat R_P(S,n,n') = \mathbb{E}_{(S^{tv},S^o)}[\hat R_e(h^*(S^{tv}), S^o)]$ with variance $\sigma^2$ (Eq. 5).
- Ideal estimator (re-run HPO and all randomness for each of k samples; O(kT) fits): unbiased, $\mathrm{Var}(\hat\mu_{(k)}) = \sigma^2/k$, MSE $=\sigma^2/k$ (Eq. 6).
- Biased estimator (one HPO, then k runs; O(k+T) fits). With average correlation rho among the conditioned runs:
$$\mathrm{Var}(\tilde\mu_{(k)}\mid\xi)=\frac{\mathrm{Var}(\hat R_e\mid\xi)}{k}+\frac{k-1}{k}\,\rho\,\mathrm{Var}(\hat R_e\mid\xi)\qquad(\text{Eq. 7})$$
so if rho is large, more runs k do not shrink the error (MSE adds a bias term, Eq. 8). Randomizing more sources lowers rho.
- Probability of outperforming over k paired runs:
$$P(A>B)=\frac1k\sum_{i=1}^{k}\mathbb{I}\{\hat R_{e_i}^A>\hat R_{e_i}^B\}\qquad(\text{Eq. 9})$$
H0: P(A>B)=0.5 (significance); H1: P(A>B)=gamma (meaningfulness), gamma = 0.75 recommended. Percentile-bootstrap CI [CI_min, CI_max] of P(A>B): significant if CI_min > 0.5; meaningful if CI_max > gamma (Sec. 4.1; App. C.6 states three cases: CI_min <= 0.5 not significant; CI_max <= gamma not meaningful; otherwise significant and meaningful). (Main text writes the conditions as P(A>B) - CI_min > 0.5 and P(A>B) + CI_max > gamma, i.e. CI_min/CI_max are half-widths there; the appendix uses them as bounds. Notation inconsistency between Sec. 4.1 and App. C.6 [mine].)
- Sample size (Noether, App. C.3), with $\Phi^{-1}$ the normal quantile function:
$$N\ge\left(\frac{\Phi^{-1}(1-\alpha)-\Phi^{-1}(\beta)}{\sqrt6\,(\tfrac12-\gamma)}\right)^2$$
(extracted text lost the sqrt-6 sign; [mine] I checked that alpha=beta=0.05, gamma=0.75 gives 28.9, i.e. 29, matching the paper's number.)
- z-test threshold for averages: difference must exceed $z_{0.05}\sqrt{(\sigma_A^2+\sigma_B^2)/k}$ (Sec. 3.1).

**Recommendations (Sec. 5, 7).** (1) Randomize as many sources as possible (init, data sampling/split, augmentation, data order, dropout, HPO); "the simplest way ... is to simply avoid seeding the random number generators" (App. C.1). (2) Use multiple random splits (out-of-bootstrap) rather than a fixed test set. (3) Decide with P(A>B) (gamma = 0.75, bootstrap CI), not average difference; highlight all methods within significance bounds. (4) Pair A and B: seed each pair identically for both and compare per pair; pairing "would not help much, but would not hurt" when architectures differ; "In doubt, it is better to pair" (App. C.2).

**Limitations.** Authors: data-splitting and HPO are not studied on the same footing for all tasks; the framework needs control of training and does not apply to given models where only test data vary (Sec. 6); two-algorithm focus, multiple comparisons need correction, multi-dataset comparisons discussed only briefly (Sec. 6); percentile bootstrap "not always reliable" (App. C footnote); one task (segmentation) could not be made perfectly reproducible, so "numerical noise" is the uncontrolled residual; different GPU models gave different results, so hardware was fixed, and its variance was not measured (App. A). Mine: the error rates in Fig. 6 are simulations from normal models fed with measured means/variances (Sec. 4.2), not direct counts from real A-vs-B experiments; gamma = 0.75 is calibrated to published improvements on these 5 tasks (and paperswithcode), not a universal constant; the N = 29 sample size is far above a 7-seed study; App. C.2 says unpaired s.d. of the difference is "sigma_A + sigma_B" which is loosely worded (independent runs would give sqrt of the sum of squares) [mine].

**Quotes.**
1. "Bootstrapping data stands out as the most important source of variance. In contrast, model initialization generally is less than 50% of the variance of bootstrap, on par with the visit order of stochastic gradient descent." (Sec. 2.2)
2. "The single point comparison leads to the worst decision by far. It suffers from both high false positives (≈ 10%) and high false negatives (≈ 75%)." (Sec. 4.2)
3. "We can see that with a large enough correlation ρ, the variance Var(µ̃(k) | ξ) could be dominated by the second term. In such case, increasing the number of data splits k would not reduce the variance of µ̃(k)." (Sec. 3.2.2)
4. "Pairing is a simple but powerful way of increasing the power of statistical tests, that is, enabling the reliable detection of difference with smaller sample sizes." (App. C.2)

**Bearing on a paired seed study.**
- Supports: the paper explicitly endorses seed-paired comparison (App. C.2) and a win-fraction criterion; the study's 6/7 paired wins is exactly P(A>B)-hat = 0.857 in their notation, and 31/42 = 0.738 for cross-seed ordered pairs (the unpaired version, "pairs randomly selected" per App. C.4) sits right at gamma = 0.75.
- [mine] Applying their test literally with N = 7: the bootstrap CI of 6/7 pairs has a lower 2.5% percentile near 4/7 = 0.57 (> 0.5, "significant") and CI_max = 1.0 (> 0.75, "meaningful"), but N = 7 is far below the N = 29 their own power analysis wants for gamma = 0.75, and they warn percentile bootstrap is unreliable; the t-interval [0.000, 0.025] saying "borderline" is the more honest summary. A paper-consistent statement is "6/7 pairs, below the paper's recommended 29 runs, so power for a gamma = 0.75 effect is limited."
- Cuts against: the paper's headline is that data sampling (test-set draw) is the biggest source and init is under half of it. A study with seeds varied but a single unseen scroll as test set measures only the seed part; conclusions are conditional on that one scroll and on one fixed train set, and cannot claim "larger tiles help" in general. Their Eq. 7 also says that fixing other things (data split, HPO) makes runs correlated and caps how much extra seeds can reduce error: adding seeds does not remove bias from the fixed split/hyperparameters.
- The paper advises not fixing seeds; the study's "same seed" device is a pairing device (their C.2), which is fine, but see Summers below for why same-seed pairing may be a weaker control than it looks.
- [mine] Back-of-envelope: from the t-interval, half-width 0.0125 = t(6, 97.5%) = 2.447 x SE gives SE about 0.0051, s.d. of paired differences about 0.0135; unpaired, two settings with s.d. 0.018 each would give about 0.0255 (assuming equal s.d. in both settings, unverified). That implies a seed-level correlation around 0.7 between A and B, i.e. pairing is working, which Bouthillier's framework would count as correlation rho. Worth checking directly.

**Explainer hooks.**
- Definitions: *source of variation* (data split, init, data order, augmentation, dropout, HPO, hardware noise); *ideal vs biased estimator* (re-do everything vs fix hyperparameters); *P(A>B)* (fraction of paired runs where A wins); *significant* (not just noise: CI_min > 0.5) vs *meaningful* (big enough: CI above gamma).
- Figure idea 1 (Fig. 1): for each source, how wide is the spread of scores, relative to bootstrap of data. Bootstrap = 1.0; init and data order below 0.5; HPO comparable to init. Per-source values NOT VERIFIED, so draw as qualitative bars or use our own measured seed s.d. 0.018.
- Figure idea 2 (Fig. 5): standard error of the estimate vs number of runs k: "init only" curve flattens early (stuck near the k = 2 ideal), "randomize everything but HPO" keeps falling. Message: more runs of a partial recipe reaches a floor.
- Figure idea 3 (Fig. 6): false-positive and false-negative rates of four rules (single run, average with threshold, P(A>B)) with numbers: 10%/75%, <5%/90%, 5%/30%.
- Intuitive example in paper: binomial noise of a test set (accuracy 0.91 on 10,000 images has s.d. about sqrt(0.91*0.09/10000) = 0.0029 [mine, from the binomial model in Sec. 2.2]); a 0.4-point published gain can sit inside that.

---

## 2. Summers & Dinneen 2021, "Nondeterminism and Instability in Neural Network Optimization"

**Citation.** Cecilia Summers, Michael J. Dinneen. *Nondeterminism and Instability in Neural Network Optimization.* Proceedings of the 38th International Conference on Machine Learning (ICML), PMLR 139:9913-9922, 2021. arXiv:2103.04514 (v3, 10 Jul 2021). https://proceedings.mlr.press/v139/summers21a.html (page opened: confirms title, authors, PMLR 139, pp. 9913-9922) ; PDF https://arxiv.org/pdf/2103.04514.

**Question.** Which sources of training randomness cause run-to-run variability in final models, and why do they all seem to cause about the same amount? Can the variability be reduced without training many copies?

**Setup (Sec. 3).** Protocol: for N nondeterminism sources each with its own seed S_i, vary one seed over R values while holding all others at a constant; sources that cannot be seeded (cuDNN) have a "deterministic" setting that must be on for the other tests (Sec. 3.1). Main case: ResNet-14, CIFAR-10, 500 epochs, cosine LR, batch 512, baseline accuracy 90.0%, 2 V100 GPUs, PyTorch; R = 100 runs per source (700 models in Table 1). Sources: parameter init, data shuffling, data augmentation (crop + flip), cuDNN nondeterministic kernels, combos. Second case: QRNN on Penn Treebank, PPL 75.49, 100 runs (Table 2). Generalization (Sec. 6, Table 6): ResNet-6, ResNet-18, VGG-11, ShuffleNetv2-50% on CIFAR-10 (100 runs each), MNIST (99.14%, 100 runs), ImageNet ResNet-18 (120 epochs, 71.9% top-1, 20 runs). Not varied: dataset split (fixed train/test), HPO, hardware type. Metrics: accuracy s.d., cross-entropy s.d., pairwise prediction disagreement, pairwise Spearman correlation of predictions, accuracy gain from ensembling two models, and CKA (representation similarity, 25 models for cost).

**Main results.**
- Table 1 (CIFAR-10, ResNet-14, 100 runs each): accuracy s.d. in percent: init 0.23, data shuffling 0.25, augmentation 0.23, cuDNN 0.22, shuffling + cuDNN 0.21, shuffling + aug + cuDNN 0.22, all sources 0.26 (error bars about 0.01-0.02). Pairwise disagreement 10.5-10.7% for every row. "All are within a maximum of 20% (relative) of each other" (Sec. 3.2).
- Table 2 (QRNN, PTB): PPL s.d. 0.20 (init), 0.19 (stochastic ops), 0.18 (all); disagreement 17.3-17.4%.
- Fig. 2 (Sec. 3.4): turning nondeterminism on only after N epochs of identical training: variability stays nearly as high even when enabled after 50 epochs, falling only gradually, so the early phase is not the unique cause. Numbers per epoch: NOT VERIFIED (figure).
- One-bit instability (Sec. 4.1, Tables 3-4): change one randomly chosen first-layer weight by the smallest 32-bit float step (about 5e-10, e.g. -0.0066514308 to -0.0066514313). After epoch 1 accuracy differs by 0.18% (25.74 vs 25.56); epoch 2: 2.33% (33.45 vs 31.12); epoch 3: 10.42% (41.27 vs 30.85); final 90.12% vs 90.0% (cross-entropy 0.34335 vs 0.3519). Condition number of "initial weights to metric": 1.8e7 for cross-entropy, 2.6e8 for accuracy. With a random bit flip in each of 100 models: accuracy s.d. 0.21 +/- 0.01, disagreement 10.6%, ensemble gain 1.82, i.e. same as every other source (Table 3). QRNN: PPL s.d. 0.19 (Table 4).
- Depth (Sec. 4.2): a linear model with one-bit changes has accuracy s.d. 0 and cross-entropy s.d. about 1e-7; adding one hidden layer gives accuracy s.d. 0.28 (fully connected) or 0.14 (convolutional), about 10,000x larger cross-entropy s.d. (0.0051 / 0.0022).
- cuDNN: a single nondeterministic op differs by about 0.003% in one test, turning deterministic mode on costs about 15% speed; "it is not possible to 'seed' this; it is only possible to turn it on or off" (Sec. 2).
- Reduction (Sec. 5, Table 5, CIFAR-10, 100 runs, baseline single model accuracy s.d. 0.26, 1x cost): ensemble of N independent models: N=2 s.d. 0.19 (39% average reduction across metrics), N=3 0.15 (55%), N=5 0.12 (67%), N=10 0.11 (76%), N=20 0.11 (81%). Accelerated (snapshot) ensemble at 1x cost: accuracy s.d. 0.19, 48% average reduction. Flip TTA 21%, flip+81-crop TTA 37%, snapshot + flip + crop TTA 61% (accuracy s.d. 0.16). Averaging over many seeds is thus reduced the same as ensembling.
- Generalization (Table 6): the "random bit change ~= all sources" holds for ResNet-6 (accuracy s.d. 0.41 vs 0.43), ResNet-18 (0.13 vs 0.18), ShuffleNet (0.21 vs 0.22), VGG-11 (0.16 vs 0.18), ImageNet ResNet-18 (0.09 vs 0.10); smaller effect on MNIST (0.035 vs 0.046). Many of these are within the quoted s.d. of s.d. error bars.
- Failed mitigations in App. E: various SGD momenta, Adam, gradient clipping, weight augmentation (as reported in appendix, text seen); and an attempt to reproduce Madhyastha & Jain's stochastic weight averaging variant did not reduce variance.

**Key measures / formulas.**
- Performance variability of metric f: s.d. across R models for one controlled source (Sec. 3.1).
- Representation diversity: (i) mean pairwise disagreement of argmax; (ii) mean pairwise Spearman correlation of flattened logits; (iii) ensemble gain
$$\frac{1}{\binom R2}\sum_{i<j}\left[f\!\left(\frac{S_i+S_j}{2}\right)-\frac{f(S_i)+f(S_j)}{2}\right]\qquad(\text{Eq. 1})$$
(iv) linear CKA per layer (Kornblith et al. 2019).
- Instability as end-to-end conditioning: $\kappa=\|\delta f\|/\|\delta x\|$ with x = initial parameters and f = metric (Sec. 4.1).
- No formula for a multi-seed comparison test; the paper does not propose a statistical test.

**Recommendations.** Variability from any source is the same size, so controlling one (e.g. fixing the init seed) does not remove it; to cut run-to-run variability without more training time use accelerated (snapshot) ensembling and test-time augmentation (Sec. 5, 7); several other tricks did not help.

**Limitations.** Authors: only supervised classification (and one LM); models are small, and they want even larger models (transformers) and other settings tested; theory of instability is only empirical (Sec. 7); mitigations are partial and add test-time compute; in Appendix G the seed-subtlety: varying one seed while holding others at constant 1 is not the same as holding at constant 2, minor discrepancies and "paradoxical results" (random bit change slightly above random init) arise; a full cross-product is infeasible. Mine: no segmentation, no AUC metric, no domain-shifted test set, no multi-GPU or mixed-precision training; the absolute s.d. (0.2% accuracy) is in-distribution on a 10,000-image test set; claims about "similar" effects rest on overlapping error bars, not on a test; the effect of changing a hyperparameter between A and B (rather than a bit) was not studied.

**Quotes.**
1. "nondeterminism in low-level libraries like cuDNN can matter just as much with respect to model diversity and variability as varying the entire network initialization." (Sec. 1)
2. "each source of nondeterminism has very similar effects on the variability of final trained models." (Sec. 3.2)
3. "even this small change produces roughly as much variability in model performance as every other source of nondeterminism." (Sec. 4.1)
4. "changes on the order of 10^-10 in a single weight at initialization can have as much effect as reinitializing all weights to completely random values." (Sec. 7)

**Bearing on a paired seed study.**
- Directly explains the "same seed, still different" observation: GPU/cuDNN nondeterminism gave accuracy s.d. 0.22% vs 0.23% for init alone (Table 1), so a re-run with the identical seed is, to first approximation, a fresh draw from the same distribution. A "seed" does not index a deterministic model unless deterministic algorithms are turned on (about 15% slower in their test).
- Means that the spread over seeds (s.d. 0.018) is likely the training-noise floor itself; it also means the study's seed-to-seed variance and its same-seed variance should be about equal. [mine] This is a quick test: if same-seed re-runs have s.d. close to 0.018, Summers' claim holds in the ink task; if it is much smaller, nondeterminism is not the main cause there.
- Cuts against the "pairing helps" intuition: after a one-bit change, runs decorrelate within 3 epochs; a larger tile size is a far bigger perturbation, so sharing a seed between A and B shares initial weights/data order only nominally. The pair-correlation estimate (about 0.7) I derived from the t-interval in the Bouthillier section would be surprising under Summers [mine, flagged as needing a direct check]; a possible explanation is that the seed also fixes something like the sampled tiles or train/val split, which Summers did not vary (his data split is fixed).
- Averaging is equivalent to ensembling: cutting s.d. needs independent runs; 7 runs give an s.d. of the mean of about 0.018/sqrt(7) = 0.0068 [mine, for independent runs].
- Does not tell what s.d. to expect in a domain-shifted test: ink-detection s.d. 0.018 AUC is far above the 0.2%-points accuracy scale here; no claim should be transferred numerically.

**Explainer hooks.**
- Definitions: *nondeterminism* (random things in training: init, shuffle, augmentation, dropout, GPU kernel order); *instability* (tiny input change gives large change in final model); *disagreement* (fraction of test examples where two models predict differently); *ensemble gain*; *deterministic mode*.
- Figure idea 1: the 1-bit experiment as a timeline: two curves, accuracy after epochs 1, 2, 3 and end: 25.74/25.56, 33.45/31.12, 41.27/30.85, 90.12/90.0; caption "a change of 5e-10 in one of millions of weights".
- Figure idea 2 (Table 1 as bars): seven bars for sources, accuracy s.d. between 0.21 and 0.26, so "which source" does not matter. Plus the "bit flip" bar at 0.21.
- Figure idea 3 (Table 5): variability vs number of ensembled models (0.26, 0.19, 0.15, 0.12, 0.11 ...), the "cost of averaging" curve.
- Intuition: a linear model forgets a one-bit change (accuracy s.d. 0), a net with one hidden layer amplifies it 10,000-fold.

---

## 3. Picard 2021, "torch.manual_seed(3407) is all you need"

**Citation.** David Picard. *torch.manual_seed(3407) is all you need: On the influence of random seeds in deep learning architectures for computer vision.* arXiv:2109.08203 (v2, 11 May 2023); arXiv only, no peer-reviewed venue stated in the PDF. https://arxiv.org/abs/2109.08203 (PDF read: https://arxiv.org/pdf/2109.08203). Code: https://github.com/davidpicard/deepseed (as stated in the paper footnote; not opened).

**Question.** (1) What does the distribution of scores over seeds look like? (2) Are there "black swan" seeds with radically different results? (3) Does pretraining on larger data reduce seed variability? (Sec. 1)

**Setup (Sec. 2).** Budget 1000 V100-hours (half for tuning the setups). Seed = a single number that drives all randomness together (init, augmentation, data order etc.); individual sources are not separated; GPU nondeterminism is not discussed; fixed train/validation split. CIFAR-10: custom 9-layer ResNet (DAWN benchmark design), SGD with momentum and weight decay, label-smoothing + cross-entropy, linear up/down LR; short setup 30 s per run x 10,000 seeds (83 h); long setup 1 min x 500 seeds (8 h). ImageNet: pretrained models fine-tuned (only the classifier head initialized from scratch), 50 seeds each: supervised ResNet50 (about 2 h/run), DINO self-supervised ResNet50 (about 3 h), DINO ViT (about 3 h 40 min); about 440 V100-hours in total.

**Main results.**
- Table 1 (CIFAR-10): long training (500 seeds) 90.70 +/- 0.20 (min 90.14, max 91.41); short training (10,000 seeds) 90.02 +/- 0.23 (min 89.01, max 90.83). Max-min of the 10,000 seeds = 1.82 points (Sec. 4.2).
- Convergence (Sec. 4.1, Fig. 1): accuracy plateaus after about epoch 25 and the min-max band across seeds does not narrow afterwards, so longer training is unlikely to remove the seed variance.
- Distribution is mono-modal, "pointy" (looks leptokurtic, not tested); results near 90.5 and 91.0 are about equally common, so a 0.5-point difference "could be entirely explained by just a seed difference" (Sec. 4.1, Fig. 2).
- Table 2 (ImageNet, 50 seeds): ResNet50 75.48 +/- 0.10 (75.25 to 75.69); ResNet50-SSL 75.15 +/- 0.08 (74.98 to 75.35); ViT-SSL 76.83 +/- 0.11 (76.63 to 77.09). Max-min about 0.5 points, "commonly accepted as significant", from only the classifier init and batch composition varying (Sec. 4.3).
- Answer to Q3: pretraining reduces but does not remove seed variation (Sec. 5).
- The title number 3407 appears only in the title and running header; the text gives no justification for it (grep of full text) - it is a joke, not a finding.

**Key method.** No formula. Method is brute force: scan many seeds, report mean, s.d., min, max, histogram/KDE. [mine] Reading the numbers: the CIFAR extremes are about 3.5 s.d. above and 4.4 s.d. below the mean, which is the size expected from about 10^4 draws of a bell-shaped distribution (about 3.7 s.d. for a normal), so "black swan" here mostly means "the extreme of many draws", not heavy tails (inference from Table 1, not a claim by the author, who did not test normality).

**Recommendations (Sec. 5).** "I strongly suggest aspiring authors to perform a randomness study by varying seeds - and if possible dataset splits - and reporting average, standard deviation, minimum and maximum scores." Wants a 10^4-10^5 seed study with large SOTA models from scratch.

**Limitations.** Authors (Sec. 3): accuracy well below SOTA (90.7% long-run; about 2016 level), variance may shrink with better training; budget limited; ImageNet from pretrained weights probably underestimates variance (shared init). Mine: single dataset family (CIFAR-10 plus ImageNet fine-tune), classification accuracy only, one architecture for the 10,000-seed scan; a seed bundles all sources so no attribution; no statistical test; no hyperparameter or hardware variation reported; non-peer-reviewed report. The speculation about publication pressure and "implicit seed selection" in the Discussion is opinion, not tested.

**Quotes.**
1. "even if the variance is not very large, it is surprisingly easy to find an outlier that performs much better or much worse than the average." (Abstract)
2. "there are indeed seeds that produce scores sufficiently good (respectively bad) to be considered as a significant improvement (respectively downgrade) by the computer vision community." (Sec. 4.2)
3. "Hence a 0.5% difference in accuracy could be entirely explained by just a seed difference, without having chosen a particularly bad or good seed." (Sec. 4.1)
4. "It certainly reduces the variations due to using different seeds, but it does not mitigate it." (Sec. 5, on pretraining)

**Bearing on a paired seed study.**
- Supports the premise: s.d. across seeds of 0.2 accuracy points and a max-min gap of 1.8 points over 10^4 seeds are of the size of "improvements" papers claim; with 7 seeds in the ink study the s.d. is 0.018 AUC and range 0.046. [mine] Seven draws from a normal with s.d. 0.018 would have an expected range of about 2.7 s.d. = 0.049, matching 0.046, so nothing in the study's range looks odd.
- Warns about selection: reporting the best seed of each setting (or one lucky seed) inflates; the paper's remedy of reporting mean, s.d., min, max matches what the study does. Selecting the "best of n" for a setting and comparing to a single run of the baseline would be exactly the failure Picard describes.
- Cuts against precision: his seed is a bundle of all sources, in-distribution, with a fixed split, so it cannot say how much of the ink variance is seed vs. GPU vs. scroll. His numbers cannot be used to calibrate AUC s.d. on an unseen scroll.
- Variance after convergence does not shrink with more training (Sec. 4.1): so "just train longer" is not a fix for the 0.018.
- He tests only 50 ImageNet seeds because of cost and says the distributions "do not inspire confidence" on the extremes: small-N seed studies (7) have wide uncertainty on the s.d. itself [mine: the s.d. from 7 runs has a relative standard error of about 1/sqrt(2*6) = 29%].

**Explainer hooks.**
- Definitions: *seed* (starting number of a pseudo-random generator, controlling init, shuffling, augmentation); *black swan seed* (Picard's term for an extreme outlier seed); *lucky/cursed seed*.
- Figure idea 1: the 10,000-seed histogram from Table 1 numbers (mean 90.02, s.d. 0.23, min 89.01, max 90.83) with a marker for "a 0.5-point gain" and the 1.82-point range; draw our own with a normal curve and the same moments, and say so.
- Figure idea 2: seed lottery: expected best-of-n from a normal distribution with s.d. 0.018 vs n (simulation we can do ourselves; not in the paper).
- Figure idea 3: the min-max band not narrowing after convergence (Fig. 1 description: mean line, +/-1 s.d. band, min-max band; plateau after epoch 25).

---

## 4. Check of related/variance.md (read only; not edited)

File: ~/personal/research-notes/paper-b/related/variance.md.

**bouthillier2021variance**
- "MLSys 2021 (venue from mlsys.org page; authors/title arXiv 2103.03098)": PARTLY NOT FOUND. I did not open the mlsys.org page. Picard's reference list gives "Proceedings of Machine Learning and Systems, volume 3, ... 2021, pages 747-769" (supports 2021). The arXiv v1 PDF itself says "3rd MLSys Conference, Austin, TX, USA, 2020" in its copyright line, which is a template leftover, not a contradiction.
- "Data sampling, init and HPO all shift results": MATCHES (Sec. 2.2, Fig. 1; data bootstrap largest, init under half of it, HPO comparable to init).
- "an estimator that randomizes more sources is a better (51x cheaper) approximation of the ideal one": MATCHES the abstract ("51x reduction in compute cost"; 1,070 h vs 21 h, Sec. 3.3). Nuance: the better estimator is FixHOptEst(k,All), still biased because HPO is fixed.
- "measured over 5 tasks how often true gains are missed / false ones detected": DIFFERS slightly: it is a simulation of detection errors using means/variances measured on the 5 tasks (Sec. 4.2, Fig. 6), not a direct count on real A-vs-B comparisons. Also the proposed P(A>B) test and gamma = 0.75, N = 29 are not mentioned in the note.
- "Cite for 'compare under variance, not single runs'": MATCHES (Sec. 4.2: single-point comparison is the worst).

**picard2021seed**
- "arXiv only (v2 2023)": MATCHES (v2 dated 11 May 2023; no venue in PDF).
- "Scanned up to 10^4 seeds on CIFAR-10": MATCHES (10,000 seeds short setup; 500 seeds long setup; plus 50 seeds x 3 models on ImageNet fine-tuning, not mentioned in the note).
- "variance modest but outlier seeds far above/below mean are easy to find (seed-hacking warning)": MATCHES in substance (abstract: "even if the variance is not very large, it is surprisingly easy to find an outlier"). Nuance: "far" is about 3.5-4.4 s.d. (range 1.82 points on s.d. 0.23) at 10^4 seeds [mine]; "seed-hacking" is the note's wording; the paper talks about "implicit seed selection" and "lucky seed".

**summers2021nondeterminism**
- "ICML 2021 (PMLR 139, 9913-9922)": MATCHES (PMLR page opened).
- "Small gains are hard to separate from run-to-run noise": MATCHES (abstract: "making small improvements difficult to discern from run-to-run variability").
- "every nondeterminism source has similar effect": MATCHES (Table 1, Sec. 3.2, within 20% relative).
- "one-bit change in init gives very different models": MATCHES (Sec. 4.1; Table 3).
- Added nuance not in the note: cuDNN nondeterminism alone is as large as init (Table 1: 0.22 vs 0.23), which is relevant to the same-seed observation.

---

## 5. Cross-paper notes for the explainer

- The three papers answer different questions: Summers says why every re-run differs (all sources are about equal because training is unstable); Picard says how large the spread looks over many seeds and warns of lucky-seed selection; Bouthillier says how to build a comparison that survives that spread (randomize sources, use a win-probability with CI, ~29 runs for gamma 0.75).
- None of the three studies segmentation/AUC on a domain-shifted test set, none does a paired seed analysis with a quantitative pairing benefit, and none addresses a single fixed test scroll. Statements about the ink study are our inference.
- What a 7-seed paired study can say per these papers: it can estimate the seed-level s.d. and whether the sign is consistent in the sampled seeds; it cannot say whether the effect generalizes beyond this scroll/split/hyperparameter setting (Bouthillier), and 7 runs is below the 29 their power calculation asks for at gamma = 0.75.
- Open check suggested by the papers [mine]: (a) s.d. of same-seed re-runs vs 0.018 (Summers predicts about equal); (b) cross-seed pair difference s.d. for same-seed vs different-seed pairs (does pairing really help, as the t-interval suggests?); (c) the s.d. of the s.d. estimate with n = 7 (about 29% relative).
