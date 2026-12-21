# Fragile rankings and vanishing gains (segmentation): verified reading notes

Compiled 2026-12-21.

## READ THIS FIRST: what I actually read
PMC (pmc.ncbi.nlm.nih.gov) returned only a browser-check page, so I could NOT open the PMC full texts the task named. A second route (Europe PMC XML) timed out. I did not try to get round the bot check. I read these instead, as complete PDFs converted to text:
- Paper 1: the arXiv preprint **arXiv:1806.02051** (48 pages, titled "Is the winner really the best? A critical analysis of common research practice in biomedical image analysis competitions"). This is the preprint of the Nature Communications paper. Numbers below are from the preprint. I did NOT see the published Nat. Commun. text, so any number may differ in the published version (the old note says Table 1 was corrected in Jan 2019). Anything labelled "published version" is NOT VERIFIED.
- Paper 2: arXiv:2404.09556v2 (25 Jul 2024), full PDF. The arXiv page does not name a venue; "MICCAI 2024" is NOT VERIFIED here.
- Paper 3: the arXiv preprint **arXiv:1910.05121v2** (5 Dec 2019). Sci. Rep. 11:2369 (2021) was NOT opened. Content may differ from the published version.
Section labels below refer to those preprints. Figure and table numbers may differ in published versions.

---------------------------------------------------------------------------

## 1. Maier-Hein et al., rankings of biomedical image analysis competitions

**Citation.** Maier-Hein L, Eisenmann M, Reinke A, Onogur S, Stankovic M, Scholz P, Arbel T, Bogunovic H, Bradley AP, Carass A, Feldmann C, Frangi AF, Full PM, van Ginneken B, Hanbury A, Honauer K, Kozubek M, Landman BA, März K, Maier O, Maier-Hein K, Menze BH, Müller H, Neher PF, Niessen W, Rajpoot N, Sharp GC, Sirinukunwattana K, Speidel S, Stock C, Stoyanov D, Taha AA, van der Sommen F, Wang C-W, Weber M-A, Zheng G, Jannin P, Kopp-Schneider A. "Why rankings of biomedical image analysis competitions should be interpreted with care." Nature Communications 9:5217 (2018). DOI 10.1038/s41467-018-07619-7 (DOI and venue from the task brief and the old note; not seen on a page I opened). Text read: arXiv 1806.02051 (preprint title differs, see above).

**Question.** How reliable are challenge rankings? How much do the winner and the ranks depend on design choices (metric, aggregation, annotator, test data) that are usually reported incompletely?

**Setup.**
- 150 challenges up to end of 2016, 549 tasks (Sec. 2, "150 biomedical image analysis challenges"). 70% of tasks were segmentation, 10% classification.
- Reporting analysis: 53 parameters (Tab. 1). Median test set 20 cases (IQR 12-33, min 1, max 30,804). Median training set 15 cases (IQR 7-30). Median train:test ratio 0.75.
- Ranking-sensitivity experiments: organizers of the 2015 segmentation challenges were asked for per-case results (DSC, HD, HD95); 56 tasks met the inclusion criteria (Fig. 2 caption, "n = 56"; Methods, RQ4). Default scheme: single metric, mean over cases, aggregate then rank.
- Resampled: **test cases** (bootstrap, 1000 samples each; on average 63.2% of distinct cases kept) and leave-one-out (Methods, Statistical methods). Nothing was re-trained.
- Metrics: DSC used in 92% of 383 segmentation tasks (100% in 2015); HD in 47% (42% original, 5% HD95).
- Survey: 295 participants from 23 countries.

