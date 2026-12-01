# Contrast report

Written by `build.py`. Do not edit by hand; change the palette in the script and run it again.

Formula: WCAG 2.x relative luminance. Each channel c (0 to 1) becomes c / 12.92 when
c is 0.04045 or less, otherwise ((c + 0.055) / 1.055) ^ 2.4. Luminance L = 0.2126 R + 0.7152 G
+ 0.0722 B. Contrast = (L lighter + 0.05) / (L darker + 0.05).

AA needs 4.5 : 1 for normal text (success criterion 1.4.3) and 3 : 1 for shapes that carry
meaning (1.4.11).

| Color | Luminance |
|---|---|
| Ink `#1C1C1C` | 0.0116 |
| Paper `#FAF7F2` | 0.9326 |
| Deep Red `#8C1D18` | 0.0652 |
| Ink Blue `#1F4E79` | 0.0712 |
| Stone `#5F5A54` | 0.1039 |
| Graphite `#8A877F` | 0.2426 |
| Rule `#D9D6CF` | 0.6735 |
| White `#FFFFFF` | 1.0000 |

| Foreground | Background | Ratio | Result | Use |
|---|---|---|---|---|
| Ink `#1C1C1C` | Paper `#FAF7F2` | 15.95 : 1 | Pass AA (needs 4.5) | Body text on the page |
| Ink `#1C1C1C` | White `#FFFFFF` | 17.04 : 1 | Pass AA (needs 4.5) | Body text on cards |
| Stone `#5F5A54` | Paper `#FAF7F2` | 6.39 : 1 | Pass AA (needs 4.5) | Captions and secondary text on the page |
| Stone `#5F5A54` | White `#FFFFFF` | 6.82 : 1 | Pass AA (needs 4.5) | Captions on cards |
| Deep Red `#8C1D18` | Paper `#FAF7F2` | 8.53 : 1 | Pass AA (needs 4.5) | Accent text and the top-archetype label on the page |
| Deep Red `#8C1D18` | White `#FFFFFF` | 9.11 : 1 | Pass AA (needs 4.5) | Accent text on cards |
| White `#FFFFFF` | Deep Red `#8C1D18` | 9.11 : 1 | Pass AA (needs 4.5) | Primary button label |
| Paper `#FAF7F2` | Deep Red `#8C1D18` | 8.53 : 1 | Pass AA (needs 4.5) | Primary button label (off-white) |
| Ink Blue `#1F4E79` | Paper `#FAF7F2` | 8.11 : 1 | Pass AA (needs 4.5) | Links on the page |
| Ink Blue `#1F4E79` | White `#FFFFFF` | 8.66 : 1 | Pass AA (needs 4.5) | Links on cards |
| White `#FFFFFF` | Ink Blue `#1F4E79` | 8.66 : 1 | Pass AA (needs 4.5) | Label on an Ink Blue fill |
| Paper `#FAF7F2` | Ink `#1C1C1C` | 15.95 : 1 | Pass AA (needs 4.5) | Reversed text (footer, dark panels) |
| White `#FFFFFF` | Ink `#1C1C1C` | 17.04 : 1 | Pass AA (needs 4.5) | Reversed text on Ink |
| Graphite `#8A877F` | Paper `#FAF7F2` | 3.36 : 1 | Pass AA (needs 3.0) | Data shapes for the other ten archetypes |
| Graphite `#8A877F` | White `#FFFFFF` | 3.59 : 1 | Pass AA (needs 3.0) | Data shapes on cards |
| Deep Red `#8C1D18` | Ink Blue `#1F4E79` | 1.05 : 1 | Same lightness: they differ by hue only. Never let color alone tell them apart | Top and second archetype marks next to each other |
| Graphite `#8A877F` | Paper `#FAF7F2` | 3.36 : 1 | Not recommended (3.36 is below 4.5) | Graphite used as TEXT (do not) |
| Deep Red `#8C1D18` | Ink `#1C1C1C` | 1.87 : 1 | Not recommended (1.87 is below 4.5) | Red on Ink (do not: use the one-color Paper logo on dark) |
| Ink Blue `#1F4E79` | Ink `#1C1C1C` | 1.97 : 1 | Not recommended (1.97 is below 4.5) | Ink Blue on Ink (do not) |
| Rule `#D9D6CF` | Paper `#FAF7F2` | 1.36 : 1 | Not recommended (1.36 is below 4.5) | Rule as anything that must be seen to understand the page (do not) |

Recommended pairs that fail: none
