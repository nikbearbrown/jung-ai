# Consistency as a Second Axis for Jung AI

Research notes on measuring brand consistency in text and images, and on "does this sound like Apple?" comparison. 30 November 2026.

> Added to the repo as supplied by Nik Bear Brown. The citations and product claims in these notes
> have not been re-checked here. The decisions in Part 6 are open.

## The core problem

Jung AI answers one question today: which of 12 archetypes does this copy express? The new direction adds two more. Does this copy sound like the rest of *our* copy? Does it sound like *Apple's*, or Microsoft's? These look like extensions of the archetype classifier. They are a different measurement problem, and the difference changes how you build it.

Archetype classification compares a piece against an external, interpretive taxonomy. Consistency compares a piece against an empirical reference set: the brand's own published work, or another brand's. The first needs a theory of what Hero copy looks like. The second needs only examples. That makes consistency the more defensible measurement, and it suggests a reorganization (Part 6): one engine that measures similarity to reference sets, where the brand's own corpus, Apple's corpus, and each archetype's exemplar set are three kinds of reference set.

Three things to push on before building.

**Consistency is not an open gap.** Markup AI runs agents that scan, score and rewrite content against uploaded brand guidelines. Siteimprove sells a Brand Consistency product that checks tone of voice, typography and color against a style guide. Rainbrand, covered in the trade press in November 2026, reviews copy, images, slides and pages against brand rules (logo placement, color, typography, voice) and plugs into Claude, ChatGPT and Cursor over MCP. There is even a Drupal module that scores every page from -1 to +1 against written guidelines. Nearly all of these score against *written guidelines*, usually with an LLM judge. If Jung AI adds "consistency" framed that way, it enters a crowded category, and the README's competitive line ("none of them tells a brand team who their copy sounds like") stops covering the new feature.

The open position is **corpus-grounded** consistency: measure a draft against what the brand has actually published, not against what its style guide says it should sound like. Guidelines record intent; the corpus records behavior. Jung AI's existing "intended archetype vs detected archetype" comparison already has that intent-versus-behavior shape, which is a reason to think this is the right extension.

**"Sounds like Apple" is authorship attribution**, a field with decades of method and one well-documented trap: topic leakage. A fintech startup's product page will score close to Apple's Apple Card page because both are about money and phones, not because the voices match. Most off-the-shelf embeddings encode topic first. Part 1 is about getting around that.

**A score means nothing without a baseline.** "Your copy is 0.78 similar to Apple" is uninterpretable until you know that generic SaaS copy scores 0.74 against Apple. Every comparison needs a background population.

## Three levels of consistency

| Level | Question | Reference set | Method family | In Jung AI now? |
|---|---|---|---|---|
| Within a piece | Does this piece hold one voice? | The piece itself | Spread of archetype scores | Yes: Single / Mixed / Confused |
| Within a brand | Does this sound like our other pieces? | The brand's own corpus, by channel and time window | One-class typicality | No |
| Between brands | Does this sound like Apple or Microsoft? | Other brands' corpora plus a background corpus | Open-set attribution | No |

The first row matters for the product story: the Confused label is already a consistency measurement. The new features extend something Jung AI does, rather than bolting on something it doesn't.

## Part 1. Separating style from topic in text

### The problem

General-purpose sentence embeddings (OpenAI, Cohere, sentence-transformers) are trained so that texts with the same meaning land close together. For voice, that is backwards. The Style Text Embedding Benchmark (STEB, EMNLP 2026) evaluated 40 models across 96 datasets and found that semantic embeddings consistently fail on stylistic tasks, and that no single style embedding wins everywhere. Practical upshot: if a consistency score is built on a general embedding, it will measure topic consistency and report it as voice.

### Three families of style representation

