# Measuring an archetype mix before drawing it

The same chart can show three different quantities. Name the quantity above the chart and keep the original units in exports.

| Quantity | What the chart can say | What it cannot say |
|---|---|---|
| **Independent alignment** | The scorer assigned Hero 64 and Sage 52, both on a 0–100 scale. | Those are not percentages of text. |
| **Share of alignment scores** | In these scored texts, Hero contributes 23% of the total score mass. | Normalization cannot establish text prevalence or distinguish stronger from weaker versions of the same profile. The top-score strip is not measured coverage. |
| **Observed passage share** | Eight of ten sampled passages have Hero as their primary label. | This is not the share of words, a causal attribution, or a population estimate without a sampling design. |

The [hand-coded Nike/NASA pilot](archetype-evidence/) uses the third quantity. The [research explorer](../research/blend-visualizations/) uses the first two for model-scored source text. Keep these evidence streams separate; “real text” does not make the two denominators interchangeable.

## Separate coverage from the mix

With a hard primary label, show the fraction of eligible passages with an archetype signal, and then the distribution among those passages. For ten passages, four Hero and one Sage imply 50% signal coverage, 80/20 Hero/Sage among signal-bearing passages and 40/10/50 Hero/Sage/remainder across all eligible passages. If none has signal, coverage is zero and the conditional mix is undefined. When **no passages were sampled**, both quantities are missing.

In new annotation, distinguish **no archetype signal** (logistics, for example) from **uncertain** (insufficient or competing evidence). The pilot's Unclear label does not separate these outcomes and should not be recoded retrospectively without review. A future soft allocation with an explicit no-signal category would show **estimated allocation**, not observed passage prevalence. Predeclare whether each passage, document or token carries equal weight: they answer different questions.

![Fictional example: identical conditional mix, different text coverage](14-coverage-and-mix.svg)

## Keep geometry a design choice until it is tested

A fixed order is useful as a reading aid. Existing Jung AI views can keep their display order, with named and versioned scheme IDs for future alternates. Do not treat adjacent archetypes as similar, or opposite positions as psychological opposites, based on a wheel layout alone. That matters for the **compass** and **trajectory** views, which use angles as inputs rather than just label positions.

Two opposite archetypes split 50/50 and twelve equal shares both place the compass point at the center. The first composition has low normalized entropy (about 0.28), while the second has maximum entropy (1.0). Show these measures and the full blend if you prototype the compass; report direction as undefined when the resulting vector is near zero. Don't infer coherence, conflict or market opportunity from a position alone. A held-out, human-coded corpus would be needed to check whether the reference ordering represents how archetypes actually co-occur; an ordered plot of model outputs could just recover similarities in the prompts.

## How to evaluate actual drift

- Freeze channels, genre rules, passage segmentation, deduplication, scorer version and reporting windows. Show item count, eligible-passage count and missing coverage per bin. Separate changes within a channel from changes in how much that channel was sampled.
- Use at least two independent human coders on blinded excerpts, compare agreement and review disagreements. Score repeated model calls over the same passages separately from resampling documents. A model-run range is not a sampling confidence interval.
- Use document or campaign clusters for sampling intervals once there is enough coverage and a defensible sample. Three dated texts can illustrate a design but cannot establish a trend. Keep counts and separate score/coverage tracks nearby: one relative share can rise because others shrink. Use a log-ratio or other compositional method for formal analysis and make the zero policy explicit. [Lovell et al., proportionality for relative data](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1004075).
- A word-shift graph is a candidate explanation of a measured **lexical** difference, not evidence that a term caused a change in the model or brand. Link the comparison to passages and have a reader verify the reasoning. [Gallagher et al., generalized word-shift graphs](https://link.springer.com/article/10.1140/epjds/s13688-021-00260-3).