**Main results (preprint numbers; all from Sec. 2 unless marked).**
- Reporting: median task reports 64% of the 53 parameters (IQR 49-72%, min 21, max 92). 6% of parameters are reported for all tasks. 43% are reported for fewer than 50% of tasks. ("Half of the relevant information is not reported")
- Missing details: 8% of tasks that aggregate multiple metrics do not say which rank-aggregation method they used. 85% do not say whether extra training data was allowed. 66% do not say how the reference annotation was made. 45% of multi-annotator tasks do not say how annotations were merged. 82% give no information on how missing results are handled.
- Design heterogeneity: 97 different metrics (about 3 per task); 77% give no justification for the metric; 51% of metrics used in only one task. Only 38% of tasks give a final ranking. Of those, 57% rank on a single metric; 10 different multi-metric rank-aggregation methods were used.
- Metric variant (Fig. 2a): HD vs HD95 gives "radical differences"; in one case the worst algorithm under HD (10th) was first under HD95.
- Aggregation (Fig. 2b/c, Fig. 3): mean vs median and metric-based vs case-based change rankings substantially; "in some cases almost all teams change their ranking position". Example taus that still hid critical changes: tau = 0.74 (mean vs median) and 0.85 (case-based vs metric-based). Bootstrap says single-metric rankings are significantly more robust with mean (not median) and with aggregate-then-rank (not rank-then-aggregate); the paired comparison is a Wilcoxon signed-rank test, p < 0.05 (Methods). The preprint gives no effect sizes in the text I read; only the figure shows them. NOT VERIFIED: the exact percentages.
- Annotator (Fig. 2d): different annotators gave different rankings in 15%, 46%, 62% of 13 pairwise observer comparisons for DSC, HD, HD95. Tau ranges were [0.78, 1], [-0.02, 1], [0.07, 1].
- **Test-data sensitivity (Fig. 4):** "the first rank is stable (the winner stays the winner) for 21%, 11% and 9% of the tasks" with DSC, HD, HD95. Caveat (mine): the sentence counts tasks, and the text does not define what share of bootstrap samples counts as "stable". The Fig. 4 caption plots, per task, the percent of bootstrap simulations where the winner stays the winner. So "winner stays first only 21% of the time" is a loose paraphrase; the text says 21% of tasks. For DSC, a median 15% of the other teams (up to 100%) were ranked first in at least 1% of bootstrap samples.
- **Leave one case out:** "other teams than the winning team were ranked first in up to 16% of the cases." In one task, dropping one test case made 67% of the non-winning teams rank first.
- Rank manipulation via missing data: with aggregate-DSC-mean-then-rank, 25% of 419 non-winning algorithms would have ranked first if they had submitted only their most plausible results (cases with DSC < 0.5 removed). In 9% of 56 tasks every team could have ranked first.
- Visualization practice: that count (27% table only, 39% boxplots, none showed uncertainty) is from paper 3 about paper 1's journal-published challenges (n = 83), not from paper 1's text I read.

**Key method (Methods, Statistical methods).**
Bootstrap of test cases for a ranking scheme R and winner w from the full data:
$$\hat p_w=\frac1B\sum_{b=1}^{B}\mathbf 1\!\left[\operatorname{rank}^{(b)}_w=1\right],\quad B=1000$$
and the share of other algorithms with rank 1 in at least one sample. Each sample draws $n$ cases with replacement, so about $1-(1-1/n)^n\to 63.2\%$ of distinct cases are kept. Kendall's tau between two rankings:
$$\tau=\frac{C-D}{\binom{m}{2}}$$
($C$/$D$ = concordant/discordant pairs of $m$ algorithms; 1 = same ranking, -1 = reversed). The preprint states tau and the bootstrap only in words; this formula is the standard definition (mine, written out). The authors deliberately did NOT use significance tests to measure stability because test results are not comparable across tasks with different n, and because they found cases where a highly significant winner-vs-second difference coexisted with a very variable bootstrap ranking, and vice versa (Methods, point c).

**Authors' recommendations (Tab. 2).** Publish the full challenge design beforehand by instantiating the 53-parameter list. Use multiple sources and multiple annotators. Be aware that DSC gives more robust rankings than HD, and HD more than HD95. Use metric-based aggregation and the mean for robust rankings. Develop a strategy for missing values. "Perform bootstrapping to quantify ranking stability." Report inter-observer variability. Decide whether a single winner is meaningful. Release more test cases than needed and keep the real ones confidential; Docker-based submissions; do not take part in your own challenge unless transparent. Be aware that a statistically significant difference may not be clinically relevant.

**Limitations.**
- Authors: segmentation 2015 data only for the sensitivity experiments, and only single-metric rankings (done "to perform a statistical analysis that enables a valid comparison across challenges"); not all challenges' per-case data were obtainable; "open research questions" such as how to choose test-set size and how to quantify ranking uncertainty remain (Tab. 2 right column).
- Mine: the "21/11/9%" statement is ambiguous (see above). Bootstrap over cases captures test-set sampling only, not training variance. Nothing was re-trained, so seed noise is not measured at all. The preprint's recommendation "DSC more robust than HD" cites Fig. 3, which (per its caption) shows mean-vs-median and ranking order, not metric choice; likely a figure cross-reference slip in the preprint. The metric comparison is in Fig. 4.