**Interpretable features.** Classic stylometry rests on function words (the, of, and, we, you, but): frequent, largely topic-independent, and hard to control consciously. Burrows' Delta (2002) remains a strong baseline. For brand copy, add features that carry voice: sentence-length mean and variance, contraction rate, question and exclamation rate, readability, the we/you ratio (whether the copy is about the company or the reader), and what Delin (2007) calls chains of reference, meaning how a brand names itself (full name, "we," "our network"). Roy et al. (2021) built their brand-personality classifiers on LIWC plus contractions, collocations, chains of reference and readability. The advantage for Jung AI is that every number explains itself in the interface ("your draft uses 'we' three times as often as your published copy"), which fits the README's commitment to show evidence.

**Style embeddings.** Models trained so that same-author texts cluster while topic is controlled. Wegmann, Schraagen and Nguyen (2022) added content control to authorship-verification training and found that controlling by conversation isolated style better than controlling by domain or not at all. LUAR (Rivera-Soto et al., 2021) is widely used and has open checkpoints, but it was trained on Reddit, and the paper's own cross-domain study found transfer between domains uneven. Marketing copy is a long way from Reddit comments. Treat these models as candidates to validate on brand copy (Part 5), not as answers.

**LLM judges.** Good for explanation, weak as the measurement itself. Abbas (2025) benchmarked fixed style embeddings against a GPT-4o judge on attribution and found neither dominated: the judge did better on fiction and academic prose, embeddings did better on spoken and scripted dialogue. The README already lists run-to-run variability as a risk. For a score a team tracks week to week, a deterministic measurement is a requirement, not a nicety.

### Recommendation

Make the measurement an interpretable feature vector plus one style embedding, both deterministic. Use the LLM only to explain the largest deviations in plain language and point at phrases. This also keeps the product model-neutral, as the README intends: the measurement doesn't change when the LLM does.

```python
import re
import numpy as np

FUNCTION_WORDS = [
    "the", "a", "of", "and", "to", "in", "it", "is", "that", "for",
    "with", "not", "but", "just", "can", "will", "we", "our", "you", "your",
]

def style_features(text: str) -> np.ndarray:
    words = re.findall(r"[a-z']+", text.lower())
    n = max(len(words), 1)
    sents = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    lens = [len(s.split()) for s in sents] or [0]
    fw = [words.count(w) / n for w in FUNCTION_WORDS]
    return np.array(fw + [
        np.mean(lens),
        np.std(lens),
        sum("'" in w for w in words) / n,               # contraction rate
        (words.count("we") + words.count("our")) / n,   # company-centered
        (words.count("you") + words.count("your")) / n, # reader-centered
        text.count("!") / max(len(sents), 1),
        text.count("?") / max(len(sents), 1),
    ])

def burrows_delta(doc_vec, brand_matrix, background_matrix):
    """Lower = closer. z-scores come from the BACKGROUND corpus, so the
    background defines what counts as unusual. Use category copy (all
    tech brands), not general English."""
    mu = background_matrix.mean(axis=0)
    sd = background_matrix.std(axis=0) + 1e-9
    z_doc = (doc_vec - mu) / sd
    z_brand = ((brand_matrix - mu) / sd).mean(axis=0)
    return float(np.mean(np.abs(z_doc - z_brand)))
```

## Part 2. Within-brand consistency

### What the reference set should be

Roy et al. (ACM Transactions on the Web, 2021) is the closest prior work to this feature, and its design is worth borrowing. They crawled about 300,000 pages from 643 Fortune 1000 websites, split them into static pages (about, mission, history) and dynamic pages (news, blog, press), treated the static pages as the brand's target personality, and measured each dynamic page against it. Four findings bear directly on Jung AI. Static pages agreed closely with each other; dynamic pages mostly did not. Promotional posts were pulled toward the "competence" trait regardless of brand, and removing them raised consistency scores, which is a genre effect masquerading as inconsistency. Brand extensions and heavy partner mentions lowered consistency, and media companies were the least consistent sector. Top-ranked companies were more consistent early on, but the advantage faded after about 18 months, and the score alone can't tell drift from deliberate repositioning.

Borrow the design: a **canon** (about page, mission statement, or pieces the user picks) is the target, and everything else is measured against it. Letting the user choose the canon turns "what is our voice?" into an explicit decision, which is half the value.

### Report typicality, not a 0–100 number

