# Contrast: the revised identity (Direction 3, Twelve cells)

Computed by `build.py` with the WCAG 2 relative-luminance formula:
`L = 0.2126 R + 0.7152 G + 0.0722 B` on linearized sRGB, ratio `(L1 + 0.05) / (L2 + 0.05)`.
AA needs 4.5 : 1 for normal text and 3 : 1 for shapes that carry meaning.
WebAIM's checker was not opened; the formula is the same one it uses.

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
