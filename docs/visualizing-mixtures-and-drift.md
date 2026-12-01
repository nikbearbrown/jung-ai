# Visualizing Brand Archetype Mixtures and Their Drift Over Time

> Added to the repo as supplied by Nik Bear Brown on 30 November 2026. The citations in these notes
> have not been re-checked here. Where it differs from what is built in
> [`../research/blend-visualizations/`](../research/blend-visualizations/), the differences are
> listed in that folder's `how-this-compares.md`.

## The core problem

This request bundles two problems that most archetype graphics blur together.

The first is **measurement**: what does it mean for a body of text to be "20% Hero, 80% Sage," and how do you get that number out of prose? The second is **display**: once you have a 12-part composition per brand per period, how do you show the blend, the brand's position relative to competitors, and how the blend drifts?

None of the 14 reference images is a data visualization. They are taxonomy diagrams decorated with logos. Every brand gets exactly one archetype at 100%. Not one of them encodes a mixture, so there is no convention to inherit for the thing you actually want. Worse, the convention you would inherit (the wheel and its quadrants) is inconsistent across the images, and that inconsistency becomes a real problem the moment angle starts carrying data.

Three properties of the data drive every design decision below.

1. **It is compositional.** Shares sum to 1. One archetype cannot rise without others falling, which produces spurious negative correlations and makes a statement like "Hero declined" ambiguous: it may only mean Jester rose.
2. **The categories claim a circular structure.** Mark and Pearson's model arranges four motivational quadrants on two bipolar axes: Stability/Control versus Risk/Mastery, and Belonging/Enjoyment versus Independence/Fulfillment. If that structure is real, angle can carry meaning and radial charts earn their place. If it is not, radial charts present an arbitrary ordering as if it were geometry.
3. **It is text-derived.** Every share is an estimate with sampling error, model error, and a dependence on chunk size, document genre, and the scoring method's free parameters.

---

## Part 1 — Fix the wheel before drawing anything

### 1.1 The reference images disagree on the geometry

By my read of the images:

| Images | Ordering around the circle | Opposition structure |
|---|---|---|
| 5, 8, 10, 11, 12, 13 | Innocent → Sage → Explorer → Outlaw → Magician → Hero → Lover → Jester → Everyman → Caregiver → Ruler → Creator → (Innocent) | Stability opposite Mastery; Belonging opposite Independence (matches Mark and Pearson) |
| 4 | Same cycle, different labels (Rebel for Outlaw) | Same cycle |
| 6, 9 | Same quadrant memberships, different arrangement | Stability sits opposite the Independence/Discovery quadrant, not opposite Mastery |
| 3 | Different quadrant membership | Innocent is grouped with Ruler and Caregiver under "Protection"; Creator is grouped with Sage under "Evolution" |
| 2 | No quadrant logic I can identify | None |
| 1 | Renamed set (Luminary, Monarch, Nurturer, Warrior, Maverick, Passionate, Communitarian) | No wheel |

The academic literature adds more variants: a Thai-context scale with 15 archetypes, and Merlo and Eisingerich's work at Imperial using Patriarch, Engineer, Shaman, Athlete, and Visionary.

**Why this matters for visualization.** In a radar chart, polygon shape and area depend on axis order. In a rose, adjacency implies similarity. In the compass view (Part 3.7), the centroid is meaningful only if opposite angles mean opposite motivations. An unexamined ordering silently becomes a claim about the data.

**Default recommendation:** use the majority cycle from the first row. It is the only arrangement in the set that preserves Mark and Pearson's oppositions, so it is the only one in which a centroid has an interpretation. Document it, put it in a config file, and use it in every view.

### 1.2 Then test the wheel against your data

The wheel is a circumplex hypothesis, structurally similar to Schwartz's circumplex of basic human values. The difference is that Schwartz's model has decades of cross-cultural testing behind it and the archetype wheel mostly does not. Spangenberg's 2021 University of Washington dissertation examined Mark and Pearson's model against consumer perceptions and proposed regrouping the twelve archetypes into four different clusters.

Test procedure:

