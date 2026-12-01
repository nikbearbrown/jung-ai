# Contrast results for the Jung AI site

Written by `build.py`. Do not edit by hand; change the script and run it again.

Formula: WCAG 2.x relative luminance. Each channel c (0 to 1) becomes c / 12.92 when c is 0.04045
or less, otherwise ((c + 0.055) / 1.055) ^ 2.4. Luminance L = 0.2126 R + 0.7152 G + 0.0722 B.
Contrast = (L lighter + 0.05) / (L darker + 0.05). AA needs 4.5 : 1 for normal text (1.4.3) and
3 : 1 for shapes and interface parts that carry meaning (1.4.11).

## Every pair the site uses

| Foreground | Background | Ratio | Result | Where |
|---|---|---|---|---|
| Ink `#1C1C1C` | Paper `#FAF7F2` | 15.95 : 1 | Pass AA (needs 4.5) | Body text and headings on the page (body, h1 to h3) |
| Ink `#1C1C1C` | White `#FFFFFF` | 17.04 : 1 | Pass AA (needs 4.5) | Text on cards, steps and question rows (.card, .step, details) |
| Stone `#5F5A54` | Paper `#FAF7F2` | 6.39 : 1 | Pass AA (needs 4.5) | Secondary text, captions, placeholder notes on the page (.muted, .placeholder, figcaption) |
| Stone `#5F5A54` | White `#FFFFFF` | 6.82 : 1 | Pass AA (needs 4.5) | Secondary text and mottos on cards; disabled filter chips (.card .muted, .chip[disabled]) |
| Deep Red `#8C1D18` | Paper `#FAF7F2` | 8.53 : 1 | Pass AA (needs 4.5) | Section labels, the wordmark's AI, the illustrative-story label (.eyebrow, .wordmark span, .notice strong) |
| Deep Red `#8C1D18` | White `#FFFFFF` | 9.11 : 1 | Pass AA (needs 4.5) | Labels on cards (.card .eyebrow) |
| White `#FFFFFF` | Deep Red `#8C1D18` | 9.11 : 1 | Pass AA (needs 4.5) | Primary button label (.btn-primary) |
| Ink Blue `#1F4E79` | Paper `#FAF7F2` | 8.11 : 1 | Pass AA (needs 4.5) | Links on the page (a) |
| Ink Blue `#1F4E79` | White `#FFFFFF` | 8.66 : 1 | Pass AA (needs 4.5) | Links on cards (.card a) |
| Ink `#1C1C1C` | White `#FFFFFF` | 17.04 : 1 | Pass AA (needs 4.5) | Secondary button and nav button label (.btn) |
| White `#FFFFFF` | Ink `#1C1C1C` | 17.04 : 1 | Pass AA (needs 4.5) | Buttons on hover and focus (.btn:hover); the pressed filter chip; the skip link |
| Paper `#FAF7F2` | Ink `#1C1C1C` | 15.95 : 1 | Pass AA (needs 4.5) | Footer text and footer links (footer, footer a) |
| Ink `#1C1C1C` | Paper `#FAF7F2` | 15.95 : 1 | Pass AA (needs 3.0) | Secondary button border; current-page underline in the nav |
| Ink Blue `#1F4E79` | Paper `#FAF7F2` | 8.11 : 1 | Pass AA (needs 3.0) | Focus ring on the page (:focus-visible outline) |
| Ink Blue `#1F4E79` | White `#FFFFFF` | 8.66 : 1 | Pass AA (needs 3.0) | Focus ring on cards |
| Paper `#FAF7F2` | Ink `#1C1C1C` | 15.95 : 1 | Pass AA (needs 3.0) | Focus ring and placeholder border in the footer |
| Stone `#5F5A54` | Paper `#FAF7F2` | 6.39 : 1 | Pass AA (needs 3.0) | Dashed placeholder border on the page |
| Stone `#5F5A54` | White `#FFFFFF` | 6.82 : 1 | Pass AA (needs 3.0) | Dashed placeholder border on cards |
| Deep Red `#8C1D18` | White `#FFFFFF` | 9.11 : 1 | Pass AA (needs 3.0) | Pointer on the position icons |
| Graphite `#8A877F` | White `#FFFFFF` | 3.59 : 1 | Pass AA (needs 3.0) | Dial ring and tick marks on the position icons (shapes only) |
| Graphite `#8A877F` | Paper `#FAF7F2` | 3.36 : 1 | Pass AA (needs 3.0) | Chart shapes in the three visuals (shapes only) |
| Rule `#D9D6CF` | Paper `#FAF7F2` | 1.36 : 1 | Not required (decoration) | Hairlines and card borders. Decoration only: nothing a reader needs depends on them |
| Rule `#D9D6CF` | White `#FFFFFF` | 1.45 : 1 | Not required (decoration) | Card and table borders. Decoration only |

- **Lowest text pair:** Stone on Paper, 6.39 : 1.
- **Failing pairs:** none.
- **Colors found in `site/style.css` and the HTML pages:** `#1C1C1C`, `#1F4E79`, `#5F5A54`, `#8A877F`, `#8C1D18`, `#D9D6CF`, `#FAF7F2`, `#FFFFFF`.
- **Colors found that are not in the brand palette:** none.

## The pairs to enter in WebAIM (NOT DONE: needs a person)

The brief asks for screenshots from the WebAIM Contrast Checker. A screenshot needs a person at a
browser. These are the text pairs to enter. The ratio is what this script computed; WebAIM should
show the same number. Each link opens the checker with the pair filled in.

| # | Foreground | Background | Computed here | WebAIM link |
|---|---|---|---|---|
| 1 | `1C1C1C` (Ink) | `FAF7F2` (Paper) | 15.95 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=1C1C1C&bcolor=FAF7F2 |
| 2 | `1C1C1C` (Ink) | `FFFFFF` (White) | 17.04 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=1C1C1C&bcolor=FFFFFF |
| 3 | `5F5A54` (Stone) | `FAF7F2` (Paper) | 6.39 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=5F5A54&bcolor=FAF7F2 |
| 4 | `5F5A54` (Stone) | `FFFFFF` (White) | 6.82 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=5F5A54&bcolor=FFFFFF |
| 5 | `8C1D18` (Deep Red) | `FAF7F2` (Paper) | 8.53 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=8C1D18&bcolor=FAF7F2 |
| 6 | `8C1D18` (Deep Red) | `FFFFFF` (White) | 9.11 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=8C1D18&bcolor=FFFFFF |
| 7 | `FFFFFF` (White) | `8C1D18` (Deep Red) | 9.11 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=8C1D18 |
| 8 | `1F4E79` (Ink Blue) | `FAF7F2` (Paper) | 8.11 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=1F4E79&bcolor=FAF7F2 |
| 9 | `1F4E79` (Ink Blue) | `FFFFFF` (White) | 8.66 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=1F4E79&bcolor=FFFFFF |
| 10 | `FFFFFF` (White) | `1C1C1C` (Ink) | 17.04 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=FFFFFF&bcolor=1C1C1C |
| 11 | `FAF7F2` (Paper) | `1C1C1C` (Ink) | 15.95 : 1 | https://webaim.org/resources/contrastchecker/?fcolor=FAF7F2&bcolor=1C1C1C |