Split conformal prediction fits this well. Hold out part of the brand's corpus, measure each held-out piece's distance from the rest, and place the new draft in that distribution. The output is a calibrated statement ("this draft is less typical than 96% of your published copy") with no arbitrary threshold and a distribution-free guarantee, provided the corpus pieces are exchangeable (which is exactly why the channel and time conditioning below matters).

```python
def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))

def typicality_pvalue(new_vec, brand_vecs, calib_frac=0.5, seed=0):
    """Split-conformal p-value. Small p = atypical for this brand.
    p = 0.04 reads as: less typical than ~96% of held-out brand pieces."""
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(brand_vecs))
    k = int(len(idx) * calib_frac)
    calib, fit = brand_vecs[idx[:k]], brand_vecs[idx[k:]]
    centroid = fit.mean(axis=0)
    nonconformity = lambda v: 1 - cos(v, centroid)
    calib_scores = np.array([nonconformity(v) for v in calib])
    s = nonconformity(new_vec)
    return (1 + np.sum(calib_scores >= s)) / (len(calib_scores) + 1)
```

The resolution limit is the useful part. With *n* calibration pieces, the smallest possible p-value is 1/(*n*+1). Ten calibration pieces can never support anything stronger than "less typical than 91%." That is a hard constraint for personal brands, where the whole corpus may be a LinkedIn headline, an About section, a résumé summary and a portfolio bio. For people, the useful version is probably cross-platform consistency (does the LinkedIn About sound like the portfolio bio?) rather than typicality against a corpus they don't have. Set a minimum corpus size and show it in the interface rather than hiding it.

### Condition on channel and time

Voice is supposed to stay constant; tone is supposed to shift with context. Nielsen Norman Group's four tone dimensions (funny–serious, formal–casual, respectful–irreverent, enthusiastic–matter-of-fact) are a practical vocabulary for this. A support email isn't meant to read like a launch ad. Measure consistency within channel strata (ads against ads, email against email), or regress channel out of the features first. Otherwise every support email gets flagged as off-brand and users stop trusting the score in a week.

For time, use rolling windows and separate drift (a slow trend in the centroid) from a break (a sudden jump). A break may be a rebrand, which the user should be able to mark so the canon resets. Roy et al.'s 18-month finding is a warning that "inconsistent with 2023" can simply mean "repositioned in 2024."

## Part 3. Does it sound like Apple?

### Open-set comparison, with a background

Closed-set attribution (pick the nearest of Apple, Microsoft, Google) always returns an answer, including for copy that sounds like none of them. Stylometry has documented this failure (Stolerman et al., 2014). Two fixes. First, a background population: a large corpus of generic category copy, so similarity to Apple is reported relative to how ordinary tech copy scores against Apple. Second, "none of these" as a legitimate result when no brand stands out from the background.

```python
def sounds_like(new_vec, brand_sets, background_vecs, threshold=2.0):
    """Returns z-scores: how far above generic category copy this piece
    sits on similarity to each brand. Near 0 = sounds like generic copy."""
    out = {}
    for name, vecs in brand_sets.items():
        c = vecs.mean(axis=0)
        bg = np.array([cos(v, c) for v in background_vecs])
        out[name] = (cos(new_vec, c) - bg.mean()) / (bg.std() + 1e-9)
    leaders = {k: v for k, v in out.items() if v >= threshold}
    return out, (max(leaders, key=leaders.get) if leaders else "none")
```

### Match genre before comparing

Compare launch copy with launch copy and about pages with about pages. Genre carries style, as Roy et al.'s promotional-post finding shows. Without genre matching, "sounds like Apple" partly means "is also a product page."

### Which Apple?

"Think Different" (1997) and 2026 iPhone copy are different voices. Reference sets need date windows, defaulting to the last two or three years, with the option to pick an era. That is also a feature in its own right: "you sound like 2010-era Apple" is a more useful and more honest result than "you sound like Apple."

### Where the reference data comes from