1. Score a corpus (Part 2) to get archetype shares per chunk, then aggregate to brand level.
2. Compute a 12 × 12 association matrix on log-ratio-transformed shares. Raw shares have closure-induced negative correlation baked in. Proportionality (Lovell et al., 2015) is a better association measure for relative data than correlation of CLR values; CLR correlation is acceptable for a first pass.
3. Embed the 12 archetypes in 2D with MDS. A circumplex shows up as points arranged roughly on a circle in the hypothesized order.
4. Run a formal randomization test of the hypothesized order relations (Hubert and Arabie, 1987; implemented as RANDALL by Tracey, 1997).
5. If the test fails, derive the ordering empirically: each archetype's angle is its position around the origin in the 2D embedding. The wheel becomes learned rather than decreed.

```python
import numpy as np
from sklearn.manifold import MDS

def clr(P, eps=1e-4):
    """Centered log-ratio transform. Additive eps is crude; multiplicative replacement is better."""
    P = P + eps
    P = P / P.sum(axis=1, keepdims=True)
    L = np.log(P)
    return L - L.mean(axis=1, keepdims=True)

# Q: (n_brands, 12) archetype shares, NONE removed and renormalized
C = np.corrcoef(clr(Q).T)                 # 12 x 12
D = 1 - C
xy = MDS(n_components=2, dissimilarity="precomputed", random_state=0).fit_transform(D)
empirical_angle = np.degrees(np.arctan2(xy[:, 1], xy[:, 0])) % 360
empirical_order = [ARCHETYPES[i] for i in np.argsort(empirical_angle)]
```

**A trap to check for.** If shares come from embedding similarity to prototype sentences, archetypes whose prototypes are close in embedding space will co-activate on every chunk. The circumplex you recover may be the embedding model's geometry of your prototype sentences rather than anything about brands. Compute the prototype-to-prototype similarity matrix and compare. If the empirical structure matches it, you have learned about your prompts, not your brands. Run the test at brand level across many brands, and repeat it on human-coded data.

**Design implication:** make the category set, names, order, and angles a config object. Nothing downstream should hardcode twelve.

---

## Part 2 — The measurement contract

Do not visualize anything until you can state what one percentage point means.

### 2.1 Unit of analysis and output

Score chunks (sentences, paragraphs, or windows of roughly 100–200 tokens). Each chunk produces a **13-part distribution: the 12 archetypes plus NONE**.

Chunk size changes the answer. Sentence-level scoring produces spiky distributions; document-level scoring produces blends. "This brand is 40% Hero" can mean 40% of its sentences are strongly Hero, or every paragraph is mildly Hero. Pick one and state it on the chart.

### 2.2 Why NONE is non-negotiable

A softmax over 12 archetypes forces allocation. A returns policy or a spec sheet will come out as some confident-looking mixture. Adding NONE gives you two separate quantities:

```
archetypality  a = 1 - p_NONE                  (how archetypal is this text at all)
composition    q_k = p_k / a,  k = 1..12        (what the archetypal part is made of)
```

These answer different questions and must be displayed separately. A brand's composition can stay perfectly stable while its archetypality halves because the copy went generic. A 100% chart cannot show that.

### 2.3 Scoring methods compared

| Method | What it produces | Main failure mode |
|---|---|---|
| Lexicon (LIWC-style word lists per archetype) | Counts, transparent and auditable | Brittle; misses paraphrase, irony, context |
| Embedding similarity to prototypes, then softmax | Continuous distribution | The percentages depend on the softmax temperature; prototype wording dominates |
| Zero-shot NLI, multi-label | Independent probabilities per label | Not a composition; renormalizing independent probabilities is ad hoc |
| LLM constant-sum allocation | A composition directly, with evidence spans | Run-to-run variance, round-number anchoring, position bias from label order |
| Supervised classifier on human-coded chunks | Best validity | Cost of labeling |

### 2.4 Temperature is a hidden design decision

With embedding similarity, the same similarity scores yield a near-one-hot distribution at a low temperature and a near-uniform one at a high temperature. The "mixture" is a function of a free parameter. That is unacceptable for a chart whose entire point is the mixture.

Fix it by calibrating temperature against human-coded chunks (temperature scaling, Guo et al., 2017), or by reporting results across a range of temperatures and showing that conclusions survive.

