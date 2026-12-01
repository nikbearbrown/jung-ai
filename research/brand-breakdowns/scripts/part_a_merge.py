"""Part A: merge the published wheels, Nina's board and the book's examples into one table.

Reads:  research/expert-mappings/published-wheels.csv, motivation-groups.csv,
        docs/archetype-system.md (Nina's board), docs/existing-material.md (the book's examples)
Writes: data/brand-source-assignments.csv   one row per (source, brand, archetype)
        data/brand-agreement.csv            one row per brand
        data/motivation-groupings.csv       one row per wheel, groups put in a canonical form
        data/part-a-summary.json            every count quoted in the README
No model calls. Standard library only.
"""
import csv, json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data")
REPO = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
A = ["Innocent", "Everyman", "Hero", "Rebel", "Explorer", "Sage", "Magician", "Lover", "Jester",
     "Caregiver", "Creator", "Ruler"]

def key(b):
    return re.sub(r"[^a-z0-9]", "", b.lower().replace("é", "e").replace("ä", "a"))

rows = []   # source_type, source_id, brand, archetype, qualifier
for r in csv.DictReader(open(os.path.join(REPO, "research/expert-mappings/published-wheels.csv"), encoding="utf-8")):
    rows.append(("wheel", r["source_id"], r["brand"], r["archetype"], r["note"]))

# Nina's board: the table in docs/archetype-system.md
for line in open(os.path.join(REPO, "docs/archetype-system.md"), encoding="utf-8"):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 4 and c[0] in A:
        for b in c[3].split(","):
            rows.append(("nina_board", "nina", b.strip(), c[0], ""))

# The book: the "Book's examples" column in docs/existing-material.md. Qualifiers (early, mature) kept.
for line in open(os.path.join(REPO, "docs/existing-material.md"), encoding="utf-8"):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 5 and (c[0] in A or c[0].startswith("Outlaw")):
        arch = "Rebel" if c[0].startswith("Outlaw") else c[0]
        for b in c[4].split(","):
            b = b.strip()
            q = ""
            m = re.match(r"(early|mature|original|the)\s+(.*)", b)
            if m and m.group(1) != "the":
                q, b = m.group(1), m.group(2)
            elif m:
                b = m.group(2)
            b = {"Lego": "LEGO"}.get(b, b)
            rows.append(("book", "book", b, arch, q))
# The book's extra era claim for Apple, from the disagreement table in the same file
rows.append(("book", "book", "Apple", "Ruler", "arguably now"))

with open(os.path.join(OUT, "brand-source-assignments.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source_type", "source_id", "brand", "archetype", "qualifier_or_note"])
    w.writerows(rows)

by = collections.defaultdict(list)
name = {}
for st, sid, b, a, q in rows:
    by[key(b)].append((st, sid, a, q))
    name.setdefault(key(b), b)

def fmt(counter):
    return "; ".join(f"{a} {n}" for a, n in sorted(counter.items(), key=lambda kv: (-kv[1], A.index(kv[0]))))

table = []
for k, items in by.items():
    wheels = [(sid, a) for st, sid, a, q in items if st == "wheel"]
    wc = collections.Counter(a for _, a in wheels)
    nina = [a for st, sid, a, q in items if st == "nina_board"]
    book = [(a + (f" ({q})" if q else "")) for st, sid, a, q in items if st == "book"]
    book_set = {a for st, sid, a, q in items if st == "book"}
    top = max(wc.items(), key=lambda kv: kv[1])[0] if wc else ""
    table.append({
        "brand": name[k],
        "wheel_sources": len(wheels),
        "wheel_archetypes": fmt(wc),
        "wheel_status": ("" if not wheels else "one wheel only" if len(wheels) == 1
                         else "unanimous" if len(wc) == 1 else "split"),
        "wheel_majority": top if wheels and len(wc) == 1 or wheels and sorted(wc.values())[-1] > sum(wc.values()) / 2 else ("" if not wheels else "no majority"),
        "wheel_source_ids": " ".join(sid for sid, _ in wheels),
        "nina_board": nina[0] if nina else "",
        "book": " / ".join(book),
        "wheels_vs_nina": ("" if not (wheels and nina) else "agree" if set(wc) == {nina[0]}
                           else "partly" if nina[0] in wc else "disagree"),
        "wheels_vs_book": ("" if not (wheels and book_set) else "agree" if set(wc) <= book_set and len(wc) == 1
                           else "partly" if set(wc) & book_set else "disagree"),
        "nina_vs_book": ("" if not (nina and book_set) else "agree" if book_set == {nina[0]}
                         else "partly" if nina[0] in book_set else "disagree"),
        "all_sources": len(wheels) + len(nina) + (1 if book_set else 0),
    })
table.sort(key=lambda r: (-r["wheel_sources"], -r["all_sources"], r["brand"].lower()))
with open(os.path.join(OUT, "brand-agreement.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(table[0].keys()))
    w.writeheader(); w.writerows(table)

# motivation groups: canonical form = four sorted triples
groups = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(REPO, "research/expert-mappings/motivation-groups.csv"), encoding="utf-8")):
    groups[r["source_id"]][frozenset(r["archetypes"].split(";"))] = r["group_as_printed"]
def canon(g):
    return " | ".join(sorted("+".join(sorted(s, key=A.index)) for s in g))