Roy et al. released their crawl on Zenodo (2017 crawl, 643 companies, with Microsoft alone contributing thousands of dynamic pages). It is a good research starting point, but it is dated and website-only. Building your own reference corpora means collecting brands' published copy, which raises site-terms and copyright questions. One mitigation worth asking counsel about is storing only derived features and embeddings, not the text. I'm not a lawyer; this belongs on the list for the attorney already doing name clearance, alongside naming third-party brands on result screens. The patent landscape belongs on that list too: Adobe holds a US patent (11,074,595, granted 2021) on predicting brand personality from text and suggesting edits to shift it, which is close to a score-and-suggest feature.

### Dual use

A score that tells you how close you are to Apple's voice is also a gradient for imitating Apple. Brennan, Afroz and Greenstadt (2012) showed people can imitate another author well enough to defeat attribution, and LLMs make imitation nearly free. The same engine pointed the other way is brand-impersonation detection ("is this email really from us?"), which is a real defensive market. Decide which way the feature faces. A defensible line: cross-brand comparison is diagnostic ("your copy drifted toward Microsoft's register"), not an optimization target, and there is no "rewrite this to score higher on Apple" button.

Scope "sounds like" to organizational brands for v2. For personal brands, "you sound like [named executive]" compares a user's writing to a real individual's, which collides with the README's rule that results describe the writing, not the person.

## Part 4. Images

### The same problem, worse

CLIP and DINOv2 embeddings are semantic: two photos of laptops will match regardless of lighting, palette or treatment. Contrastive Style Descriptors (CSD; Somepalli et al., ECCV 2024) is the closest image analogue to the text style embeddings. It is trained with style-preserving augmentations and a multi-label contrastive objective to be invariant to content. The authors' rough thresholds for single-image similarity (below about 0.5 suggests a style is absent, above about 0.8 strongly suggests it is present) were set on fine-art painters. Brand photography differs far more subtly, so recalibrate on brand images before trusting any cut point.

### Decompose instead of producing one score

Brand guides specify visual identity as separate decisions, so measure them separately. This also lines up with Phase 3 of the roadmap.

| Layer | What to measure | Method |
|---|---|---|
| Palette | Distance of dominant colors from the brand palette | k-means in CIELAB, CIEDE2000 distance |
| Typography | Typefaces and weights in the image | Font recognition, or OCR plus a classifier |
| Photographic treatment | Contrast, saturation, warmth, grain, depth of field | Image statistics |
| Composition | Whitespace ratio, subject placement, visual density | Saliency maps, layout statistics |
| Subject matter | What is depicted | CLIP, reported on its own |
| Overall style | Holistic look | CSD embedding with the same conformal typicality as text |

The subject-matter row is the image version of topic leakage. Keep it as a separately reported layer so it can't pass itself off as style.

```python
from skimage.color import rgb2lab, deltaE_ciede2000
from sklearn.cluster import KMeans

def hex_to_rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]

def palette_distance(img_rgb, brand_hex, k=5, sample=20000, seed=0):
    """Pixel-weighted mean CIEDE2000 distance from each dominant color to
    its nearest brand color. Roughly: under ~2 is hard to see, over ~10
    reads as a different color. img_rgb: HxWx3 uint8 array."""
    lab = rgb2lab(img_rgb / 255.0).reshape(-1, 3)
    rng = np.random.default_rng(seed)
    lab = lab[rng.choice(len(lab), min(sample, len(lab)), replace=False)]
    km = KMeans(n_clusters=k, n_init=4, random_state=seed).fit(lab)
    weights = np.bincount(km.labels_, minlength=k) / len(lab)
    brand_lab = rgb2lab(np.array([[hex_to_rgb(h) for h in brand_hex]]) / 255.0)[0]
    nearest = np.array([
        min(deltaE_ciede2000(c, b) for b in brand_lab)
        for c in km.cluster_centers_
    ])
    return float((weights * nearest).sum())
```

### Perception, not only similarity

Liu, Dzyabura and Mizik (Marketing Science, 2020) built BrandImageNet, which maps images to perceptual brand attributes such as glamorous or rugged. Across 56 apparel and beverage brands, its scores tracked a national brand-perception survey, and it showed that consumers and firms portray the same brands differently on Instagram. That is an archetype-adjacent route for images: train attribute classifiers, then project onto archetypes. Wu et al. (CHI 2019) modeled perceived brand personality from mobile app interfaces using color, organization and texture features, which is directly relevant to Phase 3.