```python
import numpy as np
from scipy.optimize import minimize_scalar
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")   # illustrative; use a stronger model

# Several exemplar sentences per category beat a single definition.
# Keep NONE as the LAST key: downstream code assumes it is the last column.
EXEMPLARS = {
    "Innocent": [...], "Sage": [...], "Explorer": [...],
    "Outlaw": [...], "Magician": [...], "Hero": [...],
    "Lover": [...], "Jester": [...], "Everyman": [...],
    "Caregiver": [...], "Ruler": [...], "Creator": [...],
    "NONE": ["Free shipping on orders over $50.", "See our privacy policy for details."],
}
LABELS = list(EXEMPLARS)
PROTOS = np.stack([model.encode(EXEMPLARS[k], normalize_embeddings=True).mean(axis=0) for k in LABELS])
PROTOS /= np.linalg.norm(PROTOS, axis=1, keepdims=True)

def similarities(chunks):
    E = model.encode(chunks, normalize_embeddings=True)
    return E @ PROTOS.T                                  # (n_chunks, 13)

def softmax(sims, tau):
    z = sims / tau
    z -= z.max(axis=1, keepdims=True)
    P = np.exp(z)
    return P / P.sum(axis=1, keepdims=True)

def fit_tau(sims_labeled, y_idx):
    """Temperature scaling against human labels (hard labels shown; use soft cross-entropy
    if coders give constant-sum allocations)."""
    def nll(log_tau):
        z = sims_labeled / np.exp(log_tau)
        z -= z.max(axis=1, keepdims=True)
        logp = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
        return -logp[np.arange(len(y_idx)), y_idx].mean()
    return float(np.exp(minimize_scalar(nll, bounds=(-6, 1), method="bounded").x))
```

### 2.5 LLM constant-sum coding prompt

Implementation notes: shuffle the archetype order in the prompt on every call to cancel position bias; run each chunk at least five times and keep the mean and the standard deviation; treat chunks with high run-to-run variance as unreliable rather than averaging them away. The evidence spans feed the drill-down view in Part 4.7.

```text
You are coding marketing text for brand archetypes.

Categories: Innocent, Sage, Explorer, Outlaw, Magician, Hero, Lover, Jester, Everyman, Caregiver, Ruler, Creator, NONE.

NONE means the passage is functional or informational and expresses no archetypal identity: pricing, shipping, legal text, specifications, navigation, contact details.

Allocate exactly 100 points across the 13 categories to reflect how strongly the passage expresses each one. Allocate points only where the text supports them. Do not spread points to look balanced. Give NONE a high allocation whenever the passage is functional.

For every category that receives 10 or more points, quote the shortest span from the passage (under 15 words) that justifies it.

Return only JSON with no preamble and no code fences:
{"allocations": {"Innocent": 0, "Sage": 0, "Explorer": 0, "Outlaw": 0, "Magician": 0, "Hero": 0, "Lover": 0, "Jester": 0, "Everyman": 0, "Caregiver": 0, "Ruler": 0, "Creator": 0, "NONE": 0}, "evidence": {"<category>": "<span>"}}

Passage:
"""
{chunk}
"""
```

### 2.6 Aggregating chunks to a brand-period

Use the length-weighted arithmetic mean of chunk distributions for display. It answers the interpretable question, "what fraction of the text mass is Hero?" Use log-ratio methods for statistical trend tests.

Chunks within a document are correlated, so bootstrap by document, not by chunk. Report document and chunk counts with every estimate, and grey out periods below a minimum count.

```python
def period_composition(P, doc_ids, weights, n_boot=1000, seed=0):
    """P: (n_chunks, 13) with NONE as the last column.
    Returns archetypality and 12-part composition with 95% cluster-bootstrap intervals."""
    rng = np.random.default_rng(seed)
    docs = np.unique(doc_ids)
    idx_by_doc = {d: np.where(doc_ids == d)[0] for d in docs}

    def summarize(idx):
        w = weights[idx][:, None]
        mean = (P[idx] * w).sum(axis=0) / w.sum()
        a = 1.0 - mean[-1]
        return a, mean[:-1] / a

    a_hat, q_hat = summarize(np.arange(len(P)))
    boots = []
    for _ in range(n_boot):
        sample = rng.choice(docs, size=len(docs), replace=True)
        idx = np.concatenate([idx_by_doc[d] for d in sample])
        a, q = summarize(idx)
        boots.append(np.r_[a, q])
    B = np.array(boots)
    lo, hi = np.percentile(B, [2.5, 97.5], axis=0)
    return {
        "archetypality": (a_hat, lo[0], hi[0]),
        "composition": q_hat, "q_lo": lo[1:], "q_hi": hi[1:],
        "n_docs": len(docs), "n_chunks": len(P),
    }
```

### 2.7 Validate before you visualize