**Verbatim quotes (arXiv preprint).**
1. Sec. 2: "the first rank is stable (the winner stays the winner) for 21%, 11% and 9% of the tasks when generating a ranking based on the DSC, the HD or the 95% variant of the HD, respectively."
2. Sec. 2: "Even when leaving out only a single test case (and thus computing the ranking with one test case less), other teams than the winning team were ranked first in up to 16% of the cases."
3. Sec. 2: "single-metric rankings are statistically highly significantly more robust when (1) the mean rather than the median is used for aggregation and (2) the ranking is performed after the aggregation."
4. Sec. 2: "In 9% of the 56 tasks, every single participating team could have been ranked first if they had not submitted the poorest cases."

**Bearing on prize rankings in ink detection.**
- Prize margins of 0.004-0.015 AUC are within the range this paper shows can flip a winner when one case is dropped. Here the "cases" are only two labelled regions, far below the median 20 test cases in challenges (Sec. 2).
- With n = 2 regions, a bootstrap of cases can only produce three distinct resamples ({1,1}, {1,2}, {2,2}); leave-one-out leaves a single region (my arithmetic). So the paper's tool is barely usable at case level; resampling would need to go below the region level (for example tiles or blocks of the scroll, with care about spatial correlation; my suggestion, not in the paper).
- The paper's analysis holds the trained models fixed. Seed variance (0.046 AUC across seven same-recipe models) is a second, separate source on top of test-sampling noise. Paper 1 therefore gives only a lower bound on fragility for the reader's setting.
- Metric choice matters: an AUC prize and a Dice/threshold-based ranking can order the same models differently (HD vs HD95 flips are the analogue). Aggregation (pooling both regions vs per-region ranks then averaging) is a design choice that the paper shows can change winners. The prize rule "beat previous best on two regions" fixes one scheme without a stability check.
- Missing-value / submission-selection effect: choosing which run to submit (best of several seeds) is a mild version of the "submit only your best cases" manipulation (25% of non-winners could have won).

**Explainer hooks.**
- Definitions: test case; ranking scheme; aggregate-then-rank vs rank-then-aggregate; bootstrap (draw n with replacement, about 63% distinct kept); Kendall's tau (1 = same order, -1 = reversed); "winner stays the winner" frequency.
- Redraw: (a) Fig. 4 style: one dot per task, x = test-set size, y = percent of bootstrap draws in which the winner stays first, for three metrics (we use our own simulated numbers, not theirs). (b) Fig. 2 style: tau box plots, with the tau = 0.74 and 0.85 examples where a "high" tau still hides a changed winner. (c) A strip showing that dropping one case changes the winner up to 16% of the time. (d) A bar of "what challenges report": median 64% of 53 parameters, 82% say nothing on missing data.

---------------------------------------------------------------------------

## 2. Isensee et al., nnU-Net Revisited

**Citation.** Isensee F, Wald T, Ulrich C, Baumgartner M, Roy S, Maier-Hein K, Jäger P. "nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation." arXiv:2404.09556v2 [cs.CV], 25 Jul 2024. Venue "MICCAI 2024" is NOT VERIFIED on the pages I opened (the old note cites the arXiv comments). DOI NOT VERIFIED.

**Question.** Do recent claims of beating a plain U-Net (Transformers, Mamba, scaled CNNs, other frameworks) survive a fair, same-budget benchmark?

**Setup (Sec. 3).**
- Methods: CNN: nnU-Net original, ResEnc M/L/XL (new VRAM presets), MedNeXt L k3/k5, STU-Net S/B/L (H excluded: over VRAM). Transformer: SwinUNETR v1/v2, nnFormer, CoTr. Mamba: U-Mamba Bot/Enc plus an added "No-Mamba Base" ablation. Framework: Auto3DSeg v1.3.0 (SegResNet, DiNTS, SwinUNETR).
- Six datasets: BTCV (n=30), ACDC (200), LiTS (131), BraTS2021 (1251), KiTS2023 (489), AMOS2022 (360).
- Protocol: all trained from scratch (except Auto3DSeg SwinUNETR, which loads pretrained weights by default); one A100 40GB each; **5-fold cross-validation** with the same nnU-Net splits; DSC primary, NSD (2 mm) secondary; averaged over classes and folds. Runtime in A100 GPU hours.
- Resampled / re-run: data folds (5-fold CV). **No repeated seeds are reported.** "Intra-method SD" is the SD across the five folds of one method, not across seeds (Fig. 1 text, Appendix Table 3). I saw no statement about seed repeats; NOT VERIFIED either way.

