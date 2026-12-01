# Contrast: the three directions

Computed by `build.py` with the WCAG 2 relative-luminance formula:
`L = 0.2126 R + 0.7152 G + 0.0722 B` on linearized sRGB, ratio `(L1 + 0.05) / (L2 + 0.05)`.
AA needs 4.5 : 1 for normal text and 3 : 1 for shapes that carry meaning.
WebAIM's checker was not opened; the formula is the same one it uses.

## Direction 1: Proof marks

| Foreground | Background | Use | Ratio | Result |
|---|---|---|---|---|
| Ink `#1B1B1B` | Galley `#F4F2EC` | Body text on the page | 15.39 : 1 | Pass AA |
| Ink `#1B1B1B` | White `#FFFFFF` | Body text on a card | 17.22 : 1 | Pass AA |
| Pencil `#5A5A58` | Galley `#F4F2EC` | Captions | 6.17 : 1 | Pass AA |
| Pencil `#5A5A58` | White `#FFFFFF` | Captions on a card | 6.91 : 1 | Pass AA |
| Proof Red `#B0241C` | Galley `#F4F2EC` | 1st archetype label, marks | 6.02 : 1 | Pass AA |
| Proof Red `#B0241C` | White `#FFFFFF` | 1st archetype label on a card | 6.74 : 1 | Pass AA |
| Margin Blue `#1D5A72` | Galley `#F4F2EC` | 2nd archetype label, links | 6.80 : 1 | Pass AA |
| Margin Blue `#1D5A72` | White `#FFFFFF` | 2nd archetype label on a card | 7.62 : 1 | Pass AA |
| Ink `#1B1B1B` | Non-photo Blue `#A4DDED` | Text on a highlight | 11.60 : 1 | Pass AA |
| White `#FFFFFF` | Proof Red `#B0241C` | Button label | 6.74 : 1 | Pass AA |
| Non-photo Blue `#A4DDED` | White `#FFFFFF` | Highlight as the only signal (do not) | 1.48 : 1 | Not allowed |

Lowest text pair: **Proof Red on Galley, 6.02 : 1**.

## Direction 2: The score

| Foreground | Background | Use | Ratio | Result |
|---|---|---|---|---|
| Bone `#F1ECE2` | Obsidian `#1B1B1B` | Body text on the dark page | 14.63 : 1 | Pass AA |
| Vermilion `#E8654F` | Obsidian `#1B1B1B` | 1st archetype label and note | 5.25 : 1 | Pass AA |
| Warm Clay `#A89068` | Obsidian `#1B1B1B` | 2nd archetype label and note | 5.62 : 1 | Pass AA |
| Staff `#8C8F92` | Obsidian `#1B1B1B` | Row labels, captions | 5.30 : 1 | Pass AA |
| Obsidian `#1B1B1B` | Bone `#F1ECE2` | Text on a light panel | 14.63 : 1 | Pass AA |
| Obsidian `#1B1B1B` | Vermilion `#E8654F` | Button label | 5.25 : 1 | Pass AA |
| Stave Line `#3A3A3A` | Obsidian `#1B1B1B` | Stave lines as anything that must be read (do not) | 1.51 : 1 | Not allowed |
| Vermilion `#E8654F` | Warm Clay `#A89068` | 1st and 2nd notes side by side | 1.07 : 1 | Same-lightness check |

Lowest text pair: **Vermilion on Obsidian, 5.25 : 1**.

## Direction 3: Twelve cells

| Foreground | Background | Use | Ratio | Result |
|---|---|---|---|---|
| Obsidian `#1B1B1B` | White `#FFFFFF` | Body text on the page | 17.22 : 1 | Pass AA |
| Obsidian `#1B1B1B` | Clay Wash `#F3EDE2` | Body text on a card | 14.78 : 1 | Pass AA |
| Dim Gray `#4A4D4F` | White `#FFFFFF` | Captions | 8.52 : 1 | Pass AA |
| Dim Gray `#4A4D4F` | Clay Wash `#F3EDE2` | Captions on a card | 7.31 : 1 | Pass AA |
| Blood Red `#7A0000` | White `#FFFFFF` | 1st archetype label | 11.49 : 1 | Pass AA |
| Blood Red `#7A0000` | Clay Wash `#F3EDE2` | 1st archetype label on a card | 9.86 : 1 | Pass AA |
| Walnut `#5C4520` | White `#FFFFFF` | 2nd archetype label | 9.02 : 1 | Pass AA |
| Walnut `#5C4520` | Clay Wash `#F3EDE2` | 2nd archetype label on a card | 7.74 : 1 | Pass AA |
| White `#FFFFFF` | Blood Red `#7A0000` | Primary button label | 11.49 : 1 | Pass AA |
| White `#FFFFFF` | Obsidian `#1B1B1B` | Reversed text | 17.22 : 1 | Pass AA |
| Warm Clay `#A89068` | Obsidian `#1B1B1B` | Clay text on a dark panel | 5.62 : 1 | Pass AA |
| Warm Clay `#A89068` | White `#FFFFFF` | 2nd archetype fill (shape) | 3.06 : 1 | Pass for shapes (3 : 1) |
| Mist `#797C7F` | White `#FFFFFF` | Fill for the other ten (shape) | 4.20 : 1 | Pass for shapes (3 : 1) |
| Mist `#797C7F` | Clay Wash `#F3EDE2` | Fill for the other ten on a card (shape) | 3.60 : 1 | Pass for shapes (3 : 1) |
| Warm Clay `#A89068` | White `#FFFFFF` | Clay as TEXT on White (do not: use Walnut) | 3.06 : 1 | Not allowed |
| Mist `#797C7F` | White `#FFFFFF` | Mist as TEXT (do not: use Dim Gray) | 4.20 : 1 | Not allowed |
| Blood Red `#7A0000` | Obsidian `#1B1B1B` | Red on Obsidian (do not: on dark the 1st cell is White) | 1.50 : 1 | Not allowed |
| Rule `#D8D0C2` | White `#FFFFFF` | Rule as anything that must be read (do not) | 1.53 : 1 | Not allowed |
| Blood Red `#7A0000` | Warm Clay `#A89068` | 1st and 2nd fills side by side | 3.75 : 1 | Differ in lightness too |

Lowest text pair: **Warm Clay on Obsidian, 5.62 : 1**.
