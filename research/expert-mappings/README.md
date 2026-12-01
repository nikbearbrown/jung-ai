# Published brand-archetype wheels, transcribed

Twelve published "brand archetype wheel" graphics, supplied as images by Nik Bear Brown on
30 November 2026, transcribed by hand into data. The images themselves are not in this repo
(they are other people's work and carry brand logos).

| File | What it holds |
|---|---|
| [published-wheels.csv](published-wheels.csv) | 177 brand-to-archetype assignments from 12 graphics (source ids `w02` to `w13`), covering 105 brands. `archetype_as_printed` keeps the source's wording; `archetype` maps it to the project's twelve (Outlaw → Rebel, Regular Guy → Everyman). |
| [motivation-groups.csv](motivation-groups.csv) | How ten of the graphics group the twelve into four. |

## What to know before using it

- **Origins are mostly unknown.** One graphic is marked ignytebrands.com (`w08`). The rest carry no
  readable source. Treat them as practitioner graphics in circulation, not as authorities.
- **They are not independent.** These wheels copy each other. Eight wheels putting Nike under Hero
  is not eight separate judgments.
- **One brand, one slice.** Every wheel assigns each brand to exactly one archetype. None shows a
  blend, which is the thing Jung AI is built to show.
- `w07` is cropped; its Ruler row was read from a partly visible logo. `w10` covers fashion houses
  only, and two logos in its Caregiver segment could not be read.
- Two more images were supplied and not transcribed here: a set of archetype cards with renamed
  archetypes and color palettes (marked melissabolton.com), and a table of archetypes by consumer
  category whose statistics carry no source.

## First counts

Brands that appear in several wheels, and how the wheels split:

| Brand | Wheels | Assigned to |
|---|---|---|
| Dove | 9 | Innocent 9 |
| Nike | 8 | Hero 8 |
| Rolex | 8 | Ruler 8 |
| Apple | 7 | Creator 7 |
| Disney | 7 | Magician 7 |
| IKEA | 5 | Everyman 5 |
| Harley-Davidson | 5 | Rebel 5 |
| Chanel | 4 | Lover 3, Ruler 1 |
| Dior | 3 | Lover 2, Hero 1 |
| National Geographic | 2 | Sage 1, Explorer 1 |

Apple is the clearest disagreement with the project's own sources: all seven wheels that show it
say Creator, Nina's board says Magician, and the Branding and AI book says Outlaw when early and
Magician when mature. NASA appears once, as Explorer.

**The four groups.** Nine of the ten wheels that show groups use the same four sets of three:
{Creator, Ruler, Caregiver}, {Innocent, Sage, Explorer}, {Rebel, Magician, Hero} and
{Everyman, Jester, Lover}. The names vary (structure or stability; spirituality, enlightenment or
discovery; legacy or mastery; connection or belonging). One wheel (`w03`) groups them differently.
The Jung AI wireframes list Independence, Mastery, Belonging and Stability with no archetypes
assigned; this is the grouping most likely meant.

Whether any of these assignments hold up against the brands' own text is tested in
[`../brand-breakdowns/`](../brand-breakdowns/).