**Main results.**
- Table 1 (DSC %, BTCV / ACDC / LiTS / BraTS / KiTS / AMOS; VRAM GB; hours):
  - nnU-Net org.: 83.08 / 91.54 / 80.09 / 91.24 / 86.04 / 88.64; 7.7 GB; 9 h
  - ResEnc M: 83.31 / 91.99 / 80.75 / 91.26 / 86.79 / 88.77; 9.1; 12
  - ResEnc L: 83.35 / 91.69 / 81.60 / 91.13 / 88.17 / 89.41; 22.7; 35
  - ResEnc XL: 83.28 / 91.48 / 81.19 / 91.18 / 88.67 / 89.68; 36.6; 66
  - MedNeXt L k3: 84.70 / 92.65 / 82.14 / 91.35 / 88.25 / 89.62; 17.3; 68
  - MedNeXt L k5: 85.04 / 92.62 / 82.34 / 91.50 / 87.74 / 89.73; 18.0; 233
  - STU-Net S / B / L: BTCV 82.92 / 83.05 / 83.36; KiTS 84.93 / 86.32 / 85.84; AMOS 88.08 / 88.46 / 89.34
  - SwinUNETR: 78.89 / 91.29 / 76.50 / 90.68 / 81.27 / 83.81; 13.1; 15
  - SwinUNETRV2: 80.85 / 92.01 / 77.85 / 90.74 / 84.14 / 86.24
  - nnFormer: 80.86 / 92.40 / 77.40 / 90.22 / 75.85 / 81.55; 5.7; 8
  - CoTr: 81.95 / 90.56 / 79.10 / 90.73 / 84.59 / 88.02
  - No-Mamba Base: 83.69 / 91.89 / 80.57 / 91.26 / 85.98 / 89.04; 12.0; 24
  - U-Mamba Bot: 83.51 / 91.79 / 80.40 / 91.26 / 86.22 / 89.13; 12.4; 24
  - U-Mamba Enc: 82.41 / 91.22 / 80.27 / 90.91 / 86.34 / 88.38; 24.9; 47
  - A3DS SegResNet: 80.69 / 90.69 / 79.28 / 90.79 / 81.11 / 87.27; A3DS DiNTS: 78.18 / 82.97 / 69.05 / 87.75 / 65.28 / 82.35; A3DS SwinUNETR: 76.54 / 82.68 / 68.59 / 89.90 / 52.82 / 85.05
- Claims that failed (Sec. 4):
  - Transformers: "Transformer-based architectures (SwinUNETR, nnFormer, CoTr) fail to match the performance of CNNs", including the 2018 original nnU-Net.
  - U-Mamba: the No-Mamba ablation matches it (e.g. BTCV 83.69 vs 83.51 for U-Mamba Bot). Gains were due to coupling with a residual U-Net, not Mamba layers.
  - Auto3DSeg: none of its three methods reaches the original nnU-Net. With the same SwinUNETR, nnU-Net wins on 5 of 6 datasets. Appendix Table 2 (KiTS fold 0): the best Auto3DSeg SegResNet run used about 240 GPU hours (8x A100 40GB) and got 87.77, only above the plain nnU-Net (86.25, 9 h) and below ResEnc M (87.91, 11 h). Another Auto3DSeg SegResNet run with a different setting scored 76.81.
  - MedNeXt: best on most datasets except KiTS, but gaps are small on suitable datasets and part is target spacing. App. Table 5: ResEnc L with isotropic 1 mm spacing gets BTCV 84.01 (MedNeXt 84.70), ACDC 92.64 (92.65), AMOS 89.60 (89.62).
  - Pretraining (App. Table 6): STU-Net L pretrained on TotalSegmentator gains on BTCV (84.28 vs 83.36), LiTS, KiTS; the BraTS fine-tune did not converge (reported as 0).
