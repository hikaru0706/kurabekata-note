# Herculaneum scrolls: verified reading notes (for the explainer)

Read on 2026-12-21. Everything below was seen on a page/PDF actually opened. "NOT VERIFIED" = not seen. Page-fetch summaries (WebFetch) were used for PLOS ONE, HF model card, PMC, scrollprize.org pages; the arXiv paper was read directly as full text (pdftotext of v2).

## 1. Parker et al. 2019 (PLOS ONE)
**Citation.** Parker CS, Parsons S, Bandy J, Chapman C, Coppens F, Seales WB. "From invisibility to readability: Recovering the ink of Herculaneum." PLOS ONE 14(5): e0215775, published 8 May 2019 (received 1 Feb, accepted 8 Apr). DOI 10.1371/journal.pone.0215775. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0215775 . Coppens is at Bruker Micro-CT; others at Univ. of Kentucky.

**What it shows.** Carbon ink is not invisible in micro-CT: it leaves a faint signature, partly as a change in surface shape ("morphological contrast") and not only brightness. A 3D CNN trained on photographs of ink as labels can make that signature visible, on a lab-made carbon-ink phantom scroll and on one real fragment.

**Pipeline / facts (all from the paper's sections as named).**
- Pipeline (Methods): micro-CT scan -> segmentation of writing surfaces (virtual unwrapping) -> flattening -> a new "texturing" module producing (a) an ink prediction image (white = ink) and (b) a "photorealistic" RGB rendering. Baseline = standard integral texturing filter (S1 Appendix).
- Network (Methods): 3D CNN on subvolumes sampled along the writing surface. Subvolume size / layer details NOT stated in the main text (as seen). Labels: binary ink/no-ink from photographs of opened reference manuscripts, aligned to CT via virtual unwrapping. Photorealistic network: same architecture, trained on RGB values.
- Notecard phantom (Fig 1): carbon ink on card, scans at 42 kV/190 uA and 130 kV/61 uA; ink mounds 2-3x card thickness. SEM (Fig 2): ink layer 3-5 um thick, plus 4-12 um absorbed into substrate (est. total depth 3-17 um).
- Resolution (Scan resolution section): papyrus ridges 50-200 um, cells ~50-100 um; ideal voxel <= 3 um; experiments in the 3-17 um range. Discussion: detectability estimated at 3-12 um voxels, likely nearer the low end.
- Phantom data: modern papyrus rolled, 6x5 grid of delta-like symbols, column n has n ink applications (1-6); EDS found no iron or lead in the ink; scanned at 12 um voxel.
- Real data: PHerc. Paris 2, Fragment 96 ("lunate sigma"); reference photo from confocal microscope. Scan voxel size/energy for it: NOT stated in what I saw.
- Evaluation: phantom = six runs, each holding out one column; fragment = k-fold-style cross-validation over ten non-overlapping regions, predictions stitched into one image (Fig 5). Qualitative; no AUC reported in what I saw.
- Results (Figs 6-8): column 1 (1 coat) at the edge of detection at 12 um; column 2 clearly detected; strongest in columns 5-6; false positives follow papyrus fibres. Lunate sigma letter form discernible, with a curved boundary unlikely to come from linear fibres.

**Limitations.** Few training examples; unknown effect of manuscript chemistry/construction; scan parameters vary (normalisation needed); thin ink near detection limit; fibre-aligned false positives; faint intensity signal from Ca/Al/Mg/Sr/Pb cannot be ruled out; no text from a closed Herculaneum scroll yet ("a foundation").

**Quotes (verbatim as returned by the fetch tool; re-check on page).**
- Abstract: "micro-CT data fails to capture _any_ information representing the presence of carbon ink." (this is the claim they refute)
- Introduction: "In this paper, we refute those claims and conclusively demonstrate the detectability of carbon inks in micro-CT."
- Results (lunate sigma): "our methods are capable of detecting carbon ink on authentic Herculaneum fragments."

**Explainer hooks.** Define "intensity contrast" vs "morphological contrast" (ink makes mounds 2-3x thicker than the substrate on the notecard). Redraw the phantom grid (columns with 1..6 ink coats, detection improving with coats). Voxel-size ladder: ridge 50-200 um vs ink layer 3-5 um vs 12 um voxel.

## 2. Angelotti et al. 2026 (arXiv 2606.29085)
**Citation.** Angelotti G, Parsons S, Nicolardi F, Nader Y, Johnson S, Josey D, Henderson P, Schilling H, Rudolph J, McDonald F, Dal Pra E R, Tafforeau P, Mirone A, Parker C S, Posma J P, Kyles B, Vergara C, Lavorante A, Villa R, Robustelli M C, D'Angelo M, Del Mastro G, McOsker M, Fleischer K, Chapman C, Friedman N, Seales W B (27 authors). "Complete virtual unwrapping and reading of a rolled Herculaneum papyrus." arXiv:2606.29085 [eess.IV]. v1 27 Jun 2026; v2 23 Nov 2026 (current; text below is v2). DOI 10.48550/arXiv.2606.29085. https://arxiv.org/abs/2606.29085 . Preprint: peer-review status NOT VERIFIED. The /html/ URL returned 404; read from the PDF.

**What it shows.** Using 2.4 um synchrotron CT (ESRF BM18) plus ML-assisted surface segmentation and ink detection, the preserved writing surface of PHerc. 1667 was completely unwrapped and read (first Herculaneum papyrus read completely by virtual unwrapping; transcribed/cross-checked by nine papyrologists). In PHerc. Paris. 4 the ink is directly visible in the 2.4 um CT, allowing 3D ink segmentation as a check. In PHerc. 139 the title/author were recovered: Philodemus, On Gods, Book 8.

**Pipeline (Technical strategy, Fig. 1; five stages).**
1. Fixturing: photogrammetry of the exterior -> fitted 3D-printed nylon case (HP Multi Jet Fusion), PTFE sheet lining (Japanese paper for Paris. 4) (Methods stage 1).
2. Synchrotron scan, production protocol: 2.4 um isotropic voxel, 22 cm sample-to-detector propagation distance, 78 keV average energy, polychromatic beam from BM18 (Methods stage 2; Fig. 1 stage 2; Ext. Data Table 1: PHerc. 1667 2.399 um, 78 keV, 0.22 m, Paganin phase retrieval delta/beta=1000). A targeted slab of PHerc. 1667 at 1.129 um/59 keV also scanned. PHerc. 139 scan: 113 keV mean, 1.2 m, 9.362 um effective pixel (Ext. Data Fig. 2 caption). Earlier Herculaneum phase-contrast work used 46-47 um pixels (Methods). Trade-off: higher energy/shorter distance reduce "decoherence" blur from dense carbonised fibres/graphite.
3. Virtual unwrapping (Fig. 2): learned recto-surface segmentation (residual-encoder nnU-Net-style 3D U-Net, loss = Medial Surface Recall + cross-entropy + soft Dice; labels are approximate, not voxel-exact) -> grow quadrilateral mesh M, manual correction, copy/offset to neighbouring wraps and refine -> reparametrise to 2D with low stretch/shear (flattening) -> sample CT along the surface normal to get the "surface-conditioned render" S(u,v,d), a warped 3D volume = stack of aligned 2D slices (this is the "surface volume").
4. Ink detection (Methods stage 4): models take 3D chunks of S and predict a 2D ink map in (u,v). 3D ResNet encoders + U-Net-style decoder (2D after depth pooling or 3D before reduction; details in Supplementary Tables 3-4, not seen). Input 256x256 px in the surface plane = about 614x614 um at 2.4 um. ResNet3D-50 encoder initialised from Kinetics-700 + Moments-in-Time video weights (label-coverage ablation). Loss: Dice + BCE with label smoothing. Initial labels = registered infrared photographs of opened fragments PHerc. 9B, 343P, 500P2 (MegaVision multispectral, 50 MP camera) ("direct-visibility labels"). Then iterative pseudo-labelling (model predicts, expert selects, fine-tune): for PHerc. 1667, three columns and five iterations. Ablation: label sets from rounds, developed on segment l2, assessed qualitatively on held-out segment l5 (no reference labels): more text appears. Models are said not to be trained on characters/words/OCR; local context only, as a guard against hallucinated letters.
5. 3D ink segmentation for Paris. 4: 3D residual U-Net, per-voxel ink probability, 256^3-voxel patches; coarse labels from a custom 3D DINOv2 embedding (expert-picked ink voxels -> prototype -> cosine similarity), multiplied with a separate volumetric detector, then student/self-distillation rounds.
6. Papyrology: accepted readings need (i) surface tight to the papyrus layer, (ii) letterforms consistent across renderings/inference passes, (iii) independent endorsement or consensus; underdots = uncertain letters, brackets = restorations.

**How much text.** PHerc. 1667: ~860 cm^2 of preserved writing surface located inside 1231 cm^2 of unwrapped papyrus; lower part of 22 columns or column-equivalents, up to 12 lines each; 33 cm^2 holds traces not securely decipherable (Results, Fig. 3). Text appears to be ethics/moral perfectibility, Stoic context (mention of Aristocreon). PHerc. 139: title "Philodemus, On Gods, Book 8" (adds that On Gods had at least 8 books); ink predictions there are "broad, rounded and locally discontinuous". Paris. 4: 2.4 um data confirms the 2023 Grand Prize reading (Fig. 5 compares with 7.91 um data). Corpus estimate (Intro): of 659 unopened inventory numbers, at least 388 may hold substantial continuous text, 179 potentially (nearly) complete; ~1.6-2.15 km papyrus, 21,000-36,000 columns (the authors' estimate, from cited refs).

**Limitations (Discussion).** Not every scroll will be readable. Two bottlenecks: geometric (mergers, holes, "sheet switches" in compressed regions) and radiometric (ink evidence weak, varies by recipe, degradation, X-ray diffusion). Full-scroll sub-micron scans impractical. "Complete" is used in a bounded sense (preserved surface only). Ink maps are enhancement, not photographs.

**Quotes (verbatim from the PDF text).**
- Intro: "the carbonized papyrus substrate on which the writing appears is radiographically similar to the carbon-based inks predominantly used across the Herculaneum collection."
- Stage 4: "our models are trained to detect localized ink presence only within microscopically small regions; they are not trained on character identities, words, transcriptions, OCR or HTR targets, or lexical labels."
- Discussion: "The question is therefore no longer whether the hidden library can be read non-invasively, but how rapidly and comprehensively its contents can be returned to scholarship."

**Explainer hooks.** Fig. 2 idea: volume V -> surface mesh M -> flattening to (u,v) -> offsets d along the normal = stack of flat slices (draw a roll cross-section, one wrap highlighted, then the stack). Fig. 1 five-stage strip. Pseudo-label loop (predict -> pick tiles -> fine-tune, rounds 1 to 5). Definition of "sheet switch". Voxel/energy table (2.4 um/78 keV/22 cm vs earlier ~9 um/110 keV/1.2 m, from the open-problems page).

## 3. Seales et al. 2016 (Science Advances)
**Citation.** Seales WB, Parker CS, Segal M, Tov E, Shor P, Porath Y. "From damage to discovery via virtual unwrapping: Reading the scroll from En-Gedi." Sci. Adv. 2(9): e1601247, 2016. DOI 10.1126/sciadv.1601247. Read via PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC5031465 (science.org gave 403). Author list from a search result snippet plus PMC page; year/volume per the arXiv reference list.

**What it shows.** A software pipeline (segmentation, flattening, texturing) read a charred, unopenable Hebrew scroll from CT alone. Result: part of Leviticus, the oldest Pentateuchal scroll in Hebrew found outside the Dead Sea Scrolls (per the PMC abstract as summarised).

**Key facts (Materials and Methods / Results).** Bruker SkyScan 1176 micro-CT, 18 um isotropic voxels; final scan = four connected offset segments at 45 kV, 555 uA, 230 ms; 16-bit TIFF slices (NRecon). Segmentation: region growing with a particle chain guided by a structure tensor (surface-normal estimate), gravity, spring forces; ~140 small segmentations merged into seven wrap-level meshes. Texturing: 7-voxel bidirectional line neighbourhood with a Max filter (ink is denser than the skin). Flattening: physics (soft-body) simulation with Bullet Physics. Merging done by hand in Photoshop. Text: two columns on one sheet; 35 lines, 18 preserved, 17 reconstructed; ~33-34 letters per line; matches Masoretic consonantal text so far. Dating: radiocarbon 3rd-4th c. CE; paleographic estimate 1st-2nd c. CE (as reported by the fetch).

**Limitations.** Manual correction of segmentation; manual merging distorts; ink chemistry unknown (no exposed area) - it was inferred "denser than skin", suggesting a metal, unconfirmed; only part transcribed.

**Quotes (as returned; re-check).** Abstract: "allows textual artifacts to be read completely and noninvasively." Methods/Results: "the ink response within the micro-CT scan is denser than other materials". (Note: here the ink was bright in CT because of metal; Herculaneum carbon ink is the hard case.)

**Explainer hooks.** Three-word pipeline: segment, flatten, texture. Contrast the En-Gedi ink (dense, visible) with Herculaneum carbon ink (about the same density as carbonised papyrus).

## 4. ink_9um model card
**Citation.** scrollprize/ink_9um, Hugging Face model card (MIT licence). https://huggingface.co/scrollprize/ink_9um . Code: "villa" repo, branch merge-ink-pipelines; config configs/aligned21_hybrid_3d2d.json (named on the card). Date of card NOT VERIFIED.

**What it is.** Ink-detection models for scroll "surface volumes at ~9 um isotropic resolution".

**Facts (as on the card).** Architecture: a small local 3D stem feeding a 2D U-Net ("hybrid_3d2d"). Training: 128x128 patches sampled every 32 px; each batch of 64 draws fixed counts per scroll (29/22/11/2) from PHerc. 0139, Scroll 1667, PHerc. Paris 4, PHerc. 0814; z window jitters over 17 of 21 slices. Loss: BCE with label smoothing 0.5, so the no-ink output sits near 0.25; display with (p-0.25)/0.5. Training data: public 2.399 um volumes downsampled to ~9.6 um isotropic (segments: 0139 x9, 1667 x6, Paris 4 x8, 0814 x1) plus 5 native 9.362 um segments of PHerc. 0139. Inference: 2.4 um volumes must be pooled first (XY pyramid level 2, 4x z mean-pooling). Checkpoints: two seeds (42, 43), seven checkpoints each, steps 10000-75000; config embedded.
**Not reported.** No metrics (AUC etc.) at all; no hyperparameters beyond the config; PHerc. 1447 not mentioned in what I saw (the reader's w058/w060 AUC protocol is the site's own, not from this card). Stated limits: sensitive to z-layer offset ("adjust the z window or average nearby windows"); "far from optimized". The card as fetched did not mention layer-order reversal: NOT VERIFIED either way; the reader's AUC~0.5 observation is their own result.

**Quote.** (card) models are for "Herculaneum scroll surface volumes at ~9 µm isotropic resolution" (short fragment). Also (paraphrase, not verbatim): checkpoints "behave a bit differently on different segments."

**Hooks.** Draw the 3D-stem -> 2D U-Net diagram with 17 of 21 slices; explain label smoothing 0.5 -> 0.25 floor.

## 5. Vesuvius Challenge pages
- https://scrollprize.org/ : open-science effort to read the scrolls "without unrolling them"; Vesuvius buried the villa and its library "under twenty meters of ash" in 79 AD. Led by Paul Henderson (technical) and Federica Nicolardi (papyrology); founded by Nat Friedman, Daniel Gross, Brent Seales. Described as a "$2M competition" with monthly prizes; 2027 Grand Prize $1,000,000. News items (year not shown): First Letters found in new scroll (Feb 5), $60,000 First Title Prize awarded (May 5).
- https://scrollprize.org/grandprize : 2023 Grand Prize $700,000 awarded to Youssef Nader, Luke Farritor, Julian Schilliger; announced 5 Feb 2024; deadline had been 1 Jan; criteria "4 passages of 140 characters each, with at least 85% of characters recoverable" (560 characters); winning submission had 11 additional columns, "more than 2000 characters total"; scroll PHerc. Paris. 4 (Institut de France); text on pleasure, Epicurean, possibly Philodemus (unconfirmed); ~5% of the scroll read ("roughly 95% remains"). Scanned at Diamond Light Source. (Scan resolution not given on that page.)
- https://scrollprize.org/prizes : 2027 Grand Prize $1M ($800k first team to fully unroll and make readable an eligible scroll; 2nd-4th $100k/$50k/$50k), deadline 25 Jun 2027; 3D Ink Detection Prize $150k (detect ink directly in the 3D volume without segmentation), deadline 10 Jan 2027; First Letters Prizes $50k per scroll up to $200k over four scrolls (10 letters in one 4 cm^2 area), deadline 25 Jun 2027; PHerc. Paris. 4 Title Prize $50k (25 Jun 2027); Progress Prizes monthly, next deadline 31 Dec 2026. Judging: best of month guaranteed $20,000; other awards typically $250-$20,000; favoured: early open release, community use, quantitative improvement on real data, side-by-side comparisons, documentation.
- https://scrollprize.org/2026_open_problems : Open problems: (1) scan quality/resolution (whole scrolls at sub-micron not practical; 8 um -> 2 um voxels = about 64x data; recent scans 2.4 um/22 cm/~78 keV vs earlier ~9 um/1.2 m/~110 keV); (2) diagnosing failed ink recovery ("we do not always know which part of the pipeline is limiting us"); (3) automatic correct surface tracing and label quality ("No method yet traces a complete, correct surface through a scroll automatically"); (4) ink-model generalisation across scrolls (pseudo-labelling worked on 1667 "But it is not guaranteed to work everywhere"); topological accuracy (holes, mergers, sheet switches); slow inference and rollout drift; ink depth ambiguity ("fragment labels are 2D"); separating "no ink" from "no ink recovered yet". Surface volume defined: "A surface-conditioned render, or a surface volume, is a flattened 3D subvolume centered on a segmented sheet surface." Mentions Kaggle Surface Detection (US$200,000 pool, Nov 2025). "17 surface layers" and PHerc. 1447 do NOT appear on this page.

## Timeline (only items seen on opened pages)
- 79 CE: Vesuvius eruption buries the villa and library (https://scrollprize.org/ ; arXiv 2606.29085 Intro "AD 79").
- 18th century: papyri discovered in the Villa of the Papyri (arXiv 2606.29085 Intro).
- 2016: En-Gedi scroll read by virtual unwrapping, 18 um micro-CT (https://pmc.ncbi.nlm.nih.gov/articles/PMC5031465).
- 8 May 2019: Parker et al. show carbon-ink signal in micro-CT with 3D CNN (PLOS ONE link above).
- 2023: Vesuvius Challenge launched; First Letters Prize and Grand Prize (arXiv Intro; scrollprize.org/grandprize). Exact launch date NOT VERIFIED on opened pages.
- 1 Jan 2024: Grand Prize submission deadline; 5 Feb 2024: $700k Grand Prize announced (https://scrollprize.org/grandprize).
- Nov 2025: Kaggle Surface Detection competition, $200k (https://scrollprize.org/2026_open_problems).
- 27 Jun 2026: arXiv v1 of the complete-unwrapping paper; 23 Nov 2026: v2 (https://arxiv.org/abs/2606.29085).
- 10 Jan 2027, 25 Jun 2027: prize deadlines (https://scrollprize.org/prizes).

## Gaps / caveats for the site
- PLOS ONE: network input size and layer counts not seen; no quantitative metric seen.
- arXiv Supplementary Tables 1-6 (architecture details, hyperparameters) not read; PHerc. 1667 text count in characters not given (only cm^2 and columns).
- Scroll count claims ("659/388/179") are the authors' estimate citing refs [13,14].
- The reader's "reverse layer order or AUC ~0.5" is not supported or contradicted by any page I read; label it as the reader's own finding.
