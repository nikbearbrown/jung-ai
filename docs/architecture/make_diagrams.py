"""Render the Jung AI architecture diagrams (standard library only)."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
P = {
    "ink":"#182729", "muted":"#40575A", "paper":"#F7F8F3", "steel":"#516667",
    "line":"#A4B4B1", "teal":"#136255", "teal_bg":"#E7F2EA", "white":"#FFFFFF",
    "rust":"#8A411E", "rust_bg":"#FFF1E1", "red":"#962940", "red_bg":"#FCECF0",
}

class Plate:
    def __init__(self, number, title, subtitle, desc, height=620):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" width="1200" height="{height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            '<defs>' + ''.join(
                f'<marker id="arrow-{c}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M 0 0 L 8 4 L 0 8 Z" fill="{P[c]}"/></marker>'
                for c in ('steel','teal','rust','red')) + '</defs>',
        ]
        self.box(0,0,1200,height,"paper",None,0)
        self.text(32,34,f"JUNG AI  /  ARCHITECTURE  /  {number}",15,"teal",700)
        self.text(32,77,title,37,"ink",700)
        self.text(32,108,subtitle,19)
        self.parts.append(f'<path d="M32 128 H1168" stroke="{P["line"]}"/>')

    def box(self,x,y,w,h,fill="white",stroke="line",r=10):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{P[fill]}" stroke="{P[stroke] if stroke else "none"}" stroke-width="1.5"/>')

    def text(self,x,y,s,size=18,c="muted",weight=400):
        self.parts.append(f'<text x="{x}" y="{y}" fill="{P[c]}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}">{escape(s)}</text>')

    def lines(self,x,y,items,size=18,c="muted",gap=24):
        for i,s in enumerate(items): self.text(x,y+gap*i,s,size,c)

    def card(self,x,y,w,h,heading,items,kind="white"):
        self.box(x,y,w,h,kind)
        self.text(x+14,y+29,heading,20,"ink",700)
        self.lines(x+14,y+56,items,17,gap=22)

    def group(self,x,y,w,h,label):
        self.box(x,y,w,h,"teal_bg","line",12)
        self.text(x+14,y+25,label,15,"teal",700)

    def arrow(self,path,c="steel",dashed=False):
        dash=' stroke-dasharray="7 6"' if dashed else ''
        self.parts.append(f'<path d="{path}" fill="none" stroke="{P[c]}" stroke-width="2.2"{dash} marker-end="url(#arrow-{c})"/>')

    def foot(self,y,headline,detail):
        self.box(32,y,1136,74,"teal_bg",None)
        self.text(48,y+28,headline,18,"teal",700)
        self.text(48,y+53,detail,17)

    def save(self,name):
        (OUT/name).write_text('\n'.join(self.parts+['</svg>','']),encoding='utf-8')

a=Plate("01","System map: two workflows",
    "Same 12 archetypes. Separate entry points and different implementation states.",
    "The reported path is pasted text to local n8n to a scored response. The proposed path is approved company content to shared intake, Jung AI scoring, and human review. The lexicon reports stay upstream.",570)
a.text(32,165,"REPORTED LOCAL PROTOTYPE  /  EXPORT NOT IN REPO",15,"rust",700)
a.card(32,181,230,95,"Pasted copy",["One submitted draft"],"rust_bg")
a.card(298,181,260,95,"Local n8n workflow",["Text-only model call"],"rust_bg")
a.card(595,181,270,95,"Copy score",["Results returned; Slack","reported in local prototype"],"rust_bg")
a.arrow("M262 228 H294","rust"); a.arrow("M558 228 H591","rust")
a.text(32,320,"PROPOSED COMPANY AUDIT  /  NOT IMPLEMENTED",15,"teal",700)
for x,w,h,t in [(32,225,"Approved content",["Company posts +","approved assets"]),(282,245,"Shared collection",["Social Media Agent adapters","and source receipts"]),(553,277,"Jung AI analysis",["Extract evidence and score","all 12 archetypes"]),(856,312,"Human review",["Check evidence and coverage;","decide whether to share"])]:
    a.card(x,336,w,109,h,t,"teal_bg")
for x1,x2 in [(257,278),(527,549),(830,852)]:a.arrow(f"M{x1} 390 H{x2}","teal")
a.foot(468,"Reuse the collectors, not the lexicon report.","Jung AI needs a new internal handoff for individual posts before upstream aggregation.")
a.save("01-system-map.svg")

a=Plate("02","Agent handoffs: source to report",
    "Each stage has a named output. One failed source does not become a zero.",
    "A human approves the run plan. Shared collection dispatches named sources and normalizes records. A proposed internal handoff sends eligible records to extraction and scoring. An evidence check and human reviewer control report release.",700)
a.card(32,155,244,96,"1  Operator",["Company, sources, dates,","caps and approval"])
a.group(302,147,584,140,"2  SHARED COLLECTION  /  EXISTING COMPONENTS")
a.card(317,184,252,87,"Collector dispatch",["Native items + receipts"])
a.card(603,184,266,87,"Normalize + deduplicate",["Eligible records + coverage"])
a.arrow("M276 213 H313"); a.arrow("M569 228 H599")
a.card(919,163,249,106,"Lexicon aggregate",["Existing upstream counts;","not a Jung AI input"])
a.arrow("M869 218 H915")
a.group(32,338,1136,158,"3  JUNG AI  /  PROPOSED ANALYSIS COMPONENTS")
a.arrow("M854 271 V314 H22 V426 H42","teal",True)
a.text(306,307,"Proposed internal handoff: validated post records + source receipts",16,"teal",700)
a.card(46,374,260,105,"Pattern Extractor",["Caption spans, image text,","visible cues + evidence IDs"])
a.card(334,374,250,105,"Archetype Scorer",["All 12 scores; reasons,","counterevidence or abstain"])
a.card(612,374,250,105,"Report Builder",["Compare like periods;","check gaps and denominators"])
a.card(891,374,260,105,"Human reviewer",["Inspect findings; accept,","revise or withhold"])
for x1,x2 in [(306,330),(584,608),(862,887)]:a.arrow(f"M{x1} 423 H{x2}","teal")
a.card(32,522,549,71,"Temporary failure",["Retry the affected source only; log attempts."],"rust_bg")
a.card(605,522,563,71,"Required source unavailable",["Withhold the planned comparison; report what is missing."],"red_bg")
a.foot(610,"The model does not collect or release content.","Operational alerts contain status and failure stage, not source content. No automated posting.")
a.save("02-agent-handoffs.svg")

a=Plate("03","Multimodal analysis: one post, three readings",
    "Keep caption and image evidence separate before interpreting the pair.",
    "Caption and approved image are extracted separately. The rubric reads the caption, the image and their combined message, then sends traceable evidence to the reviewer. Missing media is not negative evidence; account identity stays with provenance.",698)
a.card(32,162,245,157,"One normalized post",["Caption + approved image","Post and asset references","Media availability"])
a.card(316,155,250,102,"Caption evidence",["Quoted spans + offsets"])
a.card(316,274,250,108,"Image evidence",["OCR text and visible cues","with asset regions"])
a.arrow("M277 209 H312"); a.arrow("M277 285 H299 V327 H312")
a.group(600,144,568,252,"APPLY THE SAME VERSIONED 12-ARCHETYPE RUBRIC")
a.card(614,184,160,92,"Caption only",["Text reading"])
a.card(795,184,166,92,"Image only",["Visual reading"])
a.card(980,184,174,92,"Read the pair",["Both inputs,", "not an average"])
a.arrow("M566 213 H610","teal"); a.arrow("M566 303 H878 V280","teal")
a.arrow("M694 184 V178 H1050 V182","teal",True)
a.arrow("M961 231 H976","teal",True)
a.text(620,346,"Compare: reinforces  /  adds context  /  contrasts",17,"teal",700)
a.text(620,374,"Record evidence IDs, counterevidence and any abstention.",16)
a.arrow("M881 396 V433","teal")
a.card(600,437,568,102,"Reviewer packet",["Modality scores + paired rationale + sample coverage","Compare the intended archetype after evidence scoring."],"teal_bg")
a.card(32,438,534,101,"If the image is missing",["Keep the caption-only result.","Mark image and paired readings unassessed."],"rust_bg")
a.foot(578,"Company identity is provenance, not a shortcut to a score.","An ironic image may change the paired reading. A weak signal remains insufficient evidence.")
a.save("03-multimodal-analysis.svg")

a=Plate("04","Brand consistency: a second axis",
    "Use the same evidence, but ask two different questions about it.",
    "Approved drafts and published examples supply text and image features. Approved canon and peer examples go to a measured similarity path with a background comparison. Curated anchors go to a separate archetype interpretation path. Reviewers see the outputs side by side.",727)
a.card(32,158,331,111,"01  Approved content",["Draft or sampled post; caption,","image text and visual features"])
a.card(434,158,331,111,"02  Freeze the comparison",["Channel, format, language and era;","hold out independent examples"])
a.card(836,158,332,111,"03  Select references",["Own canon, peer and background","corpora, or archetype anchors"])
a.arrow("M363 213 H430","teal"); a.arrow("M765 213 H832","teal")
a.group(32,314,551,219,"AXIS A  /  MEASURE CORPUS SIMILARITY")
a.group(617,314,551,219,"AXIS B  /  INTERPRET ARCHETYPE")
a.card(46,353,523,84,"Own brand: how typical is it?",["Compare with held-out examples; show counts and rank."])
a.card(46,445,523,79,"Peer brands: does any stand out?",["Compare with category background; allow no clear match."])
a.card(631,353,523,84,"Curated anchors for all 12",["Read text, image and their combined meaning."])
a.card(631,445,523,79,"Evidence-backed interpretation",["Keep rationale, competing cues and insufficient evidence."])
a.arrow("M1000 269 V291 H307 V310","teal")
a.arrow("M1000 291 H902 V310","teal")
a.arrow("M307 533 V557 H543 V578","teal")
a.arrow("M902 533 V557 H658 V578","teal")
a.card(32,582,1136,109,"Human review: two results, no blended score",["Example: “This launch post resembles our canon, yet its humor reads more Jester than our intended Sage.”","The language model can explain observed differences; it does not set the similarity score or rewrite a peer’s voice."],"teal_bg")
a.save("04-brand-consistency.svg")

a=Plate("05","What ran in the worked assignments",
    "This is the saved local text workflow, not the proposed company audit.",
    "Assignment 3 collected and cleaned brand text. Assignment 4 ran a separate text scorer with a checked JSON handoff and saved reports. Results show output validity and limits on repeatability.",565)
a.group(32,154,1087,135,"ASSIGNMENT 3  /  RECORDED LOCAL COLLECTION")
a.card(48,188,297,85,"Public brand copy",["Home pages · App Store · RSS"])
a.card(384,188,305,85,"n8n + Python",["Collect, filter and deduplicate"])
a.card(729,188,374,85,"Saved corpus",["179 clean excerpts across 93 brands"])
a.arrow("M345 232 H380","teal"); a.arrow("M689 232 H725","teal")
a.group(32,313,1087,135,"ASSIGNMENT 4  /  RECORDED LOCAL TEXT SCORING")
a.card(48,347,297,85,"Selected saved excerpts",["Local copy-test webhook"])
a.card(384,347,305,85,"Three scoring steps",["Extract → score → coach if needed"])
a.card(729,347,374,85,"Saved results",["JSON handoffs, checks and report gallery"])
a.arrow("M1103 232 H1144 V301 H22 V391 H44","teal")
a.arrow("M345 391 H380","teal"); a.arrow("M689 391 H725","teal")
a.foot(469,"61/61 requests passed the contract; judgment was less stable.",
    "Across three readings, just 4 of 12 repeated texts kept both the top archetype and the label.")
a.save("05-tested-assignment-workflow.svg")