- Scale/compute: on harder tasks (AMOS, KiTS) scores rise with compute; on BTCV/BraTS little. So "a large new model should not be compared against a much smaller original nnU-Net" (Sec. 4).
- **Dataset suitability (Fig. 1, Appendix Table 3):** ratio = inter-method SD / intra-method SD. Averages over all 19 methods: intra SD BTCV 2.39%, ACDC 0.79%, LiTS 2.89%, BraTS 0.66%, KiTS 2.07%, AMOS 0.53%; inter SD 2.24, 2.83, 3.80, 0.84, 9.03, 2.52; ratios BTCV 94%, ACDC 357%, LiTS 132%, BraTS 127%, KiTS 435%, AMOS 474%. Excluding the Auto3DSeg outliers the ratios fall to 65, 102, 63, 53, 163, 477% (same table). "BTCV exhibits a SD ratio below one, indicating statistical noise may exceed the signal of performance differences between methods."
  Note (mine): the headline ratio is inflated by the three weak Auto3DSeg runs. Without them only AMOS stays near 5x and KiTS 1.6x.
- NSD ranking agrees with DSC (App. Table 4); no Kendall tau is computed.

**Validation pitfalls and recommendations (Sec. 2).**
- P1 coupling the innovation with confounding boosters (residual encoder, extra data, self-supervised pretraining, bigger hardware, 20-fold ensembling on leaderboards). R1: isolate the innovation.
- P2 no well-configured, standardized baseline. R2: adaptation instructions or integration into auto-configuration.
- P3 too few or unsuitable datasets: median of three datasets in recent claims; at least 50% of the benchmark is BTCV or BraTS in many studies. R3.
- P4 inconsistent reporting (ensembling, TTA, post-processing), small custom test sets, selective class reporting. R4: 5-fold CV; ideally separate development and independent test dataset pools.

**Key method.** Suitability score $S_d=\mathrm{SD}_{\text{inter}}/\mathrm{SD}_{\text{intra}}$ per dataset $d$, where intra = SD of one method's DSC over the 5 folds (averaged over methods) and inter = SD of method-mean DSC over methods. $S_d<1$ means noise exceeds the spread of methods. (Their words, Sec. 3.2: low intra-method SD for "statistical stability and a high signal-to-noise ratio", high inter-method SD so that performance "does not saturate".)

**Limitations.**
- Authors: superiority of CNNs "is tied to the current experimental setting of training methods from scratch on benchmarks of limited size"; Transformers may help with more data and better transfer (Sec. 4).
- Mine: no explicit limitations section. No repeated seeds, so run-to-run noise of a single model is not separated from fold noise. No significance tests or confidence intervals on the Table 1 differences. The authors build nnU-Net (a possible neutrality issue, not discussed). Single hardware budget. Dataset choice by popularity. Differences between top CNNs are often a few tenths of a DSC point (for example ResEnc M vs L on BTCV: 83.31 vs 83.35), well below fold SDs of 2% on BTCV.

**Verbatim quotes.**
1. Abstract: "many of these recent claims fail to hold up when scrutinized for common validation shortcomings, such as the use of inadequate baselines, insufficient datasets, and neglected computational resources."
2. Sec. 4: "comparison against the previously missing baseline 'No-Mamba Base' reveals that the mamba layers actually have no effect on performance, and instead, the originally reported gains were due to coupling the method with a residual U-Net (see P1)."
3. Sec. 2 (P4): "researchers often resort to custom train/test splits for controlled comparisons against baselines, but these typically involve small test sets that introduce substantial result instability and question the significance of minor performance gains"
4. Sec. 5: "most methods introduced in recent years fail to surpass the original nnU-Net baseline introduced in 2018."

**Bearing on prize rankings in ink detection.**
- Same pattern as a monthly prize: a "beats the previous best" claim from one run, on a dataset where noise may exceed the signal. Their BTCV (n = 30 cases) is the cautionary analogue for the reader's two labelled regions. Their BTCV fold SD is about 2.4 DSC points while top CNN variants differ by tenths.
- The confound lesson (P1): a prize winner usually changes several things at once (bigger model, more data, augmentation, ensembling, longer training). Compute-matched baselines are the fix; the U-Mamba case (gain came from a residual encoder, not the new layer) is a ready example of an ablation that was missing.
- The pretraining and extra-data pitfall maps directly to prize entries that use extra scroll data or pretrained weights.
- Their fold SD measures data-split variance, not seed variance; the reader's 0.046 AUC seed spread is an independent noise source their benchmark does not address. Their proposed fix (5-fold CV, independent test pools) is not possible with only two labelled regions on one held-out scroll; cross-validation across regions or scrolls would need more labels.
- "A claimed gain is credible if it exceeds both the within-method spread and survives a matched baseline" is the usable rule.