Cross-modal consistency is the payoff. Score the copy and the image against the same archetype anchors (Part 6) and compare the profiles. "Rebel copy over Caregiver photography" is a concrete, explainable finding that no guideline checker produces.

## Part 5. Validation

### Humans set the ceiling

Roy et al. crowdsourced labels for Aaker's five brand-personality traits, the best-validated brand personality model there is, and got roughly two-thirds average agreement even under a lenient within-one-point rule. Archetypes stand on weaker ground. A University of Zagreb thesis found the 12 archetypes do not behave as unidimensional constructs, and Spangenberg's 2021 University of Washington dissertation proposed regrouping the twelve into four clusters based on consumer perceptions. A classifier cannot be validated beyond the agreement of the people labeling it.

That gives a testable hypothesis worth running early: **people agree more on "same brand or not?" than on "which archetype?"** If that holds, consistency is the more measurable half of the product, and the archetype layer should be presented as interpretation built on top of it. It is a small study.

### Methods

Triplet judgments, in the style of the STEL framework: show A, B and C and ask which of B or C sounds more like A. Forced choice matches the structure of a similarity metric and is more reliable than Likert ratings. Report Krippendorff's alpha.

A held-out self-test needs no human labels. Hold out some of a brand's pieces, mix in other brands' pieces of the same genre, and check that the score ranks the brand's own pieces as typical. Report AUC per channel and per genre.