1. Have at least two people code a few hundred chunks. Compute Krippendorff's alpha among the humans first. If humans cannot agree, no model can be right, and the chart is decoration.
2. Compare model output against the human codes.
3. Check known groups: a brand everyone agrees is Outlaw-heavy should score that way.
4. Check convergence: two different scoring methods should broadly agree.

**Genre confound.** Compare like with like. Any company's annual report will look Ruler and Sage; any company's social posts will look more Jester. An apparent archetype shift over time may be a shift in which document types you sampled.

---

## Part 3 — Showing a mixture at a single point in time

Cleveland and McGill's graphical perception ranking applies directly: position on a common scale is read most accurately, followed by length, then angle, then area, then color. Radial charts trade accuracy for memorability and for circular semantics. Use them where the circle means something, and pair them with a non-radial view for anyone who needs to read actual values.

### 3.1 100% stacked bar in canonical order (the workhorse)

One horizontal bar per brand, segmented in wheel order, colored by quadrant hue family (Part 3.8). Stacking many brands gives a direct comparison. It is boring and accurate. Every radial view you build should be checked against this one.

### 3.2 Waffle chart (for "20/80" communication)

A 10 × 10 grid of squares. People count squares well, and the format makes "two parts Sage, eight parts Hero" immediately legible to non-technical audiences. It works for two to four parts and becomes noise beyond that.

### 3.3 Ternary plot (exactly three archetypes: "thirds")

Barycentric coordinates in a triangle. Each corner is a pure archetype; the center is an even three-way blend. Plotting many brands on one triangle shows clusters and white space.

The catch: a ternary plot shows a subcomposition. Renormalizing three archetypes to sum to 1 hides the other nine. Always show how much of the brand the three account for, through marker size or opacity.

```python
import plotly.express as px

trio = ["Hero", "Sage", "Jester"]
df["in_trio"] = df[trio].sum(axis=1)
sub = df[trio].div(df["in_trio"], axis=0)
fig = px.scatter_ternary(
    sub.assign(brand=df["brand"], in_trio=df["in_trio"]),
    a="Hero", b="Sage", c="Jester",
    hover_name="brand", size="in_trio",
)
```

**Four archetypes ("fourths").** The geometric generalization is a tetrahedron, which is hard to read on a screen. Prefer a four-segment bar or the compass view at quadrant level.

### 3.4 Area-correct rose (the recommended radial form)

A polar area chart with twelve fixed 30° wedges in canonical order, one wedge per archetype, with share encoded in wedge size. This is Nightingale's form with archetypes in place of months.

The critical detail: viewers read area, not radius. If radius is proportional to share, area grows with the square of the share and large archetypes look dramatically larger than they are. Set **radius proportional to the square root of share** so that area is proportional to share. Nightingale's 1858 diagram used area encoding for exactly this reason.