**Explainer hooks.**
- Definitions: baseline, ablation, confounding booster, 5-fold CV, intra- vs inter-method SD, saturation (BraTS), signal-to-noise ratio of a benchmark.
- Redraw: (a) Fig. 1: scatter of intra-method SD (x) vs inter-method SD (y) per dataset, ratio-1 line; BTCV below, KiTS/AMOS far above. (b) A bar pair: U-Mamba vs No-Mamba Base on BTCV (83.51 vs 83.69), showing the "new" layer adds nothing. (c) Compute-vs-DSC plot on KiTS: nnU-Net 9 h 86.04, ResEnc M 12 h 86.79, ResEnc L 35 h 88.17, ResEnc XL 66 h 88.67, MedNeXt k5 233 h 87.74 (Table 1). (d) Auto3DSeg SegResNet on KiTS fold 0: 83.73 (40 h) to 87.77 (240 h) vs ResEnc M 87.91 in 11 h (Table 2).

---------------------------------------------------------------------------

## 3. Wiesenfarth et al., challengeR (short notes)

**Citation.** Wiesenfarth M, Reinke A, Landman BA, Cardoso MJ, Maier-Hein L, Kopp-Schneider A (author list as on the arXiv preprint; published list NOT VERIFIED). "Methods and open-source toolkit for analyzing and visualizing challenge results." Scientific Reports 11:2369 (2021). DOI 10.1038/s41598-021-82017-6 (from the old note and task brief; not seen on a page I opened). Text read: arXiv:1910.05121v2 (Dec 2019).

**Question.** How can challenge organizers show uncertainty in a ranking, not just a table of ranks?

**Setup.** Synthetic data: c_ideal (five algorithms A1-A5, n = 50 cases drawn uniformly from [0.9,1), [0.8,0.9), ..., [0.5,0.6)) and c_random (all five from the same skewed distribution, so there should be one shared rank). Real data: Medical Segmentation Decathlon (MICCAI 2018), 9 of 17 sub-tasks (T1-T9), 19 pseudonymized algorithms, DSC; missing values set to 0 (Sec. II-A). 1000 bootstrap samples (Sec. III).

**What the bootstrap analysis is (Sec. II-D).** For a chosen ranking method, draw b = 1000 samples of n test cases with replacement, re-rank in each, and either (i) read each algorithm's distribution of ranks or (ii) compute Kendall's tau between the full-data ranking and each bootstrap ranking. Alternative: pairwise one-sided Wilcoxon signed-rank tests at 5% with Holm adjustment. They note a non-significant difference "may be due to having too few test cases and cannot be taken as evidence of absence".

**How it is shown (Sec. III-VI; figures redrawn in words, with numbers).**
- Blob plot (Fig. 5, 13): x = algorithm, y = rank; blob area proportional to the share of bootstrap samples giving that rank; black cross = median; 95% bootstrap interval. A few blobs means certainty; many similar blobs means instability.
- Violin plot of Kendall's tau between full ranking and each bootstrap ranking (Fig. 6, 18): in c_ideal tau is always 1; in c_random it is widely dispersed.
- Significance map (Fig. 7, 14): matrix of pairwise significant superiority; c_ideal gives yellow above, blue below the diagonal; c_random is uniform blue.
- Podium plot and ranking heatmap (Fig. 2-3, 11-12): per-case ranks connected across algorithms.
- Line plot of ranks across ranking methods (Fig. 4, 15). Dendrogram/network of task similarity (Fig. 8).

**Main results (Sec. VI).**
- Task T1 (many cases, clear ranking): winner A1 is first in all bootstrap samples (blob plot).
- Task T2 (10 test cases): "all of the algorithms achieved rank 1 in at least one bootstrap sample", partly because significance ranking tied all algorithms (rank 1 in at least 13 bootstrap samples); the 95% interval of A5 covers ranks 4 to 13; "the uncertainty is too large to provide a meaningful ranking" (significance map). Ranking by mean DSC differs from the test-based ranking, suggesting outlier cases drive the mean.
- Across tasks (Fig. 18): T1, T3, T5 very stable; T4, T6, T7 slightly less; T2, T8, T9 least stable.
- Publication practice cited from paper 1 (n = 83 journal-published challenges): 27% showed only a rank table, 39% had boxplots, none visualized uncertainty (Sec. I).
- Cross-task ranking by average rank gives every task equal weight regardless of its sample size or stability (Sec. II-C).