A topic-swap test catches leakage. Take pairs of different brands writing about the same topic (two companies' launch posts in the same product category). If the score says they match, it is measuring topic.

Avoid using LLM rewrites ("rewrite this in Apple's voice") as positives. That tests whether you can detect an LLM's impression of Apple.

### Targets the README still needs

The open list in the README maps onto this directly. Agreement with expert strategists should be stated relative to human-human agreement, not as an absolute. Run-to-run consistency is 100% by construction for a deterministic engine, though LLM explanations will still vary. Minimum corpus size comes from the conformal resolution limit. The character limit question becomes a minimum-length question: short copy produces wide uncertainty, and conformal scoring shows that rather than hiding it.

## Part 6. What this suggests for the build

### One engine, three kinds of reference set

| Reference set | Built from | Answers |
|---|---|---|
| Brand canon | The user's own published copy | Is this on-voice for us? |
| Peer brands | Public copy of named brands, time-windowed | Who does this sound like? |
| Archetype anchors | Curated exemplars for each archetype | Which archetype? |

Archetype scoring then becomes typicality against 12 anchor sets, the same machinery as "sounds like Apple." Three consequences follow.

Archetype results become deterministic and auditable. You can show the exemplars a draft sits nearest to, which is stronger evidence than an LLM's list of signal phrases.

The anchor sets become where expert disagreement lives. `docs/existing-material.md` already records where brand mappings disagree. If two sources file the same brand under different archetypes, overlapping anchors produce a Mixed result, which is the honest output.

The README's line "the scoring prompt and the reference data are the product" becomes "the reference corpora are the product." That is a better position: a prompt can be copied in an afternoon, while curated, validated, time-windowed corpora cannot.

This fits the v1 prototype without a rebuild. The n8n workflow can call an embedding model and a small Python scoring service, and the language model stays in the loop for explanation.

### Decisions to make

1. Is consistency a feature of Jung AI, or the core, with archetypes as the interpretive layer on top?
2. Corpus-grounded or guideline-grounded? Commit to corpus, and update the competitive analysis to say so.
3. What minimum corpus size is required before typicality is shown?
4. What channel taxonomy does the product stratify by?
5. Which side of dual use does cross-brand comparison face: diagnosis or imitation?
6. How are reference corpora sourced, and what does counsel say about storing text versus derived features?

## Further reading

**Brand consistency and brand personality from text**

- Roy, Sural, Chhaya, Natarajan, Ganguly (2021). An Integrated Approach for Improving Brand Consistency of Web Content. *ACM Transactions on the Web* 15(2). https://arxiv.org/abs/2011.09754 · Data: https://zenodo.org/record/3565079 · Code: https://github.com/roysoumya/brand-consistency-framework
- Xu et al. (2016). Predicting Perceived Brand Personality with Social Media. ICWSM.
- Pamuksuz, Yun, Humphreys (2021). A Brand-New Look at You: Predicting Brand Personality in Social Media Networks with Machine Learning. *Journal of Interactive Marketing* 56. https://experts.illinois.edu/en/publications/a-brand-new-look-at-you-predicting-brand-personality-in-social-me/
- Delin (2007). Brand Tone of Voice. *Journal of Applied Linguistics* 2(1).
- Aaker (1997). Dimensions of Brand Personality. *Journal of Marketing Research* 34(3).
- US Patent 11,074,595, Predicting brand personality using textual content (Adobe, 2021). https://uspto.report/patent/grant/11074595

**Style representation and authorship**

- Burrows (2002). 'Delta': A Measure of Stylistic Difference and a Guide to Likely Authorship. *Literary and Linguistic Computing* 17(3).
- Wegmann, Schraagen, Nguyen (2022). Same Author or Just Same Topic? Towards Content-Independent Style Representations. RepL4NLP. https://aclanthology.org/2022.repl4nlp-1.26
- Rivera-Soto et al. (2021). Learning Universal Authorship Representations. EMNLP. https://aclanthology.org/2021.emnlp-main.70 · Code: https://github.com/LLNL/LUAR
- Style Text Embedding Benchmark (STEB) (2026). EMNLP. https://aclanthology.org/2026.emnlp-main.572.pdf
- Abbas (2025). Attribution Quality in AI-Generated Content: Benchmarking Style Embeddings and LLM Judges. ICDM Workshops. https://arxiv.org/abs/2510.13898
- Stolerman, Overdorf, Afroz, Greenstadt (2014). Breaking the Closed-World Assumption in Stylometric Authorship Attribution. IFIP Digital Forensics.
- Brennan, Afroz, Greenstadt (2012). Adversarial Stylometry. *ACM Transactions on Information and System Security* 15(3).

**Images**

- Somepalli et al. (2024). Measuring Style Similarity in Diffusion Models (CSD). ECCV. https://arxiv.org/abs/2404.01292 · Project: https://somepago.github.io/csd.html
- Liu, Dzyabura, Mizik (2020). Visual Listening In: Extracting Brand Image Portrayed on Social Media. *Marketing Science*. https://doi.org/10.1287/mksc.2020.1226
- Wu, Kim, Li, Ma (2019). Understanding and Modeling User-Perceived Brand Personality from Mobile Application UIs. CHI.
- Sharma, Wu, Dalal (2005). The CIEDE2000 Color-Difference Formula. *Color Research & Application* 30(1).

**Calibration and validity**

- Angelopoulos, Bates (2021). A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification. https://arxiv.org/abs/2107.07511
- Spangenberg (2021). Brand Archetypes. PhD dissertation, University of Washington. https://digital.lib.washington.edu/researchworks/items/c15713ba-a19c-4da6-9ca8-2758d42560e1
- Relationship between the Five Factor Model Personality Traits, Dark Tetrad and Brand Archetype Preferences. Thesis, University of Zagreb, Faculty of Croatian Studies. https://repozitorij.hrstud.unizg.hr/islandora/object/hrstud:2841
- Moran (2016). The Four Dimensions of Tone of Voice. Nielsen Norman Group.

**Commercial landscape (guideline-grounded checkers)**

- Markup AI: https://sacra.com/c/markup-ai
- Siteimprove Brand Consistency: https://siteimprove.com/platform/content-strategy/brand-compliance-software/
- Rainbrand (Nov 2026): https://dynamicbusiness.com/ai-tools/rainbrand-brand-management-for-ai-workflows.html
- DXPR AI Brand Voice (Drupal): https://drupal.org/project/analyze_ai_brand_voice