If you stack layers within a wedge (for example, a brand's share split by channel), compute each boundary as the square root of the cumulative share, so each band's area stays proportional to its value.

Across small multiples, share one radial scale. Otherwise every rose is normalized to its own maximum and comparison is meaningless.

```python
import numpy as np
import matplotlib.pyplot as plt

ARCHETYPES = ["Innocent", "Sage", "Explorer",       # Independence / Fulfillment
              "Outlaw", "Magician", "Hero",         # Risk / Mastery
              "Lover", "Jester", "Everyman",        # Belonging / Enjoyment
              "Caregiver", "Ruler", "Creator"]      # Stability / Control
THETA = np.arange(12) * 2 * np.pi / 12              # wedge centers, shared by every view
COLORS = ["#1b7a5a", "#2a9d74", "#5cc29a",
          "#b33a2b", "#d4553a", "#e8825f",
          "#7a3d8f", "#9b59b0", "#bf8bd1",
          "#24508c", "#3a6fb5", "#6f9bd6"]

def style_polar(ax):
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_xticks(THETA)
    ax.set_xticklabels(ARCHETYPES, fontsize=7)

def rose(ax, shares, rmax=None, title=None):
    """Area-correct polar area chart: wedge AREA is proportional to share."""
    r = np.sqrt(np.asarray(shares, dtype=float))
    ax.bar(THETA, r, width=2 * np.pi / 12, color=COLORS, edgecolor="white", linewidth=1)
    style_polar(ax)
    ax.set_yticks([])
    if rmax is not None:
        ax.set_ylim(0, rmax)
    if title:
        ax.set_title(title, pad=14)

# Small multiples with one shared scale
periods = {"2015": p2015, "2020": p2020, "2025": p2025}
rmax = np.sqrt(max(p.max() for p in periods.values()))
fig, axes = plt.subplots(1, len(periods), subplot_kw={"projection": "polar"}, figsize=(12, 4))
for ax, (label, p) in zip(axes, periods.items()):
    rose(ax, p, rmax=rmax, title=label)
```

### 3.5 Sunburst (hierarchy, not comparison)

Inner ring for the four quadrants, outer ring for the twelve archetypes, with angle proportional to share. It is good at showing that a brand is "mostly Belonging, and within that mostly Jester."

It is bad for comparison, because proportional angle means Hero sits at a different clock position in every brand's chart. Fixed-angle forms (the rose) keep each archetype in the same place; proportional-angle forms (pie, donut, sunburst) move them around. For anything compared across brands or time, fixed angle wins.

### 3.6 Radar chart (avoid)

1. Polygon area and shape depend on axis order, which is exactly the thing your sources disagree about.
2. The connecting lines imply interpolation between categories. That is defensible only if the wheel is a validated circumplex.
3. Filled area grows with the product of adjacent values, not with any single value.
4. In a controlled comparison of radial forms for composite indicators, Albo et al. (2016) found the radar chart the least effective and least liked of the three tested; the petal-shaped "flower" chart from the OECD Better Life Index (a close cousin of the rose) was strongly preferred.

If you must use one, use it unfilled, overlaying at most two profiles.

### 3.7 Compass view: position, focus, and harmony versus tension

This view is not in any of the reference images, and it is the one that uses the wheel's geometry most fully.

Treat each archetype as a unit vector at its wheel angle. A brand's composition gives a weighted vector sum: a single point inside the unit disk.

```python
def compass(p):
    """p: 12 shares in canonical order, summing to 1."""
    p = np.asarray(p, dtype=float)
    C = np.sum(p * np.cos(THETA))
    S = np.sum(p * np.sin(THETA))
    R = np.hypot(C, S)                                # focus
    direction = np.arctan2(S, C)                      # radians, in the same convention as THETA
    nz = p[p > 0]
    H = -np.sum(nz * np.log(nz)) / np.log(len(p))     # normalized entropy
    return {"direction": direction, "R": R, "entropy": H}

# Plot on a polar axis with the same orientation as the rose:
# ax.plot(result["direction"], result["R"], "o")   after style_polar(ax)
```

Plotting `(direction, R)` on a polar axis configured with `style_polar` places the point in the same orientation as the rose, with zero at the top and angles increasing clockwise from Innocent.

**Interpreting R (mean resultant length, from circular statistics):**

```
pure single archetype                 R = 1.00
50/50 adjacent archetypes (30° apart) R = cos(15°) ≈ 0.97
50/50 archetypes 90° apart            R = cos(45°) ≈ 0.71
50/50 opposite archetypes             R = 0.00
uniform across all twelve             R = 0.00
```

R alone conflates two different states: diffuse (no identity) and opposed (two strong identities pulling against each other). Entropy separates them, because entropy counts how many archetypes are in play regardless of where they sit on the wheel.

Plot **entropy on x and R on y** and you get a harmony/tension map:

| Region | Entropy | R | Reading |
|---|---|---|---|
| Top left | Low | High | Focused on one archetype |
| Top right | Higher | High | Harmonious blend of neighboring archetypes |
| Bottom middle | Moderate | Low | Tension: opposed archetypes held together |
| Bottom right | High | Low | Diffuse: no clear identity |

This operationalizes a distinction practitioners already make informally. The Merlo and Eisingerich work at Imperial discusses archetype pairings that harmonize and pairings that create tension, citing Dove drawing on opposite sides of the map within one campaign. The compass and the harmony/tension map turn that into something measurable and plottable.

**Competitive positioning.** Put every brand in a category on one compass disk. White space on the disk is unclaimed archetypal territory.

**Caveat.** The compass is meaningful only under the canonical (or empirically validated) ordering. Always show it next to the full composition, because many different compositions map to the same point.

### 3.8 Color

Twelve categories exceed what most people can reliably distinguish in a categorical palette. Use four hue families (one per quadrant) with three lightness steps each, as the better reference wheels do (images 8 and 13). Hue tells you the quadrant at a glance; lightness distinguishes archetypes within it. Run the palette through a color-vision-deficiency simulator; red and green families need a lightness offset to survive deuteranopia.

### 3.9 Snapshot summary

| Technique | Encodes share by | Best for | Fails when |
|---|---|---|---|
| 100% stacked bar | Length on a common scale | Accurate comparison across brands | You need the circular semantics |
| Waffle | Count of squares | Lay audiences, two to four parts | More than four parts |
| Ternary | Position in a triangle | Exactly three archetypes, many brands | You forget the hidden remainder |
| Area-correct rose | Wedge area, fixed angle | Signature radial view, small multiples | Radius encodes share linearly |
| Sunburst | Angle | Quadrant-to-archetype hierarchy | Comparing brands |
| Radar | Radius plus polygon | Overlaying two profiles at most | Almost always |
| Compass | Position in the disk | Positioning, focus, harmony/tension | Ordering is arbitrary; shown alone |

---

## Part 4 — Showing change over time

### 4.0 First decide what goes around the circle

"Radial chart over time" has two readings, and they are different charts.

- **Archetype as angle, time handled some other way** (small multiples, rings, trajectories). This keeps each archetype at a fixed clock position, so drift reads as a change of shape.
- **Time as angle, archetypes stacked within each wedge.** This is Nightingale's original design: twelve months around the clock. Wrapping time around a circle asserts that time is cyclic, so that the end of the circle connects back to the start. That is correct for months of the year or a recurring campaign cycle, and wrong for a brand history from 2005 to 2025.

### 4.1 Small-multiple roses

One area-correct rose per period, all on a shared radial scale, laid out in a row or grid. This is the most direct answer to the request and works well up to roughly eight periods.

Albo et al. (2016, AVI) compared static small multiples with animation for radial charts of time-oriented composite-indicator data and found static encoding more effective overall, although users enjoyed the animated version.

### 4.2 Archetype rings (polar heatmap)

Angle is archetype; each concentric ring is a period, oldest at the center and newest at the edge; color intensity is share. Drift appears as a hot spot rotating around the wheel as you move outward, like tree rings. This scales to dozens of periods where small multiples run out of space.

The geometric trap: outer rings have more area than inner rings, so recent periods visually dominate. Use **equal-area rings**, with boundaries at `r_k = sqrt(r0² + (1 − r0²) · k / T)`. The inner hole `r0` prevents the earliest period from collapsing into slivers at the center.

```python
def rings(ax, M, period_labels, r0=0.25, cmap="Greys"):
    """Polar heatmap. M: (T, 12) shares, rows oldest to newest. Rings have equal area."""
    T = M.shape[0]
    r_edges = np.sqrt(r0**2 + (1 - r0**2) * np.arange(T + 1) / T)
    t_edges = (np.arange(13) - 0.5) * 2 * np.pi / 12
    mesh = ax.pcolormesh(t_edges, r_edges, M, cmap=cmap, shading="flat")
    style_polar(ax)
    ax.set_yticks((r_edges[:-1] + r_edges[1:]) / 2)
    ax.set_yticklabels(period_labels, fontsize=6)
    ax.set_ylim(0, 1)
    return mesh
```

A sequential colormap on share loses archetype hue, which is acceptable because angle labels identify the archetypes. The alternative is to keep each wedge in its archetype hue and map share to opacity.

The linear, non-radial analog is a lasagna plot (Swihart et al., 2010): a heatmap with time on one axis and categories on the other. With many brands, a lasagna plot per brand stacked vertically is often more readable than many ring charts.

### 4.3 Compass trajectory

Plot the brand's compass point for each period and connect them in order, like a hurricane track: color or opacity encodes time, and marker size encodes R or text volume. Add bootstrap ellipses (Part 2.6) so viewers can see which moves are real and which are noise. For a category, plot every brand's trajectory on one disk.

This is the storytelling view: "Brand X walked from Sage toward Hero between 2012 and 2020, then swung back." Plot the same trajectories on the harmony/tension map from Part 3.7 to show when a brand moved from focused to conflicted.

### 4.4 The non-radial baseline: stacked area plus per-archetype lines

A 100% stacked area chart (or a streamgraph) in canonical order, with quadrant hue families. Byron and Wattenberg (2008) cover the layer-ordering and baseline choices for stacked graphs.

Stacked areas make middle layers hard to read, because each layer's baseline wiggles with everything beneath it. Pair the stacked view with small-multiple line charts, one per archetype, each with its bootstrap band, on a shared y-axis. Add an archetypality track above everything so viewers can see when the text stopped being archetypal at all.

This is the view analysts should trust. Every radial view should be checked against it.

### 4.5 Nightingale's original form: time as angle

Use it only when time is genuinely cyclic: months of the year aggregated across years, days of the week, or quarters within a recurring campaign calendar. Archetypes become stacked layers within each time wedge. Apply the square-root rule to cumulative boundaries.

For long histories with seasonality, use a spiral instead (Weber, Alexa, and Müller, 2001): one revolution per year, so seasonal patterns align radially while the overall trend still reads outward.

### 4.6 Animation

Animated roses or animated compass points are good for presentations and bad for analysis. Robertson et al. (2008) found animation less effective than small multiples and static traces for analyzing trends, even though participants enjoyed it. Always ship a static equivalent.

### 4.7 Explaining the change, not only showing it

A chart that says "Hero share rose 12 points" invites the question "in which words?" Two tools answer it.

- **Word-shift graphs** (Gallagher et al., 2021; the `shifterator` Python package) show which terms drove the difference between two texts or periods. Run one per archetype per period pair, restricted to the chunks scored for that archetype.
- **Evidence drill-down.** Link every wedge, ring cell, and trajectory point to the source chunks behind it, highlighted in their archetype color, with the LLM evidence spans from Part 2.5. Clicking "Hero, 2019" should show the twenty sentences contributing most to that number. This is also your strongest validity check: if the evidence does not look Hero to a human, the chart is wrong.

---

## Part 5 — Borrow from a field that has already solved this data shape

"Relative share of a dozen categories, measured repeatedly over time, from noisy sampling" is exactly the shape of microbiome relative-abundance data, and that field learned its lessons the hard way.

1. **Composition is not optional.** Gloor et al. (2017) argued that relative-abundance data must be analyzed as compositional; analyzing raw proportions produces spurious associations. The same applies to archetype shares.
2. **Association needs log-ratio methods.** Proportionality (Lovell et al., 2015) replaces correlation for relative data.
3. **Show absolute load when you have it.** Microbiome researchers pair relative abundance with total microbial load where possible. Archetypality is the analog: it is the absolute quantity that the 100% chart hides.
4. **Keep category order and color fixed across every chart.** Taxon bar plots that reorder categories per sample are unreadable; the same holds for archetype charts.

---

## Part 6 — A recommended build

If the goal is a tool rather than a one-off figure, this is the stack I would build.

**Data model.** One row per chunk: brand, document ID, date, genre, text, 13 probabilities (or the mean and standard deviation of repeated LLM allocations), and evidence spans.

**View A — Snapshot.** Area-correct rose, 100% stacked bar beneath it, and an archetypality gauge, for one brand and period.

**View B — Drift.** Small-multiple roses for up to eight periods, archetype rings for more. Underneath: the stacked area chart, per-archetype line charts with bootstrap bands, and an archetypality track, with low-count periods greyed out.

**View C — Positioning.** Compass disk with every brand in the category, trajectories toggled on, plus the harmony/tension map.

**View D — Evidence.** Word-shift graph for any two selected periods, and the highlighted source text behind any selected wedge or cell.

**Library mapping.**

| Need | Option |
|---|---|
| Prototyping | matplotlib polar axes (`bar`, `pcolormesh`) as above |
| Interactive radial | Plotly `barpolar` for roses, `scatterpolar` for compass points and trajectories, `scatter_ternary` for trios |
| Declarative specs | Vega-Lite `arc` mark, which supports a square-root scale on the radius channel |
| Fully custom | D3 `d3.arc`, `d3.stack`, and `d3.areaRadial` for radial stacked areas |

---

## Part 7 — Things that will bite

1. **The mixture is partly a property of the instrument.** Temperature, chunk size, prototype wording, and the presence or absence of NONE all change the percentages. Report them with the chart.
2. **Genre shifts masquerade as archetype shifts.** Hold document type constant or model it explicitly.
3. **Archived web pages are dominated by boilerplate.** Navigation, footers, and cookie banners repeat across every snapshot. Deduplicate and strip before scoring.
4. **Closure creates fake stories.** A falling share may only mean a different archetype rose. Check the per-archetype lines and the archetypality track before writing a caption.
5. **Taxonomy is not settled.** Mark and Pearson's twelve, the renamed variants, the 15-archetype scale, and the Imperial set are all in circulation. The config-driven design in Part 1.2 keeps you from rewriting the tool when a client uses a different set.
6. **Unsourced statistics travel with these graphics.** Image 14 states that archetypal fit explains 28.7% of brand-loyalty variance. I could not trace that figure to a study. Treat it as unverified until someone produces the source.

---

## Reference lineage and further reading

**Archetype theory and its empirical status**

- Mark, M., and Pearson, C. S. (2001). *The Hero and the Outlaw: Building Extraordinary Brands Through the Power of Archetypes.* McGraw-Hill.
- Spangenberg, K. (2021). *Brand Archetypes.* PhD dissertation, University of Washington. http://hdl.handle.net/1773/47015
- Merlo, O., Eisingerich, A., et al. "Exploring the Changing Role of Brand Archetypes in Customer-Brand Relationships: Why Try to Be a Hero When Your Brand Can Be More?" Summary: https://imperial.ac.uk/business-school/ib-knowledge/marketing/lessons-leaders-successful-brands-have-multiple-personalities
- Schwartz, S. H. (1992). Universals in the content and structure of values. *Advances in Experimental Social Psychology*, 25.

**Circumplex testing**

- Hubert, L., and Arabie, P. (1987). Evaluating order hypotheses within proximity matrices. *Psychological Bulletin*, 102(1).
- Tracey, T. J. G. (1997). RANDALL: A Microsoft FORTRAN program for a randomization test of hypothesized order relations. *Educational and Psychological Measurement*, 57.

**Graphical perception and radial charts**

- Cleveland, W. S., and McGill, R. (1984). Graphical perception. *Journal of the American Statistical Association*, 79(387).
- Albo, Y., Lanir, J., Bak, P., and Rafaeli, S. (2016). Off the Radar: Comparative evaluation of radial visualization solutions for composite indicators. *IEEE TVCG*, 22(1), 569–578.
- Albo, Y., Lanir, J., Bak, P., and Rafaeli, S. (2016). Static vs. dynamic time mapping in radial composite indicator visualization. *Proceedings of AVI 2016*, 264–271.
- Heijungs, R. (2026). More issues with the use of radar plots for constructing composite indicators. *Social Indicators Research*, 181(1).
- Draper, G. M., Livnat, Y., and Riesenfeld, R. F. (2009). A survey of radial methods for information visualization. *IEEE TVCG*, 15(5).
- Nightingale, F. (1858). Diagram of the causes of mortality in the army in the East.

**Time-oriented displays**

- Byron, L., and Wattenberg, M. (2008). Stacked graphs: geometry and aesthetics. *IEEE TVCG*, 14(6).
- Weber, M., Alexa, M., and Müller, W. (2001). Visualizing time-series on spirals. *IEEE InfoVis*.
- Robertson, G., Fernandez, R., Fisher, D., Lee, B., and Stasko, J. (2008). Effectiveness of animation in trend visualization. *IEEE TVCG*, 14(6).
- Swihart, B. J., et al. (2010). Lasagna plots: a saucy alternative to spaghetti plots. *Epidemiology*, 21(5).

**Compositional and circular statistics**

- Aitchison, J. (1986). *The Statistical Analysis of Compositional Data.* Chapman and Hall.
- Pearson, K. (1897). On a form of spurious correlation which may arise when indices are used in the measurement of organs. *Proceedings of the Royal Society of London*, 60.
- Gloor, G. B., Macklaim, J. M., Pawlowsky-Glahn, V., and Egozcue, J. J. (2017). Microbiome datasets are compositional: and this is not optional. *Frontiers in Microbiology*, 8.
- Lovell, D., Pawlowsky-Glahn, V., Egozcue, J. J., Marguerat, S., and Bähler, J. (2015). Proportionality: a valid alternative to correlation for relative data. *PLoS Computational Biology*, 11(3).
- Mardia, K. V., and Jupp, P. E. (2000). *Directional Statistics.* Wiley.

**Text measurement and explanation**

- Guo, C., Pleiss, G., Sun, Y., and Weinberger, K. Q. (2017). On calibration of modern neural networks. *ICML*.
- Gallagher, R. J., Frank, M. R., Mitchell, L., et al. (2021). Generalized word shift graphs: a method for visualizing and explaining pairwise comparisons between texts. *EPJ Data Science*, 10. Package: `shifterator`.