**Recommendations.** Show ranking uncertainty (blob/violin/significance plots) next to the rank table; check robustness across ranking methods; identify tasks that separate algorithms well. It may also be applied to "validation studies performed in the scope of classical original papers" comparing a new method to others (Sec. VII).

**Limitations.** Authors: "bootstrapping in case of few test cases should be treated with caution since the bootstrap distribution may not be a good estimate of the true underlying distribution" (Sec. VI); visualizations "reach their limit when the number of algorithms is too large" (Sec. VII). Mine: uses test-case resampling only, no training-seed variance; MSD data are pseudonymized so it cannot be compared with outside figures; no analysis of how many cases are enough.

**Verbatim quotes (arXiv v2).**
1. Sec. VII: "While the assessment of uncertainty in results is common in many fields of quantitative analysis, it is surprising that uncertainty in rankings in challenges has seemingly been neglected."
2. Sec. VI: "Note that bootstrapping in case of few test cases should be treated with caution since the bootstrap distribution may not be a good estimate of the true underlying distribution."

**Bearing on prize rankings.** A leaderboard of seven same-recipe models would give one blob plot with rank spread; seed repeats could play the role of "cases" (resample runs). With two regions the T2-type caution applies fully (T2 has 10 cases and is already unreadable). The paper's own warning says that a 2-case bootstrap is not a trustworthy estimate (my application).

**Explainer hooks.** Blob plot in words: a diagonal of single large blobs = clear ranking; a smeared square = coin-flip ranking. The c_ideal / c_random pair (identical rank tables, completely different evidence) is the best teaching figure.

---------------------------------------------------------------------------

## Check of ~/personal/research-notes/paper-b/related/variance.md (not edited)

**maierhein2018rankings**
- "Nat. Commun. 9:5217 (2018), DOI 10.1038/s41467-018-07619-7": NOT FOUND in what I read (preprint has no volume/DOI on the page; the arXiv title differs). Not contradicted.
- "150 challenges / 549 tasks": MATCHES (preprint Sec. 2).
- "Bootstrapping test cases: winner stays first in only 21% (DSC), 11% (HD), 9% (HD95) of tasks": MATCHES the preprint wording ("stable ... for 21%, 11% and 9% of the tasks"). DIFFERS in nuance: this is a share of tasks, with no stated threshold; it is not "winner stays first 21% of the time". Say "in only 21% of DSC tasks is the winner's first rank stable".
- "removing one test case lets non-winners rank first in up to 16% of cases": MATCHES ("up to 16% of the cases").
- "median test set 20 cases": MATCHES (IQR 12-33).
- "Corrected Jan 2019 (Table 1 only)": NOT FOUND (not in the preprint; the published version was not seen). Numbers in the published version are NOT VERIFIED.

**wiesenfarth2021challenger**
- "Sci. Rep. 11:2369 (2021), DOI 10.1038/s41598-021-82017-6": NOT FOUND (I read the arXiv 2019 preprint).
- "challengeR: bootstrap rank stability, blob plots, Kendall tau, significance maps": MATCHES (also violin plots, podium plots, ranking heatmaps).
- "with few test cases rankings unstable (MSD task T2)": MATCHES (T2 has ten test cases).

**isensee2024revisited**
- "MICCAI 2024": NOT FOUND on the arXiv v2 page/PDF. Not contradicted.
- "many claimed gains over U-Net vanish under rigorous validation (weak baselines, small datasets, unaccounted compute)": MATCHES (abstract: "inadequate baselines, insufficient datasets, and neglected computational resources"). The "small datasets" point is the paper's P3/P4 (insufficient quantity and suitability; small test sets).
- "CNN U-Nets / nnU-Net best": MATCHES (MedNeXt best on 5 of 6 datasets in Table 1, but the authors say part of that is target spacing; the paper's conclusion is CNN U-Nets in nnU-Net).
- Note (mine): the file says "No paper found reporting a seed-vs-trick comparison for segmentation". Consistent with what I saw: this paper reports fold SDs, not seed SDs.
