"""One file, Slides/abc-progress.pptx, with two slides for paper 0005.

    slide 1   the three points A, B and C, with the questions each point answers
    slide 2   the eight abilities of a function, and the system steps around them

Run from the workspace's Code folder, with python-pptx added for this run only:
    cd Code && uv run --with python-pptx python ../papers/0005-storyboard-for-conversers/Code/make_progress_slide.py

Reads nothing; the text is written below from the author's wording of the three points (23 November 2026)
and the "Converser Function Types" doc. The paper's .gitignore keeps *.pptx out of git.
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUT_DIR = Path(__file__).resolve().parent.parent / "Slides"
OUT_DIR.mkdir(exist_ok=True)

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
INK = RGBColor(0x22, 0x2B, 0x36)
GREY = RGBColor(0x5B, 0x67, 0x70)
LIGHT = RGBColor(0xF3, 0xF5, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEAL = RGBColor(0x1F, 0x7A, 0x8C)
BLUE = RGBColor(0x2F, 0x5D, 0x9E)
PURPLE = RGBColor(0x6B, 0x4C, 0x9A)
STEEL = RGBColor(0x5B, 0x67, 0x70)
GREEN = RGBColor(0x2E, 0x7D, 0x32)
AMBER = RGBColor(0xB2, 0x6A, 0x00)
FONT = "Calibri"
DATE = "23 November 2026"


PRS = Presentation()
PRS.slide_width = Inches(13.333)
PRS.slide_height = Inches(7.5)


class Slide:
    def __init__(self, prs):
        self.prs = prs
        self.s = prs.slides.add_slide(prs.slide_layouts[6])

    def box(self, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE):
        sh = self.s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill is None:
            sh.fill.background()
        else:
            sh.fill.solid()
            sh.fill.fore_color.rgb = fill
        if line is None:
            sh.line.fill.background()
        else:
            sh.line.color.rgb = line
            sh.line.width = Pt(0.75)
        sh.shadow.inherit = False
        return sh

    def text(self, x, y, w, h, paragraphs, size=12, color=INK, bold=False, italic=False,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, shape=None, space_after=0):
        """Write text into a new text box, or into `shape`. `paragraphs` is a string or a list of strings."""
        if shape is None:
            shape = self.s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = shape.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.06)
        tf.margin_top = tf.margin_bottom = Inches(0.03)
        tf.vertical_anchor = anchor
        if isinstance(paragraphs, str):
            paragraphs = [paragraphs]
        for i, para in enumerate(paragraphs):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.space_after = Pt(space_after)
            r = p.add_run()
            r.text = para
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.italic = italic
            r.font.color.rgb = color
        return shape

    def pill(self, x, y, w, label, colour):
        p = self.box(x, y, w, 0.3, fill=colour, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        self.text(0, 0, 0, 0, label, size=11, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
                  anchor=MSO_ANCHOR.MIDDLE, shape=p)

    def title(self, title, subtitle):
        self.text(0.5, 0.28, 12.3, 0.7, title, size=28, color=NAVY, bold=True)
        self.text(0.5, 0.98, 12.3, 0.4, subtitle, size=14, color=GREY)

    def footer(self, line):
        self.text(0.5, 6.95, 12.3, 0.35, line, size=10, color=GREY)

    def notes(self, line):
        self.s.notes_slide.notes_text_frame.text = line



# ---------------------------------------------------------------- slide 1: A, B, C and their questions
points = [
    ("A", "Abilities and their functions",
     "The types of ability a converser needs for its conversations. Functions are the instances of them.",
     [
         "What conversations should the converser be able to have?",
         "What type of ability does each one need: to sound a certain way, ask, calculate, look something up or return fixed text?",
         "Which functions in a project are instances of each ability?",
     ],
     "Settled", GREEN),
    ("B", "The structure of the prompt",
     "What the prompt that lists the abilities contains, and where each part came from.",
     [
         "What does the prompt that lists the abilities contain?",
         "In what order do its parts come?",
         "Where did each part come from: the storyboard, the builder's data or the code?",
     ],
     "Settled", GREEN),
    ("C", "Areas",
     "How an area is built from a list of abilities, and how they interact within and between areas.",
     [
         "Which abilities make up an area?",
         "How do they work together inside an area, over several turns?",
         "How does a person move into an area, out of it and between areas?",
     ],
     "Proposed", AMBER),
]

s1 = Slide(PRS)
s1.title("A storyboard writes down a converser's conversational requirements",
         "Three points, and the questions each one answers for a builder")
cw, gap, x0, y0, ch = 4.0, 0.15, 0.5, 1.65, 5.15
for i, (letter, title, body, questions, status, colour) in enumerate(points):
    x = x0 + i * (cw + gap)
    s1.box(x, y0, cw, ch, fill=LIGHT)
    circle = s1.box(x + 0.2, y0 + 0.2, 0.65, 0.65, fill=NAVY, shape=MSO_SHAPE.OVAL)
    s1.text(0, 0, 0, 0, letter, size=24, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
            anchor=MSO_ANCHOR.MIDDLE, shape=circle)
    s1.text(x + 0.95, y0 + 0.22, cw - 1.05, 0.6, title, size=18, color=NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    s1.text(x + 0.2, y0 + 1.0, cw - 0.4, 0.8, body, size=12, color=GREY)
    s1.box(x + 0.2, y0 + 1.85, cw - 0.4, 0.02, fill=NAVY)
    s1.text(x + 0.2, y0 + 1.95, cw - 0.4, 0.3, "Questions it answers", size=12, color=NAVY, bold=True)
    s1.text(x + 0.2, y0 + 2.3, cw - 0.4, 2.3, questions, size=13, color=INK, space_after=8)
    s1.pill(x + 0.25, y0 + ch - 0.5, 1.1, status, colour)
s1.footer("Examples come from Ask-Afya (cardiovascular risk) and the BSC AI Career Coach. "
          "The eight abilities are on the next slide. Status: working draft, " + DATE + ".")
s1.notes(
    "A. How the conversations a converser handles are split into functions, and the set of abilities the "
    "functions have. B. The structure of the prompt that lists the abilities: what it contains and where each "
    "part came from. C (proposed). How an area is defined from a list of abilities, and how the abilities "
    "interact within an area and between areas.")

# ---------------------------------------------------------------- slide 2: the abilities, as a separate file
abilities = [
    ("Change Context", "What must it know about the person?", "saves a state", TEAL),
    ("Wordalise", "How should it sound?", "internal data", BLUE),
    ("Clarification", "What can it say about one item?", "internal data", BLUE),
    ("Search & Summarise", "What if the answer is outside its data?", "external data", BLUE),
    ("Simulate", "What if one number changed?", "saves nothing", TEAL),
    ("Engage", "When should it ask instead of answer?", "replies with a question", PURPLE),
    ("Discuss Area", "Which subjects deserve several turns?", "stays on one topic", PURPLE),
    ("Instructions", "Which replies never vary?", "no model call", STEEL),
]
s2 = Slide(PRS)
s2.title("The eight abilities of a function",
         "Each ability answers a decision a builder makes about how the converser behaves")
legend = [("takes data in", TEAL), ("explains", BLUE), ("steers the conversation", PURPLE), ("fixed text", STEEL)]
lx = 0.55
for label, colour in legend:
    s2.box(lx, 1.55, 0.16, 0.16, fill=colour)
    s2.text(lx + 0.2, 1.47, 2.4, 0.3, label, size=11, color=GREY)
    lx += 0.4 + 0.09 * len(label) + 0.3
cw, ch, gap = 2.925, 1.95, 0.2
y0 = 1.95
for i, (name, question, tag, colour) in enumerate(abilities):
    col, row = i % 4, i // 4
    x = 0.5 + col * (cw + gap)
    y = y0 + row * (ch + 0.15)
    s2.box(x, y, cw, ch, fill=WHITE, line=colour)
    head = s2.box(x, y, cw, 0.7, fill=colour)
    s2.text(0, 0, 0, 0, name, size=16, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
            anchor=MSO_ANCHOR.MIDDLE, shape=head)
    s2.text(x + 0.1, y + 0.8, cw - 0.2, 0.75, question, size=14, color=INK, italic=True)
    s2.text(x + 0.1, y + ch - 0.45, cw - 0.2, 0.3, tag, size=12, color=colour, bold=True, align=PP_ALIGN.CENTER)
s2.text(0.5, 6.1, 12.3, 0.3, "System steps that run around the functions (not chosen by the router):",
        size=12, color=NAVY, bold=True)
steps = ["Route", "Gate", "Classify Stage", "Merge", "Guard"]
sw, sg = 2.3, 0.2
for i, label in enumerate(steps):
    chip = s2.box(0.5 + i * (sw + sg), 6.45, sw, 0.32, fill=LIGHT, line=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    s2.text(0, 0, 0, 0, label, size=11, color=NAVY, bold=True, align=PP_ALIGN.CENTER,
            anchor=MSO_ANCHOR.MIDDLE, shape=chip)
s2.footer("From the Converser Function Types doc. A function is one instance of an ability in a project and can carry "
          "more than one. Working draft, " + DATE + ".")
s2.notes(
    "Eight abilities of the functions a router chooses from: Change Context, Wordalise, Clarification, "
    "Search & Summarise, Simulate, Engage, Discuss Area, Instructions. Knowledge source (internal or external) "
    "separates Wordalise, Clarification and Search & Summarise. Five system steps run around the functions: "
    "Route, Gate, Classify Stage, Merge, Guard.")
out = OUT_DIR / "abc-progress.pptx"
PRS.save(out)
print("saved", out)


# ---------------------------------------------------------------- the same two slides as one HTML page
def hexc(c):
    return "#" + str(c)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


cols = ""
for letter, title, body, questions, status, colour in points:
    cols += (
        '<section class="col"><div class="head"><span class="dot">%s</span><h2>%s</h2></div>'
        '<p class="desc">%s</p><h3>Questions it answers</h3><ul>%s</ul>'
        '<span class="pill" style="background:%s">%s</span></section>'
        % (letter, esc(title), esc(body), "".join("<li>%s</li>" % esc(q) for q in questions), hexc(colour), status)
    )
cards = ""
for name, question, tag, colour in abilities:
    cards += (
        '<div class="card" style="border-color:%s"><div class="ch" style="background:%s">%s</div>'
        '<p class="q">%s</p><p class="tag" style="color:%s">%s</p></div>'
        % (hexc(colour), hexc(colour), esc(name), esc(question), hexc(colour), esc(tag))
    )
legend_html = "".join('<span><i style="background:%s"></i>%s</span>' % (hexc(c), esc(l)) for l, c in legend)
steps_html = "".join("<b>%s</b>" % esc(s) for s in steps)

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Paper 0005: the three points and the abilities</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root{--navy:#1F3A5F;--ink:#222B36;--grey:#5B6770;--light:#F3F5F8}
*{box-sizing:border-box}
html{font-size:calc(min(100vw, 100vh * 16 / 9) / 80)}
body{margin:0;background:#dfe3e8;font-family:Calibri,"Segoe UI",system-ui,sans-serif;color:var(--ink);
 padding:1.5rem 0 4rem}
.slide{display:block;position:relative;width:80rem;height:45rem;background:#fff;padding:2.2rem 3rem;
 margin:0 auto 2.5rem;box-shadow:0 0.3rem 1.5rem rgba(0,0,0,.18)}
h1{margin:0;font-size:2.4rem;color:var(--navy)} .sub{margin:.35rem 0 0;font-size:1.05rem;color:var(--grey)}
.foot{position:absolute;left:3rem;right:3rem;bottom:1.1rem;font-size:.75rem;color:var(--grey)}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1.9rem;height:31.2rem}
.col{background:var(--light);padding:1.2rem 1.3rem;position:relative}
.head{display:flex;align-items:center;gap:1rem;min-height:4rem}
.dot{flex:none;width:3.9rem;height:3.9rem;border-radius:50%;background:var(--navy);color:#fff;font-size:2rem;
 font-weight:700;display:flex;align-items:center;justify-content:center}
h2{margin:0;font-size:1.5rem;color:var(--navy)} .desc{margin:1rem 0 0;font-size:1rem;color:var(--grey);min-height:3.4rem}
h3{margin:1.2rem 0 .6rem;font-size:1rem;color:var(--navy);border-top:.12rem solid var(--navy);padding-top:.9rem}
ul{margin:0;padding:0;list-style:none} li{font-size:1.1rem;margin:0 0 .75rem;line-height:1.25}
.pill{position:absolute;left:1.5rem;bottom:1.3rem;color:#fff;font-weight:700;font-size:.9rem;padding:.25rem 1.1rem;border-radius:.4rem}
.legend{display:flex;gap:2.2rem;margin:1.1rem 0 .7rem;font-size:.95rem;color:var(--grey)}
.legend i{display:inline-block;width:1rem;height:1rem;margin-right:.45rem;vertical-align:-.15rem}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2rem 1.2rem}
.card{border:.1rem solid;background:#fff;height:12.2rem;display:flex;flex-direction:column}
.ch{color:#fff;font-weight:700;font-size:1.3rem;text-align:center;padding:1.05rem .5rem}
.q{margin:1rem 1rem 0;font-style:italic;font-size:1.2rem;line-height:1.25;flex:1}
.tag{margin:0 0 .9rem;text-align:center;font-weight:700;font-size:1rem}
.stepsl{margin:1.1rem 0 .5rem;font-weight:700;font-size:1rem;color:var(--navy)}
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:1.2rem}
.steps b{background:var(--light);border:.1rem solid var(--navy);border-radius:.5rem;color:var(--navy);text-align:center;
 padding:.45rem 0;font-size:1rem}
nav{position:fixed;bottom:.8rem;right:1rem;font-size:.9rem;color:#445}
nav button{font:inherit;margin-left:.4rem;padding:.2rem .7rem;cursor:pointer}
nav{background:#fff;padding:.3rem .6rem;border-radius:.4rem;box-shadow:0 .1rem .6rem rgba(0,0,0,.2)}
@media print{body{background:#fff;padding:0}.slide{margin:0;box-shadow:none;page-break-after:always}nav{display:none}}
</style></head><body>
<div class="slide" id="s1">
<h1>A storyboard writes down a converser's conversational requirements</h1>
<p class="sub">Three points, and the questions each one answers for a builder</p>
<div class="cols">__COLS__</div>
<div class="foot">Examples come from Ask-Afya (cardiovascular risk) and the BSC AI Career Coach. The eight abilities are on the next slide. Status: working draft, __DATE__.</div>
</div>
<div class="slide" id="s2">
<h1>The eight abilities of a function</h1>
<p class="sub">Each ability answers a decision a builder makes about how the converser behaves</p>
<div class="legend">__LEGEND__</div>
<div class="grid">__CARDS__</div>
<p class="stepsl">System steps that run around the functions (not chosen by the router):</p>
<div class="steps">__STEPS__</div>
<div class="foot">From the Converser Function Types doc. A function is one instance of an ability in a project and can carry more than one. Working draft, __DATE__.</div>
</div>
<nav><span id="n">Page 1 of 2</span><button id="p">&larr; Page 1</button><button id="x">Page 2 &rarr;</button></nav>
<script>
var S=document.querySelectorAll('.slide');
function go(k){S[k].scrollIntoView({behavior:'smooth',block:'start'})}
function cur(){var y=window.scrollY+window.innerHeight/2,k=0;S.forEach(function(s,j){if(s.offsetTop<=y)k=j});return k}
document.getElementById('p').onclick=function(){go(0)};document.getElementById('x').onclick=function(){go(1)};
window.addEventListener('scroll',function(){document.getElementById('n').textContent='Page '+(cur()+1)+' of '+S.length});
document.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='PageDown')go(Math.min(S.length-1,cur()+1));
if(e.key==='ArrowLeft'||e.key==='PageUp')go(Math.max(0,cur()-1))});
</script></body></html>
"""
html = (PAGE.replace("__COLS__", cols).replace("__CARDS__", cards).replace("__LEGEND__", legend_html)
        .replace("__STEPS__", steps_html).replace("__DATE__", DATE))
html_out = OUT_DIR / "abc-progress.html"
html_out.write_text(html, encoding="utf-8")
print("saved", html_out)
