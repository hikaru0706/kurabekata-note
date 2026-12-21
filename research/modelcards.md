# Prize-winning community ink-detection models for the Herculaneum scrolls: what they claim and how they measured it

Read 2026-12-21 from the raw README/model-card text of each page (HF `raw/main/README.md`, GitHub raw README, scrollprize.org HTML stripped to text). These are model cards and repositories, not papers. Anything I did not see is marked NOT VERIFIED. Nothing was downloaded except card text and HF/GitHub metadata JSON (for creation dates). Docs/ subfolders and `results/` files that READMEs point to were NOT opened (except Rectina m4's card), so numbers below are the ones printed in the READMEs.

Prize amounts/months are from https://scrollprize.org/winners (month = the "Progress Prizes (Month 2026)" heading the entry sits under).

---

## 1. reader-v2

- Name / author: Reader v2, `domenicor046` (HF), GitHub `DomRusso2`; winners page names "Domenico Russo / @klavis223".
- Licence: MIT (HF card, dataset card, GitHub API). Date: no date on the card; HF repo created 2026-09-27 (HF API metadata), GitHub repo created 2026-09-27.
- URLs: https://huggingface.co/domenicor046/reader-v2 ; https://github.com/DomRusso2/reader-v2 ; https://huggingface.co/datasets/domenicor046/reader-v2-labels
- Built on: the author's own August `ink9um-dense` checkpoint (which "won a Progress Prize", README), fine-tuned 12k steps at 116 keV (`reader-v2-init-ft12k.pth`), then trained 40k iterations (step 40000 released) with the team's `aligned21_hybrid_3d2d` config where "only the datasets and per-object batch quotas changed".
- What changed: labels. Dense native-resolution labels for 70 segments of six objects (PHerc0139 20, 0814 8, 0500P2 18, 0009B 14, 0343P 6, 0172 4), made by resampling the team's ink maps from a finer (about 2.2-2.4 um) scan of the same segment onto the native 8-9 um render. Ink = map >= 128; supervised papyrus = map >= 128 or <= 64. Plus the original `ink_9um` corpus. Training starts at the 128 px tile size (v3 later says v2 reads 128 px tiles).
- Evaluation: "Every test held out; same data, same masks, same metric for every model." Regions: four PHerc0009B segments at 116 keV (scored vs the team's 2.4 um map; one segment also vs human labels); blank-papyrus segment PHerc0139 w053 (false-alarm rate at 80% ink recall); PHerc0841 (three segments, whole scroll never in training, vs team map and vs human labels); PHerc0139 w047 at 113 keV ("outside all label sets"). Metric: AUC, plus false-alarm % at 80% recall. Compared with released `ink_9um` (best of 14 checkpoints), Hecate (team), Nieuwlaar dense-native, own ink9um-dense.
- Seeds/runs: one. HF card: "one training seed". README Limits: "One training seed; checkpoint-to-checkpoint noise on the PHerc0841 mean is about 0.01."
- Headline numbers (Scoreboard table, README and HF card; Reader v2 / released ink_9um best of 14 / best other public):
  - 116 keV PHerc0009B AUC vs team map (4 segments): 0.834 / 0.626 / 0.725 (Hecate; Nieuwlaar also 0.725 in the full table). Margin over best other: +0.109.
  - 116 keV PHerc0009B AUC vs human labels (1 segment): 0.927 / 0.813 / 0.901 (Nieuwlaar). +0.026.
  - False alarms on blank papyrus at 80% recall: 10.4% / 43% / 10.5% (Nieuwlaar); Hecate 58%.
  - PHerc0841 AUC vs team map: 0.858 / 0.708 / 0.848 (Hecate). +0.010.
  - 113 keV PHerc0139 w047 AUC: 0.893 / 0.778 / 0.898 (Nieuwlaar). -0.005 (v2 second).
  - PHerc0841 AUC vs human labels: 0.824 / 0.733 / 0.855 (Hecate). -0.031 (v2 second).
  - Summary line: "First on four of the six tests, second on the other two, and ahead of the team's released checkpoint on all six."
  - Optional modes: 3 depth windows averaged 0.824 -> 0.834 on 0841; mean of v2 and Hecate 0.866 on 0841 human labels, but 31.8% false alarms.
- Prize: $5,000, September 2026 ("reader-v2 ink model": "An ink model distilled onto native 9.6 µm volumes, now seeing wide use in the community.").
- Quotes:
  - Central claim (HF title/README): "Reader v2: beats every public 9 µm ink model on the 116 keV First Letters scan protocol"
  - Seeds/noise: "One training seed; checkpoint-to-checkpoint noise on the PHerc0841 mean is about 0.01."
  - Caveat: "No labelled 116 keV scroll is fully held out yet."
- Fair-comparison issues:
  - The 116 keV tests are "held out" by segment only: "The 116 keV test segments are held out, but other segments of PHerc0009B were in training." Same fragment, neighbouring segments.
  - Labels are teacher-model output, not human: dataset card "the teacher maps are model outputs, not human annotations" and "PHerc0172's maps come from the same scan as its input, so its labels are easier". The main "AUC vs team map" metric therefore scores agreement with another model's output on a finer scan. Human labels exist on only 4 evaluation segments.
  - Margins on the human-label tests are one segment (0009B) or three (0841); the 0.01 checkpoint noise is as large as the 0.010 margin on 0841-vs-team-map. v2 loses to Hecate on 0841 human labels and to Nieuwlaar at 113 keV.
  - README itself notes 0841 "is marked as validation data in the team's own label sets".
  - On PHerc1447 "it shows one letter-like form, not readable lines".
  - `scripts/verify_release_numbers.py` is a self-consistency check of README vs `results/`, not an independent replication (not run by me).

## 2. reader-v3

- Name / author: Reader V3, `domenicor046` / `DomRusso2` (card: "Author: Domenico Russo."). Licence MIT. Date: none on card; HF repo created 2026-10-19, GitHub created 2026-10-19.
- URLs: https://huggingface.co/domenicor046/reader-v3 ; https://github.com/DomRusso2/reader-v3
- What changed vs v2: "One deliberate change: more context." "Reader V3 is Reader v2 trained further on larger tiles, 30k iterations at 256 px and then 20k at 384 px." Architecture, training data and labels stated unchanged. Author attributes: "the 256 px step brought the clearer letters, the 384 px step added AUC and removed false alarms on every test." (My note: v3 therefore also has 50k extra iterations over v2; no equal-compute 128 px control is reported. NOT in README.)
- Evaluation: "Same pixels, same masks, same metric for every model (`results/`). PHerc0841 and PHerc1447 were seen by none of these models." Held-out windows in the table: PHerc0139 w053 (blank papyrus), never-seen 0841 + 1447 windows, 113 keV PHerc0139 w047, 116 keV PHerc0009B (vs human labels). Compared with Reader v2, v8-in (stride 21), Hecate 9.6 um. Metrics: AUC; background marked as ink at 80% human-label recall. Plus qualitative checks (open letters, cut gaps 0.8-1 mm, reversed layer order).
- Seeds/runs: NOT STATED anywhere in the README or the HF card; each AUC is a single value, no CIs.
- Headline numbers (Head-to-head table; Reader V3 / Reader v2 / v8-in / Hecate):
  - Blank papyrus marked as ink (PHerc0139 w053), lower better: 5.5% / 9.2% / 46.1% / 57.6%.
  - Background marked as ink at 80% human-label recall, never-seen 0841 + 1447: 30.4% / 35.4% / 38.8%* / 35.3% (*v8-in stride 42; stride 21 on the two 1447 windows alone 34.2%).
  - 113 keV PHerc0139 w047 AUC: 0.930 / 0.897 / 0.809 / 0.776. Margin over v2 +0.033.
  - 116 keV PHerc0009B AUC vs human labels: 0.943 / 0.927 / 0.870 / 0.893. Margin over v2 +0.016.
- Prize: $5,000, October 2026 ("reader-v3 ink model": "An updated version of the 9.6 µm ink model, now used in the majority of First Letters submissions.").
- Quotes:
  - Central (HF card): "Clearer letters on scrolls it has never seen: ... with over 10x less false ink than Hecate, and the fastest of them all." (ellipsis mine)
  - README: "Better than Reader v2 on every held-out test, at both scan energies (113 and 116 keV)."
  - No seed/variance statement exists. Limits section: "The figures compare readers on known text and blank papyrus; they rank readers, they do not prove text anywhere."
- Fair-comparison issues:
  - Only four tabulated tests; only the false-alarm rows use 0841/1447. The two AUC rows are on PHerc0139 w047 and PHerc0009B, where the v2 README says other segments of the same objects were in training (w047 described as outside the label sets; 0009B only segment-level held out).
  - Gain is attributed to tile size but compute and schedule also differ from v2.
  - Single run, margins 0.016-0.033 AUC against a v2-era checkpoint noise of about 0.01 (from the v2 README).
  - 1447 answer key = human labels of YoussefMoNader's dataset (README links it). w060 "is not legible for any 9 µm model I tested".
  - PHerc0343 U08 and spot 2 shown qualitatively; "closest test I have to a real First Letters hunt", no numbers.

## 3. reader-v4

- Name / author: Reader V4, `domenicor046` ("Author of Reader V4: Domenico Russo"). Licence MIT (code and checkpoint). Date: no date on card ("my other tool release this month"); HF repo created 2026-11-28.
- URLs: https://huggingface.co/domenicor046/reader-v4 ; GitHub README (same text) https://github.com/DomRusso2/reader-v4 (read via raw README; companion https://github.com/DomRusso2/scribble-pu NOT opened).
- What changed: trained from scratch (not from v3 weights) with positive-unlabeled learning. Labels: "Built from Reader V3's training corpus by reducing every ink mask to its 3-pixel medial centreline and treating everything else as unlabeled." Loss: ScribblePU's No-Ascent Brier-nnPU (`BrierNNPULoss`). Schedule: 70k steps at 256 px + 20k at 384 px, bf16, then two short polishing passes (tiling artefacts; light full-mask BCE term).
- Evaluation: showcase figures (side-by-side V3 vs V4 on PHerc 0306B "never-seen scroll", PHerc 0139 w047 "held-out line", PHerc 0343 Nieuwlaar line, "identical display windows"). No table, no metric, no numbers on either page. Claimed "five held-out scroll windows" are not listed.
- Seeds/runs: NOT STATED.
- Headline: parity, not improvement. "near-parity detection across unseen scrolls (statistically indistinguishable from V3 across all five held-out scroll windows)"; "exact same 1x speed" as V3; qualitative claims: crisp pen-width strokes, letters separate, gaps/counters open. Margin over previous best: none claimed quantitatively.
- Prize: $1,000, November 2026 ("ScribblePU and Reader V4": "Positive-unlabelled ink training from scribbled strokes with no negative labels, and Reader V4, a new ink model trained with it.").
- Quotes: "The first Vesuvius ink reader trained from scratch with positive-unlabeled (PU) learning" and "statistically indistinguishable from V3 across all five held-out scroll windows".
- Fair-comparison issues: the "statistically indistinguishable" claim names no test, no numbers, no runs. Labels derive from V3's corpus (itself derived from teacher maps), so V4 is a re-labelling of the same data. The "first PU-trained ink reader" is the author's own claim. 0306B and 0343 are First Letters scrolls already read by others (card credits Warner & Bodill; Nieuwlaar), so the figures are known-text checks.

## 4. Argus V3

- Name / author: Argus V3, `ruiconte` (HF; winners page "Louis Conte Roy De Puyfontaine / @Louis De Puyfontaine"; code github.com/ruiconte/ink-swarm per card). Licence MIT. Date: none on card (mentions "team labels from 2026-09-18"); HF repo created 2026-11-17.
- URL: https://huggingface.co/ruiconte/argus-v3
- What changed vs reader-v3: "Weight average (uniform) of 4 fine-tunes of `domenicor046/reader-v3` (MIT). All four share that initialisation." Each: 12,000 iterations, 256 px tiles, batch 8, SGD, BCE label smoothing 0.5 + Dice, depth order never flipped. "each run used a different random 30 % block-share of the 70 native segments in `domenicor046/reader-v2-labels`". LR 2.5e-4 for two runs, 5e-4 for two. The fourth run also trained on 2.4 um renders (PHerc0139, 1667, Paris 4, 0814) converted by a fitted "scan-transfer kernel" (held-out R2 0.75); "This run is what improved PHerc1447 w058." Inference: 256 px tiles, 8-fold TTA for both models; depth-window shift averaging "adds about one more AUC point" (optional).
- Evaluation: "Native scans no model here was trained on": PHerc0841 (w00 and two auto_grown segments, 113 keV) and PHerc1447 (w058, w060, 116 keV). Metrics: AUC, balanced accuracy at 0.5, Dice, background marked as ink at each model's own 80% recall. Second table on pooled 2.4 um renders (0841 w00; "official validation masks (3)"). Labels: 0841 team labels from 2026-09-18 resampled onto the native render; 1447 refined labels of YoussefMoNader (CC BY-NC 4.0, evaluation only). Reversed depth order on 0841 w00 gives AUC 0.512 ("no invented ink").
- Seeds/runs: no seed statement. One averaged model from 4 fine-tunes with different data shares; variance not reported.
- Headline (Native table; Argus V3 / Reader V3):
  - 0841 w00: AUC 0.924 / 0.913; bAcc 0.835 / 0.764; Dice 0.728 / 0.718; bg-as-ink 11.5% / 13.2%.
  - 0841 auto_grown ...144552896: AUC 0.837 / 0.820; bAcc 0.753 / 0.724; Dice 0.666 / 0.650; bg 31.0% / 33.8%.
  - 0841 auto_grown ...174252405: AUC 0.855 / 0.852; bAcc 0.795 / 0.734; Dice 0.666 / 0.645; bg 20.8% / 23.5%.
  - 1447 w058: AUC 0.860 / 0.856; bAcc 0.779 / 0.713; Dice 0.666 / 0.647; bg 25.4% / 28.1%.
  - 1447 w060: AUC 0.791 / 0.776; bAcc 0.680 / 0.613; Dice 0.558 / 0.493; bg 39.8% / 42.1%.
  - AUC margins over Reader V3: +0.011, +0.017, +0.003, +0.004, +0.015.
  - Pooled 2.4 um: 0841 w00 AUC 0.944 / 0.929. Official validation masks (3): bAcc 0.793 / 0.791 (Argus higher); AUC 0.902 / 0.907 and Dice 0.694 / 0.707 (Reader V3 higher).
  - Prize: $500, November 2026 ("Argus ink models": "The Argus ink model family.").
- Quotes:
  - Central: "Argus V3 beats Reader V3 on every metric of all five native test segments we have, none of which it was trained on."
  - Held-out: "Never used for training or selection: PHerc0841 and PHerc1447."
  - Its own caveat: "Gains on faint strokes are modest."
- Fair-comparison issues: the headline "every metric" covers only the native table; on the official validation masks Reader V3 is higher on AUC and Dice (the card says so). Only five segments, two scrolls, one evaluation, no variance; Argus fine-tunes from Reader V3, which itself descends from v2 labels. The 1447 labels also come from a third party (YoussefMoNader) who built a v8-in model on them; Argus does not compare with v8-in. (For scale: Ehimen's README reports organizer v8-in at 0.862 / 0.810 on 1447 w058/w060 through its own pipeline, vs Argus 0.860 / 0.791 here; not the same pipeline, so only indicative.) Depth order is never flipped in training, so the 0.512 reversed result tests orientation dependence, not label leakage. The 4th fine-tune is the one that helped w058, so the best 1447 result relies on a synthetic-conversion step with R2 0.75.

## 5. Rectina (m1-m4)

- Name / author: Rectina, `evilaliv3` (winners page "Giovanni Pellerano / @evilaliv3"). Licence: MIT; on 2026-12-13 weights and cards changed from CC BY-NC 4.0 to MIT, figure panels remain CC BY-NC 4.0. Dates (card): m1, m2 released 2026-10-31 (PT); m3, m4 released 2026-11-10.
- URL: https://huggingface.co/evilaliv3/rectina (also m4 card https://huggingface.co/evilaliv3/rectina/blob/main/m4/README.md, read via raw).
- What changed: m1 = first training step on eight scrolls with per-scroll quotas, label set 43965c9d120c of 103 units (74 with labels moved between scan resolutions, 5 native units with measured shift, 24 composite units), 128 px patch; m2 = two further steps, 384 px patch. m3/m4 = a second family trained afresh on villa main with bicubic renders, a sampler revisit cap and stages s1, ft116k, s2 (m3) then s3, s4 (m4); m4 card: one RTX 4090, SGD, BCE label smoothing 0.5, "seed 42"; 59 of 87 label sets carry the author's shift corrections ("the labels of the 14 evaluation units were not realigned").
- Evaluation: 14 evaluation units = 8 held-out segments of training scrolls ("validation segments kept out of every training set of this model": 0009B, 0343P, 0500P2 etc.) + 6 control units (0343, ag1, ag2, w00 with organisers' labels; w058, w060 with community labels). Metric: per-unit AUC, differences vs Reader v2 / Reader v3 (counts of units above, median, mean). Overlap check by segment key only ("it compares segments, not neighbouring areas of one volume").
- Seeds/runs: HF index: "Both were trained once, with one seed." and "Not shown here: a spread over seeds (each model is a single run), a correction for multiple comparisons, and calibration of the scores." m4 card, Noise paragraph: "One seed and one trial per model. The noise of a single validation evaluation, estimated on an earlier chain with the same stages, is ... about 0.013; this is a noise on validation, not a measured noise of the AUC on these units, and a difference of that size between two models is not a result."
- Headline (Results table; units above / median diff / mean diff):
  - m1 vs v2: 12 of 14, mean +0.0192 (held-out 8/8 median +0.0270 mean +0.0275; control 4/6 median +0.0104 mean +0.0081).
  - m2 vs v3: 11 of 14, mean +0.0104 (held-out 6/8 median +0.0137 mean +0.0157; control 5/6 median +0.0040 mean +0.0035).
  - m1 vs v3: 6 of 8 held-out (median +0.0162), 3 of 6 control (median -0.0046).
  - m3 vs v2: 9/14, median +0.0089, mean +0.0072. m3 vs v3: 6/14, median -0.0077, mean -0.0047.
  - m4 vs v2: 11/14, +0.0159, +0.0175. m4 vs v3: 10/14, median +0.0049, mean +0.0056 (held-out 6/8, +0.0065, +0.0090; control 4/6, +0.0008, +0.0010; unit 20250919140325 -0.0142 on held-out, ag2 -0.0082 on control).
  - Worked example m4 on ag1: AUC 0.8598.
- Prize: m1/m2 "Rectina ink model": $250, October 2026 ("A new 9 µm ink model."); m3/m4 "Rectina ink models": $500, November 2026 ("The Rectina m3 and m4 ink models.").
- Quotes:
  - Central/uncertainty: "The difference of m4 above Reader v3 is a few thousandths of AUC on one run, and the size of the evaluation to evaluation variation of these means was not measured, so no ranking is claimed."
  - Seeds: "Both were trained once, with one seed."
  - Caveat: "differences that are small beside the evaluation to evaluation variation."
- Fair-comparison issues (all stated by the card itself): the adoption rule (>= 6 of 8 held-out units above reference and median gain > 0.003) was applied to six variants on the same 14 units, "and the choice among them was made on these units" (selection on the test set). "The six control units of m3 and m4 were rendered again with the current binary before being read, while the Reader v2 and Reader v3 maps of the control units were read on the earlier renders", so the two sides of the control comparison do not share input. "The chain from the older readers to these models changes several things at once", so no gain is attributable to one cause. Held-out units are segments of training scrolls (neighbouring windings of the same scroll). Rectina m4 vs v3 held-out +0.0090 is below the stated validation noise of about 0.013 (a balanced-accuracy noise, not AUC, per the card).

## 6. PHerc. 1447 labels dataset

- Name / author: "PHerc. 1447: surfaces w058, w060, w062 with ink predictions", author `YoussefMoNader`. Licence CC BY-NC 4.0 "following the Vesuvius Challenge data license". Date: not on card; HF API createdAt 2026-09-28. URL: https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces
- Contents: three consecutive windings, z = 11000-14500 of the 8.64 um / 116 keV scan; tifxyz geometry; 24-layer native-resolution render; two ink predictions per winding (finetune held out via leave-one-winding-out, and the base v8-in "which has never seen PHerc. 1447"); w058 and w060 also have refined ink labels + certainty mask (255 ink, 0 no ink). w062 labels are not included: "the w062 labels drawn on the earlier grid do not align with this render".
- Label provenance: spiral surface model, then manual editing in VC3D; w058/w060 "are the saved states on which the ink labels were drawn. They are the exact inputs of the finetuning runs." "Predictions are model estimates, not ground truth."
- Own numbers (AUC / AP inside the certainty mask, both predictions held out): w058 base v8-in 0.862 / 0.693, finetuned LOO 0.845 / 0.658; w060 base 0.810 / 0.677, finetuned 0.803 / 0.662.
- Fair-comparison issues: these labels are human-drawn on a surface the author also used to train his own models, and they are what Reader v3 and Argus V3 are scored against on 1447. "Unlabelled pixels inside the mask act as confirmed no-ink" for training; the AUC "background" therefore depends on mask placement. Layer order: both released models read layers reversed (23 to 0); wrong order would hurt. Argus card: labels are "evaluation only". Number of rows: card says size_categories n<1K; the HF API lists 107 files and 1,887,574,911 bytes used; "101 rows" NOT VERIFIED.

## 7. ink generalization repo (Ehimen)

- Name / author: "Vesuvius ink detection across scrolls: a data bug, a fair benchmark, and a smaller model that generalizes", `EhimenNathan` (winners page "Ehimen Nathaniel"). Licence: MIT code; figures follow data's CC BY-NC (README). Date: README says "Work for the Vesuvius Challenge Progress Prize (October 2026)"; GitHub created 2026-10-15. URL: https://github.com/EhimenNathan/vesuvius-ink-generalization
- What changed / what it is: three parts. (1) A depth bug in public ink-label surface pyramids: "In 18 of the 33 volumes of the organizers' `ink/` bucket, level 2 keeps only the first 17 slices of the 65-slice render instead of depth-pooling it" ("pixel-verified on all 18, with the 7 correctly built volumes as negative controls (25/25 agree)"); released `ink_9um` "scores 0.54 AUC on its own training source fed the published level 2, and 0.91-0.93 after our rebuild". (2) An identical-pixel held-out benchmark. (3) A small model B0-256 (5.5 M parameters) trained only on 0139, 1667, Paris4, 0814 (the same four scrolls ink_9um used), versus released ink_9um (34 M).
- Evaluation: held-out sources 0841, 0009B (IR labels), 0500P2 (IR labels), MAN5, plus PHerc1447 (w058/w060) as "a fresh scroll". Metric AUC, reverse depth order, identical pixels; predeclared primary statistic = macro AUC over sources; protocol frozen before scoring.
- Seeds: two seeds reported for each of own B0 (42, 43) and for the organizer `ink_9um` (the two released seeds 42, 43). No variance statement beyond the table.
- Per-seed AUC (README table; 0841 / 0009B / 0500P2 / MAN5): ours s43 0.753 / 0.901 / 0.875 / 0.533; ours s42 0.730 / 0.885 / 0.887 / 0.538; ink_9um s42 0.703 / 0.868 / 0.831 / 0.617; ink_9um s43 0.720 / 0.868 / 0.854 / 0.552. Seed spread inside one model: ink_9um 0.017 (0841), 0.023 (0500P2), 0.065 (MAN5); ours 0.023 (0841), 0.016 (0009B), 0.012 (0500P2).
- Ensembles (macro primary): ours 0.770 vs ink_9um 0.774 ("ours is 0.004 lower ... entirely because of MAN5"); ours wins 3 of 4 sources, pooled AUC 0.760 vs 0.751, AP 0.616 vs 0.598.
- PHerc1447 (pooled): ours s43 0.745, s42 0.733; ink_9um s43 0.682, s42 0.674; organizer v8-in 0.832 (w058 0.863, w060 0.812). "Our B0 beats ink_9um on this fresh scroll as well (+0.05 to +0.07), but the organizers' newest model is clearly better here".
- Negative results reported: fine-tuning v8-in did not beat v8-in (macro 0.665 vs 0.678); MAN5 "is near chance for every model".
- Prize: $250, October 2026 ("Zarr downsampling issue": "Found a problem in the released data where downsampled zarr levels kept only the first depth slices, and trained a smaller version of the ink9um recipe.").
- Quote (limitations): "The four test sources informed our design choices (patch size, loss, backbone): they are held-out sources, not an untouched final test."
- Fair-comparison issues: the model claim is limited to "the released ink_9um" and the README says so. The "smaller model wins" margins (0.01-0.05 AUC on single sources) are the same size as the seed-to-seed gaps in the same table; with two seeds no interval is given. The test sources steered design, the README admits. Resampling stores cost v8-in about 0.06 AUC on 1447 (0.793/0.760 vs native 0.862/0.810), so cross-model numbers depend on the pipeline.

## 8. validation harness (khj1222)

- Name / author: "Vesuvius Challenge — Progress Prizes", repo `khj1222/vesuvius-challenge` (winners page: "Hyojun Kwon"). Licence MIT (README: "Everything here is MIT-licensed"; GitHub API MIT). Date: GitHub created 2026-07-21, last pushed 2026-12-20; README reproduction dated 2026-07-21. URL: https://github.com/khj1222/vesuvius-challenge
- Only the top-level README was read (about 41 KB); docs/09-37 were NOT opened, so the numbers below are the README's summaries.
- What it is: not a model. Held-out validation tooling (`make_validation_mask.py`, `eval_validation.py`, `sweep_checkpoints.py`, `run_cv_folds.py`), validation patches from 0 to 1,337 on one segment; 3-fold CV "established ... improvements below ~0.03 F1 are noise, and the last checkpoint is not the best one". Then experiments (labels, depth, scoring released checkpoints, cross-scroll).
- Evaluation: F1 (and AUC) on held-out regions; leave-one-scroll-out for cross-scroll results.
- Seeds/variance statements (README): "two released seeds differ by 0.22 F1 at step 75k on the same held-out region"; cross-scroll "seeds differ by 0.01-0.03 where in-scroll seeds differ by 0.22, and ensembling two seeds recovers only +0.005 to +0.009" ("bias, not variance"); noise floor 0.03 F1.
- Headline numbers: all 14 released ink_9um checkpoints on the three segments that ship a validation mask: F1 0.74-0.77 vs 0.98+ on their own training pixels ("a memorisation gap of 0.22 to 0.45"). Cross-scroll signal "+0.06 to +0.17 F1 over the trivial 'everything is ink' baseline". Pseudo-label self-training +0.030 F1 (arm C) and +0.046 F1 (arm D, transductive) vs "a human annotation on one segment buys +0.320 F1 on seven segments". Reader V3 vs ink_9um on three PHerc0841 segments (AUC vs open human labels): "from 0.68-0.77 (ink_9um) to 0.83-0.92".
- Prize: July 2026, $1,000 ("Ink detection validation harness": "A reworked ink-detection tutorial with proper held-out validation splits, plus an upstream OOM fix."). README also states the repo's ink experiments won a September 2026 prize; winners page September: "Ink detection experiments", Hyojun Kwon, $500 ("Various ink detection experiments with manual and pseudo labels, measuring cross-scroll generalisation and more.").
- Quotes: "improvements below ~0.03 F1 are noise" (README section 1) and "A July 2026 Progress Prize was awarded to the held-out validation harness in this repository."
- Fair-comparison issues: the README's own docs/17 summary says the three shipped validation masks "are all cut through annotated regions rather than taken whole", so the 0.74-0.77 "held-out" F1 is held-out pixels of segments the released models trained on, not new scrolls; the trained model gains "+0.14 and +0.07 F1 more" on held-out pixels nearest training pixels. The 0.03 noise floor comes from 3 folds on one segment (w00). The Reader V3 comparison "reproduces KLAVIS's published gap through a different render path; it is not a new claim about the model."

## 9. Prize pages

- Winners (https://scrollprize.org/winners), ink-related entries (month, amount, title, author, description, copied from the page):
  - July 2026: $1,000 "Ink detection validation harness", Hyojun Kwon, "A reworked ink-detection tutorial with proper held-out validation splits, plus an upstream OOM fix."
  - August 2026: $1,000 "Ink checkpoint benchmarking", Domenico Russo, "Benchmarks all 14 released 9 µm ink checkpoints, and retrains from dense teacher labels instead of the sparse hand-labelled strips."; $1,000 "How many depth slices?", Paulo Sergio Camillo; $500 "Dense pseudo-labels & checkpoint repair", Erwin Nieuwlaar; $250 "Checkpoint averaging", Armando Gaona de Stefani, "Careful checkpoint-averaging experiments on the ink models."
  - September 2026: $5,000 "reader-v2 ink model" (Russo); $500 "Ink detection experiments" (Kwon); $250 "Ink ensembling", Alex Clark, "Small quantitative improvements to ink detection via ensembling."; $250 "Ink training leakage fix", Miika Kestilä, "Fixes a data-leakage bug in 3D ink training."
  - October 2026: $5,000 "reader-v3 ink model" (Russo); $250 "Rectina ink model" (Pellerano); $250 "Zarr downsampling issue" (Ehimen Nathaniel); $500 "ink-sdk" (Wainer, Camillo).
  - November 2026: $1,000 "ScribblePU and Reader V4" (Russo); $500 "Argus ink models" (Conte Roy De Puyfontaine); $500 "Rectina ink models" (Pellerano); $500 "ink-sdk and Ink Viewer" (Wainer, Camillo); $5,000 "ScrollFiesta! tools" (Kyles and colleagues); $250 each "Ink and surface orientation" (Kartoun; Rodrigues).
  - The page gives descriptions only, no evaluation criteria and no seed/variance requirement.
- Prizes page (https://scrollprize.org/prizes), Progress Prize criteria, verbatim list heads: "We favor submissions that: Are released or open-sourced early. ... Actually get used. ... Improve results quantitatively on real data. ... Show side-by-side comparisons with existing methods on real data ... Resolve outstanding bugs in tools that people are using ... Are well documented." Also: "Your submission needs to sell your method: convince us that it works better than what already exists, on diverse real data, not just on one cherry-picked region. For ink detection, show before/after examples on several different scrolls." "The next deadline is 11:59pm Pacific, December 31st, 2026!"
  - Grand/First-Letters prize pages carry a held-out requirement: "Run your method on the public input renders/volumes with known ground truth (using k-fold validation if you trained on them) and include the results." and "Do not include overlap between training and prediction regions". No seed or variance requirement found on the page (searched "seed" absent in my reading; NOT exhaustively verified).
  - 3D Ink Detection Prize: $150,000, deadline January 10th, 2027 (11:59pm Pacific); judged by papyrology experts on reserved regions: "We expect a winning method to detect legible text in at least 5 of the reserved scroll regions". Models "reader-v3, reader-v4, ink_9um" are explicitly allowed. 2027 Grand Prize deadline June 25th, 2027.

---

## Comparison table

| model | change | eval regions | metric | margin claimed | runs/seeds reported | prize |
|---|---|---|---|---|---|---|
| reader-v2 | dense native labels from team teacher maps (70 segments, 6 objects), init from author's ink9um-dense, 40k iters | 0009B 4 segments (116 keV, same fragment as training), 0841 (whole scroll), 0139 w047, blank w053 | AUC vs team map and vs human labels; false-alarm % at 80% recall | 0009B vs map +0.109 over Hecate; 0841 vs map +0.010; loses 0841 human labels (0.824 vs 0.855) and w047 (0.893 vs 0.898) | "one training seed"; checkpoint noise about 0.01 | $5,000, Sep 2026 |
| reader-v3 | v2 trained further on 256 px (30k) then 384 px (20k) tiles; same labels/data | blank w053; 0841+1447 (never seen); 0139 w047; 0009B vs human labels | AUC; background-as-ink at 80% recall | w047 +0.033, 0009B +0.016 over v2; false ink 5.5% vs 9.2%, 30.4% vs 35.4% | not stated (single values) | $5,000, Oct 2026 |
| reader-v4 | from scratch, PU learning, 3 px centreline labels from V3 corpus, 70k@256 + 20k@384 + 2 polish passes | 5 unnamed "held-out scroll windows"; showcase figures on 0306B, 0139 w047, 0343 | none tabulated; "statistically indistinguishable from V3" | none (parity at same speed) | not stated | $1,000, Nov 2026 |
| Argus V3 | uniform weight average of 4 fine-tunes of reader-v3 on different random 30% shares of v2-labels; one run adds converted 2.4 um renders | 0841 (3 segments), 1447 w058/w060 | AUC, bAcc@0.5, Dice, background-as-ink | AUC +0.003 to +0.017 over Reader V3; w060 bAcc +0.067; reversed on official validation masks (V3 higher AUC/Dice) | no seed statement; one averaged model | $500, Nov 2026 |
| Rectina m1/m2 | m1 on 8 scrolls, 103-unit label set, 128 px; m2 two more steps, 384 px | 14 units: 8 held-out segments of training scrolls + 6 control | per-unit AUC, units above, median/mean diff | m2 vs v3 mean +0.0104 (11/14); m1 vs v2 +0.0192 (12/14) | "each model is a single run"; spread not shown | $250, Oct 2026 |
| Rectina m3/m4 | retrained on villa main, bicubic renders, revisit cap, stages s1-s4 | same 14 units, controls re-rendered for m3/m4 only | per-unit AUC | m4 vs v3 mean +0.0056 (10/14, median +0.0049); m3 vs v3 -0.0047; "no ranking is claimed" | "trained once, with one seed" (seed 42); validation noise about 0.013 | $500, Nov 2026 |
| ink generalization (Ehimen) | small B0-256 (5.5 M) on 4 scrolls vs ink_9um (34 M); pyramid bug report | 0841, 0009B, 0500P2, MAN5, + 1447 | AUC, identical pixels, reverse depth; macro primary | wins 3 of 4 sources; macro 0.770 vs 0.774 (lower); loses to v8-in on 1447 (0.745 vs 0.832) | 2 seeds each (42, 43), table gives both; no variance estimate | $250, Oct 2026 |
| validation harness (khj1222) | tooling: held-out splits, CV, checkpoint sweeps; experiments | held-out regions of shipped validation masks; leave-one-scroll-out | F1 (also AUC) | not a model; 14 released ink_9um checkpoints F1 0.74-0.77 held-out vs 0.98+ train; noise floor 0.03 | 3-fold CV; 2-seed comparisons; "two released seeds differ by 0.22 F1" | $1,000, Jul 2026 (+ $500 Sep 2026 for experiments) |

Cross-cutting points for a fair comparison (mine, labelled as inference where it goes beyond the pages):
1. Nobody compares all models on the same pixels. Reader v2/v3 use 0009B, 0841, 0139 w047; Argus uses 0841+1447 and compares only with Reader V3; Rectina uses 14 units and compares with v2/v3; Ehimen compares with ink_9um/v8-in. Only Ehimen states "identical pixels" across his own set.
2. Every claimed margin from v2 onward is a single training run except Ehimen's two seeds. The only stated noise numbers: v2 about 0.01 on the 0841 mean (checkpoint-to-checkpoint), Rectina about 0.013 (validation balanced accuracy, estimated on an earlier chain), khj 0.03 F1, Ehimen's own seed spread up to 0.065 AUC (MAN5, ink_9um). Argus (+0.003 to +0.017 AUC) and Rectina m4 (+0.0056 mean) margins are within or near those scales.
3. Labels are model-derived in the v2/v3/v4/Argus lineage (teacher maps from finer scans; v4 and Argus reuse the v2/v3 corpus), so "AUC vs team map" is agreement with another model. Human-label tests are one segment (0009B) or a few (0841, 1447 w058/w060).
4. "Held-out" often means different segments of the same object (v2's 0009B, Rectina's 8 held-out units, khj's validation masks). Whole-scroll unseen tests are 0841 and 1447.
5. Layer order matters: Ehimen scores "reverse depth order"; Argus reports 0.512 for reversed 0841 w00; v3 and the 1447 dataset both say which direction to read.

---

## Check of existing notes (~/personal/research-notes/paper-b/related/vesuvius.md; not edited)

Scope: sections readerv2, readerv3, readerv4, argusv3, rectina, pherc1447labels, ehimen2026generalization, khj2026harness, and the winners/prizes paragraphs. 22 double-quoted strings checked: 13 VERBATIM or verbatim fragment, 9 not verbatim (listed below). Caveat: the notes file itself warns its quotes came from a summarizing fetch; this check used raw README text, which is why several drifted.

### Quote check

| # | section | quoted text in notes | result |
|---|---|---|---|
| 1 | readerv2 | "one training seed" | VERBATIM (HF card "one training seed"; README "One training seed") |
| 2 | readerv2 | "no labelled 116 keV scroll is fully held out yet" | VERBATIM (README "No labelled 116 keV scroll is fully held out yet." capital N) |
| 3 | readerv2 | "the teacher maps are model outputs, not human annotations" | VERBATIM (dataset card "the teacher maps are model outputs, not human annotations") |
| 4 | readerv2 / winners | "distilled onto native 9.6 um volumes, now widely used" | DIFFERS: page is "An ink model distilled onto native 9.6 µm volumes, now seeing wide use in the community." |
| 5 | readerv3 | "so the README attributes the gains to the larger tiles" | NOT FOUND: README says "so the gains come from training on larger tiles, not from new data" (PARAPHRASE OK in meaning, but the quote marks are wrong) |
| 6 | readerv3 | "over 10x less false ink than Hecate" | VERBATIM (HF card and README) |
| 7 | readerv3 / winners | "used in most First Letters submissions" | DIFFERS: page is "now used in the majority of First Letters submissions." |
| 8 | readerv4 | "statistically indistinguishable from V3 across all five held-out scroll windows" | VERBATIM |
| 9 | argusv3 | "a different random 30 % block-share" | VERBATIM (card: "each run used a different random 30 % block-share of the 70 native segments") |
| 10 | argusv3 | "Never used for training or selection: PHerc0841 and PHerc1447" | VERBATIM |
| 11 | argusv3 / winners | "The Argus ink model family" | VERBATIM (winners page "The Argus ink model family.") |
| 12 | rectina | "Both were trained once, with one seed" | VERBATIM (period follows) |
| 13 | rectina | "Not shown here" | VERBATIM fragment ("Not shown here: a spread over seeds (each model is a single run)...") |
| 14 | rectina | "a few thousandths of AUC on one run" | VERBATIM fragment |
| 15 | rectina | "no ranking" | VERBATIM fragment ("so no ranking is claimed") |
| 16 | pherc1447labels | (no double-quoted text in this section) | n/a |
| 17 | ehimen | "only two seeds ... no variance estimates" | NOT FOUND: README has no such sentence; the word "seed" appears only in table row labels. What it does say: "The four test sources informed our design choices ...: they are held-out sources, not an untouched final test." So the notes' claim of an author statement on variance is unsupported; the fact (two seeds per model, no intervals) is true. |
| 18 | ehimen / winners | "Ehimen Nathaniel" | VERBATIM (winners page "Ehimen Nathaniel"; GitHub user is EhimenNathan) |
| 19 | khj | "Released ink_9um seeds differ by 0.22 F1 at step 75k on the same held-out region" | DIFFERS: README says "two released seeds differ by 0.22 F1 at step 75k on the same held-out region." |
| 20 | khj / winners | "ink-detection validation harness with held-out splits" | DIFFERS: winners page title "Ink detection validation harness", description "A reworked ink-detection tutorial with proper held-out validation splits, plus an upstream OOM fix." |
| 21 | winners | "Benchmarked all 14 released 9 um ink checkpoints and retrained from dense teacher labels" | DIFFERS: page "Benchmarks all 14 released 9 µm ink checkpoints, and retrains from dense teacher labels instead of the sparse hand-labelled strips." (present tense; truncated) |
| 22 | winners | "Ink ensembling with small quantitative gains" | DIFFERS: title is "Ink ensembling"; description "Small quantitative improvements to ink detection via ensembling." |
| 23 | prizes | "early open-source release, real adoption, quantitative gains on public data, side-by-side comparisons, and good documentation" | PARAPHRASE OK, not verbatim: the page's list is "released or open-sourced early", "Actually get used", "Improve results quantitatively on real data", "Show side-by-side comparisons with existing methods", "Are well documented". The notes already flag it as a fetch-tool paraphrase; the quote marks should come off. |

(Rows 4, 7, 11, 18 are repeats of a string used in two sections; counted once each in the "22 distinct" total above: 22 distinct quoted strings, of which 9 are not verbatim: #4, #5, #7, #17, #19, #20, #21, #22, #23.)

### Number and fact check

- readerv2: all table numbers MATCH (0.834 / 0.626 / 0.725; 0.927 / 0.813 / 0.901; 0841 0.858 / 0.708 / 0.848 and 0.824 / 0.733 / 0.855; w047 0.893 / 0.778 / 0.898). 12k-step init MATCHES. Pseudo-label counts (0139 20, 0500P2 18, 0009B 14, 0814 8, 0343P 6, 0172 4; total 70, six objects) MATCH. Threshold >=128 / <=64 MATCHES. Withheld segments (0009B 4, 0500P2 2, 0343P 2, 0172 2, all 0841) MATCH. "noise about 0.01" MATCHES. Prize $5,000 Sep 2026 MATCHES. "false-alarm rate on blank papyrus at 80% recall" MATCHES (10.4% / 43%). Note: the notes label best other "(Hecate)" for 0.725; Nieuwlaar ties at 0.725 in the full table (minor).
- readerv3: 30k@256 then 20k@384 MATCHES; 5.5% / 9.2%, 30.4% / 35.4%, 0.930 / 0.897, 0.943 / 0.927 MATCH. "Number of runs: NOT STATED" MATCHES. Model card has no formal metric: MATCHES. Prize $5,000 Oct 2026 MATCHES.
- readerv4: 70k@256 + 20k@384, two polishing passes MATCH; $1,000 Nov 2026 MATCHES. "No metric, no numbers", seeds NOT STATED MATCH. Companion repo not opened (still true here; I read the reader-v4 GitHub README, which is the same text as the HF card).
- argusv3: every figure in the w058/w060 comparison MATCHES (0.860 vs 0.856; bAcc 0.779 vs 0.713; Dice 0.666 vs 0.647; bg 25.4 vs 28.1; 0.791 vs 0.776; 0.680 vs 0.613; 0.558 vs 0.493; 39.8 vs 42.1). AUC margins 0.004 and 0.015 MATCH. LR 2.5e-4 x2 and 5e-4 x2, 256 px, 8-fold TTA, 4th run uses 2.4 um renders MATCH. Prize $500 Nov 2026 MATCHES. Extra: the headline claim "beats Reader V3 on every metric of all five native test segments" is accurate for the native table but the card's own pooled "official validation masks" table has Reader V3 higher on AUC (0.907 vs 0.902) and Dice (0.707 vs 0.694); the notes omit this.
- rectina: all figures MATCH (m4 vs v3 10 of 14, mean +0.0056, median +0.0049; held-out 6 of 8 mean +0.0090; control 4 of 6 mean +0.0010; unit 20250919140325 -0.0142). Prizes $250 Oct, $500 Nov MATCH. Additional facts the notes lack: m3/m4 controls were re-rendered for m3/m4 only; adoption rule applied to six variants on the same 14 units; licence changed to MIT on 2026-12-13; m4 card gives "seed 42" and validation noise about 0.013.
- pherc1447labels: w058, w060, w062; 8.64 um; z = 11000-14500; 24-layer; CC BY-NC 4.0; labels only for w058 and w060 (255 ink, 0 no ink); manual VC3D editing: all MATCH. "101 rows": NOT VERIFIED (card gives only size_categories n<1K; HF API lists 107 files). "1.89 GB": MATCHES HF API usedStorage 1,887,574,911 bytes. "Evaluation-only (argus-v3 card)": MATCHES ("CC BY-NC 4.0, evaluation only"). The card states labels "are the exact inputs of the finetuning runs" for the author's own models; the notes do not mention this.
- ehimen2026generalization: all AUC numbers MATCH (ink_9um s42/s43 0841 0.703/0.720, 0009B 0.868/0.868, 0500P2 0.831/0.854, MAN5 0.617/0.552; B0 s43/s42 0.753/0.730, 0.901/0.885, 0.875/0.887, 0.533/0.538; 1447 pooled 0.682, 0.674, 0.745, 0.733, 0.832; macro 0.774 vs 0.770). Pyramid bug numbers (18 of 33, 17 of 65 slices, 0.54 vs 0.91-0.93) MATCH. Prize $250 Oct 2026 MATCHES. The wording claim at quote #17 is the only problem.
- khj2026harness: F1 0.74-0.77 vs 0.98+, gap 0.22-0.45, cross-scroll seeds 0.01-0.03, ensembling +0.005 to +0.009, noise floor 0.03, +0.030 to +0.046 vs +0.320, Reader V3 0.83-0.92 vs 0.68-0.77: all MATCH. Prize: $1,000 July 2026 MATCHES. Link between handle khj1222 and the winner: the notes say the link is "my inference ... not stated on a page"; the repo README does state "A July 2026 Progress Prize was awarded to the held-out validation harness in this repository", and the winners page names "Hyojun Kwon" on the July harness entry, so the link is supported (DIFFERS from the notes' statement; the README text itself does not print the name Hyojun Kwon in the part I read). Also the notes omit that khj1222 also got $500 in September 2026 for the experiments the seed numbers come from.
- Winners paragraph: Jul $1,000 Kwon; Aug Russo $1,000, Camillo $1,000, Nieuwlaar $500, Gaona de Stefani $250; Sep Russo $5,000 reader-v2, Clark $250, Kestilä $250; Oct Russo $5,000 reader-v3, Pellerano $250, Nathaniel $250; Nov Russo $1,000, Conte Roy De Puyfontaine $500, Pellerano $500, Wainer + Camillo $500 (page title "ink-sdk and Ink Viewer"; October also has ink-sdk $500), Kyles et al. $5,000 ("ScrollFiesta! tools"), Kartoun $250, Rodrigues $250; Feb 2025 Schilling $1,000 "Ink detection refinements": all amounts and months MATCH. Spelling "Kestila" vs page "Kestilä" (cosmetic).
- Prizes paragraph: 3D Ink Detection $150,000, deadline 2027-01-10; Grand Prize 2027 deadline 2027-06-25; reader-v3, reader-v4 and ink_9um listed as allowed; next Progress deadline 2026-12-31: all MATCH. "No variance or seed requirement mentioned": consistent with what I read, but the pages do say to include held-out validation results ("using k-fold validation if you trained on them"), and for large-window models "you must demonstrate the letters and words are not hallucinated", which the notes could cite.