part = collections.Counter(canon(g) for g in groups.values())
MP = {  # Mark and Pearson's four groups as given in Spangenberg (2021), Table 1, "adapted from Mark and Pearson 2001".
        # The book itself was not opened for this research. See README Part B.
    "Provide structure to the world": frozenset(["Caregiver", "Creator", "Ruler"]),
    "Connection with others": frozenset(["Jester", "Everyman", "Lover"]),
    "Leave a mark on the world": frozenset(["Hero", "Rebel", "Magician"]),
    "Yearn for paradise": frozenset(["Innocent", "Explorer", "Sage"]),
}
with open(os.path.join(OUT, "motivation-groupings.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source_id", "mark_pearson_group_per_spangenberg_table_1", "archetypes", "label_as_printed", "same_three_as_mark_pearson"])
    for sid in sorted(groups):
        for mp, s in MP.items():
            lab = groups[sid].get(s)
            if lab:
                w.writerow([sid, mp, "+".join(sorted(s, key=A.index)), lab, "yes"])
        for s, lab in groups[sid].items():
            if s not in MP.values():
                w.writerow([sid, "", "+".join(sorted(s, key=A.index)), lab, "no"])
same_as_mp = [sid for sid, g in groups.items() if set(g) == set(MP.values())]

wb = [r for r in table if r["wheel_sources"]]
multi = [r for r in wb if r["wheel_sources"] >= 2]
generic = [r for r in csv.DictReader(open(os.path.join(REPO, "research/expert-mappings/published-wheels.csv"), encoding="utf-8"))]
summary = {
    "wheel_rows": len(generic),
    "wheel_sources": len({r["source_id"] for r in generic}),
    "wheel_rows_from_fashion_only_wheel_w10": sum(1 for r in generic if r["source_id"] == "w10"),
    "distinct_brands_on_wheels": len(wb),
    "brands_on_one_wheel_only": sum(1 for r in wb if r["wheel_sources"] == 1),
    "brands_on_two_or_more_wheels": len(multi),
    "unanimous_among_multi": sum(1 for r in multi if r["wheel_status"] == "unanimous"),
    "split_among_multi": [{"brand": r["brand"], "archetypes": r["wheel_archetypes"]} for r in multi if r["wheel_status"] == "split"],
    "most_repeated": [{"brand": r["brand"], "wheels": r["wheel_sources"], "archetypes": r["wheel_archetypes"]} for r in wb if r["wheel_sources"] >= 4],
    "nina_board_brands": sum(1 for r in table if r["nina_board"]),
    "book_brands": sum(1 for r in table if r["book"]),
    "brands_on_wheels_and_nina": sum(1 for r in table if r["wheels_vs_nina"]),
    "wheels_vs_nina": dict(collections.Counter(r["wheels_vs_nina"] for r in table if r["wheels_vs_nina"])),
    "wheels_vs_nina_not_agree": [{"brand": r["brand"], "wheels": r["wheel_archetypes"], "nina": r["nina_board"]} for r in table if r["wheels_vs_nina"] in ("partly", "disagree")],
    "brands_on_wheels_and_book": sum(1 for r in table if r["wheels_vs_book"]),
    "wheels_vs_book": dict(collections.Counter(r["wheels_vs_book"] for r in table if r["wheels_vs_book"])),
    "wheels_vs_book_not_agree": [{"brand": r["brand"], "wheels": r["wheel_archetypes"], "book": r["book"]} for r in table if r["wheels_vs_book"] in ("partly", "disagree")],
    "nina_vs_book": dict(collections.Counter(r["nina_vs_book"] for r in table if r["nina_vs_book"])),
    "nina_vs_book_not_agree": [{"brand": r["brand"], "nina": r["nina_board"], "book": r["book"]} for r in table if r["nina_vs_book"] in ("partly", "disagree")],
    "focus_brands": {b: next(({k: r[k] for k in ("wheel_sources", "wheel_archetypes", "wheel_source_ids", "nina_board", "book")} for r in table if r["brand"] == b), None) for b in ("Nike", "NASA", "Apple", "Dove")},
    "motivation_wheels_with_groups": len(groups),
    "motivation_partitions": [{"partition": p, "wheels": n} for p, n in part.most_common()],
    "motivation_same_partition_as_mark_pearson": sorted(same_as_mp),
    "motivation_labels_by_triple": {"+".join(sorted(s, key=A.index)): dict(collections.Counter(g[s] for g in groups.values() if s in g)) for s in {s for g in groups.values() for s in g}},
}
# how much the general wheels repeat each other: identical (brand, archetype) pairs between two wheels
pairs_by = collections.defaultdict(set)
for r in generic:
    if r["source_id"] != "w10":
        pairs_by[r["source_id"]].add((key(r["brand"]), r["archetype"]))
ids = sorted(pairs_by)
ov = sorted(((len(pairs_by[a] & pairs_by[b]), a, b) for i, a in enumerate(ids) for b in ids[i + 1:]), reverse=True)
summary["wheel_overlap"] = {
    "general_wheels": len(ids), "pairs_of_wheels": len(ov),
    "identical_assignments_between_two_wheels_max": {"count_of_12": ov[0][0], "wheels": [ov[0][1], ov[0][2]]},
    "identical_assignments_median": sorted(x[0] for x in ov)[len(ov) // 2],
    "pairs_of_wheels_sharing_6_or_more_of_12": sum(1 for x in ov if x[0] >= 6),
    "top_5": [{"wheels": [a, b], "identical_of_12": n} for n, a, b in ov[:5]],
    "splits_that_involve_the_fashion_wheel_w10": [b["brand"] for b in summary["split_among_multi"]
                                                  if "w10" in next(r["wheel_source_ids"] for r in table if r["brand"] == b["brand"])],
}
json.dump(summary, open(os.path.join(OUT, "part-a-summary.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(summary, indent=1, ensure_ascii=False))
