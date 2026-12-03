#!/usr/bin/env python3
"""Regenerates README.md and assets/ from profile.json. Standard library only:
    python3 customize/build.py

The README is a deck of four cards. Each card is one or more SVG "slices" placed
flush against each other; slices exist so that separate areas can be clickable.
Every card top draws the tail of the card before it, which creates the overlap."""
import html, json, pathlib
from lettering import text, width, wrap

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
A = ROOT / "assets"; A.mkdir(exist_ok=True)
P = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
I = json.loads((HERE / "data" / "icons.json").read_text(encoding="utf-8"))
esc = html.escape

INK, SOFT, IVORY = "#46394A", "#6C5D6A", "#FDF9F3"
# card theme: (surface top, surface bottom, accent pastel, deep accent for lettering)
BLUSH = ("#FCEFEC", "#FDF8F1", "#E9BFBE", "#9E5A66")
LAV   = ("#F1ECF6", "#FBF7F3", "#C8BBDD", "#6F5C8E")
SAGE  = ("#EDF1E6", "#FBF8F0", "#B6C6A6", "#596B48")
BLUE  = ("#E8F0F4", "#FAF7F2", "#B4CFDC", "#466679")
BEIGE = "#E6D6C0"

CSS = """
@keyframes bob{50%{transform:translateY(-9px)}}
@keyframes turn{50%{transform:rotate(24deg) scale(1.1)}}
@keyframes enter{from{transform:translateX(-14px)}}
@keyframes grow{from{transform:scale(.86)}}
@keyframes lift{0%,14%,100%{transform:none}5%{transform:translateY(-5px)}10%{transform:translateY(1px)}}
@keyframes pop{0%,12%,100%{transform:none}4%{transform:translateY(-5px) scale(1.06)}8%{transform:translateY(1px) scale(.99)}}
@keyframes burst{0%{opacity:0;transform:scale(.3)}5%{opacity:1}16%,100%{opacity:0;transform:scale(1.35)}}
@keyframes nudge{0%,14%,100%{transform:none}7%{transform:translateX(7px)}}
.bob{animation:bob 7s ease-in-out infinite}
.turn{animation:turn 9s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.enter{animation:enter .9s cubic-bezier(.2,.8,.3,1) both}
.lift{animation:lift 9s ease-in-out infinite}
.grow{animation:grow 1s cubic-bezier(.3,1.5,.5,1) both;transform-box:fill-box;transform-origin:center}
.pop{animation:pop 9s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.burst{animation:burst 7s ease-out infinite both;transform-box:fill-box;transform-origin:center}
.nudge{animation:nudge 5s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.burst{opacity:0}.ph{opacity:0}.ph0{opacity:1}}
"""

def save(name, w, h, body, label, css=""):
    (A / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}"><title>{esc(label)}</title><style>{CSS}{css}</style>{body}</svg>', encoding="utf-8")

def anim(cls, body, delay=0):
    """Wrap in its own group so CSS transforms never override SVG positioning."""
    return f'<g class="{cls}" style="animation-delay:{delay}s">{body}</g>'

def bloom(x, y, c, r, delay=0):
    petals = "".join(f'<ellipse cy="{-r}" rx="{r*.6}" ry="{r}" fill="{c}" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return f'<g transform="translate({x} {y})">{anim("turn", petals + f"<circle r=\'{r*.45}\' fill=\'#F4E2B8\'/>", delay)}</g>'

def burst(x, y, c, delay, r=26):
    rays = "".join(f'<path d="M0 {-r*.55}V{-r}" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return f'<g transform="translate({x} {y})" stroke="{c}" stroke-width="3" stroke-linecap="round">{anim("burst", rays, delay)}</g>'

# ---------------------------------------------------------------- card shell
M = 14  # side margin that leaves room for the shadow

def slab(W,H,theme,uid,top,bottom,prev=None,number="",tab=""):
    c1,c2,acc,deep=theme
    x=14; y=26 if top else -30; end=H-12 if bottom else H+30
    o=[]
    if top:
        o.append(f'<rect x="34" y="4" width="{W-68}" height="90" rx="25" fill="{prev[0] if prev else LAV[0]}" stroke="{prev[2] if prev else LAV[2]}"/>')
    o.append(f'<defs><linearGradient id="g{uid}" x2="1" y2="1"><stop stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>')
    o.append(f'<rect x="{x}" y="{y+5}" width="{W-28}" height="{end-y}" rx="28" fill="#B7A49D" opacity=".13"/><rect x="{x}" y="{y}" width="{W-28}" height="{end-y}" rx="28" fill="url(#g{uid})" stroke="{acc}"/><rect x="{x+12}" y="{y+12}" width="{W-52}" height="{end-y-24}" rx="20" fill="none" stroke="{acc}" stroke-opacity=".55"/>')
    if top: o.append(text(60,66,number+"  /  "+tab.upper(),14,"m",deep,spacing=2))
    return "".join(o)

def title(x, y, s, size, deep, acc):
    return anim("enter", text(x, y, s, size, "h") + f'<path d="M{x+2} {y+20}q22-9 44 0t44 0" fill="none" stroke="{acc}" stroke-width="3.5" stroke-linecap="round"/>', .1)

def para(x, y, s, size, maxw, lead, fill=SOFT, cls="b", anchor="start"):
    lines = wrap(s, size, maxw, cls)
    return "".join(text(x, y + i * lead, l, size, cls, fill, anchor) for i, l in enumerate(lines)), y + len(lines) * lead

# ---------------------------------------------------------------- card 1: about
ABOUT = ["I study Computer Science and Engineering, specialising in AI and ML, at SR University.",
         "What I enjoy most is making a model do something you can see: a sentence that becomes sign language, a slow query that explains itself, a scan a network learns to read."]
PHRASES = ["AI and machine learning", "generative AI and agents", "full-stack web apps"]

def garden():
    """A little arch window with a plant that blooms into a tiny network."""
    o = ['<path d="M0 300V120a110 110 0 0 1 220 0v180z" fill="#E7EFF2" stroke="#E6D6C0" stroke-width="2"/>',
         '<path d="M13 300V122a97 97 0 0 1 194 0v178" fill="none" stroke="#fff" stroke-width="2"/>',
         anim("bob", '<circle cx="156" cy="76" r="22" fill="#F7E3C2"/>', -3),
         '<g fill="none" stroke="#A9BB98" stroke-width="2.5"><path d="M110 254V212M110 212Q110 180 70 168M110 212Q110 176 152 160M70 168Q70 130 48 112M70 168Q74 128 110 108M152 160Q150 126 110 108M152 160Q172 130 172 112"/></g>',
         '<g fill="#B6C6A6"><ellipse cx="89" cy="199" rx="6" ry="14" transform="rotate(-50 89 199)"/><ellipse cx="134" cy="192" rx="6" ry="14" transform="rotate(50 134 192)"/></g>',
         '<circle cx="70" cy="168" r="8" fill="#B4CFDC"/><circle cx="152" cy="160" r="8" fill="#B4CFDC"/><circle cx="110" cy="212" r="8" fill="#C8BBDD"/>']
    for i, (x, y, c, r) in enumerate([(48, 110, "#E9BFBE", 11), (110, 105, "#C8BBDD", 13), (172, 110, "#E9BFBE", 10)]):
        o.append(anim("grow", bloom(x, y, c, r, -2 * i), .5 + .25 * i))
    o.append('<path d="M76 258h68l-9 42H85z" fill="#DDB6A8"/><rect x="70" y="250" width="80" height="12" rx="6" fill="#EAC9BC"/><path d="M-6 300h232" stroke="#E6D6C0" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)

def rotating(x, y, size, anchor, deep):
    """Phrases slide up one after another."""
    n, T = len(PHRASES), 10.5
    css = "@keyframes ph{0%{opacity:0;transform:translateY(16px)}4%,30%{opacity:1;transform:none}34%,100%{opacity:0;transform:translateY(-16px)}}.ph{opacity:0;animation:ph 10.5s ease-in-out infinite both}"
    return "".join(f'<g class="ph ph{i}" style="animation-delay:{i*T/n - 1.5}s">{text(x, y, p, size, "i", deep, anchor)}</g>' for i, p in enumerate(PHRASES)), css

def about(narrow):
    name = P["name"].strip() or "Your Name"
    th = BLUSH
    if not narrow:
        W, H = 900, 500
        size = min(60, 500 / width(name, 1, "h"))
        b = slab(W, H, th, "a", True, True, None, "01", "About me")
        b += anim("enter", text(62, 112, "Hello, I’m", 25, "i", th[3]), 0) + title(60, 175, name, size, th[3], th[2])
        y = 235
        for k, s in enumerate(ABOUT):
            t, y = para(62, y, s, 18.5, 500, 31); b += anim("enter", t, .3 + .2 * k); y += 15
        b += text(62, 450, "Currently curious about", 15, "m", SOFT)
        r, css = rotating(62 + width("Currently curious about", 15, "m") + 12, 451, 22, "start", th[3]); b += r
        b += f'<g transform="translate(610 100)">{anim("grow", garden(), .2)}</g>'
        b += bloom(838, 150, LAV[2], 9, -1) + bloom(586, 480, SAGE[2], 8, -4) + burst(832, 232, th[2], 1.5)
    else:
        W = 480
        size = min(48, 390 / width(name, 1, "h"))
        content = anim("enter", text(240, 462, "Hello, I’m", 26, "i", th[3], "middle"), 0)
        content += anim("enter", text(240, 520, name, size, "h", INK, "middle"), .1)
        y = 574
        for k, s in enumerate(ABOUT):
            t, y = para(240, y, s, 20, 390, 32, anchor="middle"); content += anim("enter", t, .3 + .2 * k); y += 14
        content += text(240, y + 20, "Currently curious about", 17, "m", SOFT, "middle")
        r, css = rotating(240, y + 58, 26, "middle", th[3]); content += r
        H = int(y + 90)
        b = slab(W, H, th, "a", True, True, None, "01", "About me") + f'<g transform="translate(130 120)">{anim("grow", garden(), .2)}</g>' + content
        b += bloom(70, 190, LAV[2], 10, -1) + bloom(412, 330, SAGE[2], 9, -4) + burst(400, 175, th[2], 1.5)
    save(f"1-about{'-m' if narrow else ''}.svg", W, H, b, "About me. " + " ".join(ABOUT), css)

# ---------------------------------------------------------------- card 2: skills
SKILLS = [("Languages", [("Python","python"),("Java","openjdk"),("JavaScript","javascript"),("SQL",None)]),
          ("AI and GenAI", [("PyTorch","pytorch"),("TensorFlow","tensorflow"),("Keras","keras"),("Hugging Face","huggingface"),("LangChain","langchain"),("LangGraph","langgraph")]),
          ("Web", [("React","react"),("Node.js","nodedotjs"),("Express","express"),("FastAPI","fastapi"),("Three.js","threedotjs")]),
          ("Data and cloud", [("MongoDB","mongodb"),("PostgreSQL","postgresql"),("Docker","docker"),("Kubernetes","kubernetes"),("AWS",None),("Linux","linux"),("Git","git")])]
TILE = [BLUSH, LAV, SAGE, BLUE]

def pill(x, y, label, icon, th, fs, delay):
    h = fs * 2.35
    w = width(label, fs, "m") + fs * 3.2
    mark = (f'<path transform="translate({x+fs*.9} {y+(h-fs*1.15)/2}) scale({fs*1.15/24:.4f})" d="{I[icon]}" fill="{th[3]}"/>' if icon
            else f'<circle cx="{x+fs*1.45}" cy="{y+h/2}" r="{fs*.34}" fill="{th[3]}"/>')
    body = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff" fill-opacity=".85" stroke="{th[2]}" stroke-width="1.5"/>{mark}' + text(x + fs * 2.4, y + h / 2 + fs * .36, label, fs, "m")
    return anim("pop", body, delay), w, h

def skills(narrow):
    th = LAV
    W = 480 if narrow else 900
    fs = 17 if narrow else 15.5
    b, y, n = "", 262 if narrow else 170, 0
    for gi, (group, items) in enumerate(SKILLS):
        t = TILE[gi]
        left = 40 if narrow else 262
        right = W - 36
        px, py = left, y + (36 if narrow else 0)
        row = []
        for label, icon in items:
            el, w, h = pill(0, 0, label, icon, t, fs, 0)
            if px + w > right:
                px, py = left, py + h + 12
            row.append(pill(px, py, label, icon, t, fs, round(1 + n * .17, 2))[0])
            px += w + 10; n += 1
        end = py + fs * 2.35
        b += f'<rect x="30" y="{y-16}" width="{W-60}" height="{end-y+32}" rx="24" fill="{t[0]}" stroke="{t[2]}" stroke-opacity=".7"/>'
        b += text(50 if narrow else 58, y + (14 if narrow else 26), group, 22, "i", t[3]) + "".join(row)
        y = end + 48
    H = int(y - 4)
    head = title(40 if narrow else 60, 112, "Technical skills", 38 if narrow else 44, th[3], th[2])
    deco = bloom(W - 70, 158, BLUSH[2], 12) + bloom(W - 112, 194, SAGE[2], 7, -3) + burst(W - 70, 158, th[2], 2, 34)
    save(f"2-skills{'-m' if narrow else ''}.svg", W, H, slab(W, H, th, "s", True, True, BLUSH, "02", "Toolkit") + head + b + deco,
         "Technical skills. " + " ".join(f"{g}: {', '.join(l for l, _ in it)}." for g, it in SKILLS))

# ---------------------------------------------------------------- card 3: projects
PROJECTS = [
 ("motion_s", "motion", "Motion-S", "Type a sentence and watch a 3D avatar sign it. A Transformer turns text into motion, animated in real time.", "Python · PyTorch · Transformers · FastAPI · React · Three.js", LAV),
 ("sql_agent", "sql", "Agentic SQL Optimizer", "An agent that thinks, acts and observes: it reads your schema, spots the bottleneck and explains a better query.", "FastAPI · PostgreSQL · LangGraph · LangChain · Groq", BLUE),
 ("brain_tumor", "brain", "Brain Tumor Classification", "Four deep learning architectures compared on MRI scans, reaching 88.8% test accuracy.", "Python · TensorFlow · Keras", BLUSH)]

def art(kind, th):
    c = th[3]
    g = f'<g fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
    if kind == "motion":
        css_body = f'<circle cy="-30" r="11"/><path d="M0-17V18M-14 44L0 18l14 26M0-6L-18 8-32-2"/>'
        wave = f'<g class="wave"><path d="M0-6L20-12 28-36"/></g>'
        return g + css_body + wave + "</g>"
    if kind == "sql":
        db = '<ellipse cy="-26" rx="30" ry="11"/><path d="M-30-26v50c0 15 60 15 60 0v-50M-30-1c0 15 60 15 60 0"/>'
        return g + db + "</g>" + anim("bob", f'<circle cx="28" cy="24" r="15" fill="{IVORY}" stroke="{c}" stroke-width="3"/><path d="M21 24l5 5 9-10" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')
    scan = '<rect x="-40" y="-40" width="80" height="80" rx="18"/><ellipse rx="23" ry="28"/><path d="M0-28v56M-15-8q7 6 15 0M0 10q8 6 15 0"/>'
    return g + scan + "</g>" + f'<g class="scan"><path d="M-34 0h68" stroke="{th[2]}" stroke-width="4" stroke-linecap="round"/></g>'

PCSS = "@keyframes wave{50%{transform:rotate(18deg)}}.wave{animation:wave 1.8s ease-in-out infinite;transform-origin:0 -6px}@keyframes scan{0%,100%{transform:translateY(-27px)}50%{transform:translateY(27px)}}.scan{animation:scan 5s ease-in-out infinite}"

def projects(narrow):
    th = SAGE
    W = 480 if narrow else 900
    s = "-m" if narrow else ""
    H = 216 if narrow else 150
    b = slab(W, H, th, "ph", True, False, LAV, "03", "Projects")
    b += title(40 if narrow else 60, 166 if narrow else 112, "Three favourites", 38 if narrow else 44, th[3], th[2])
    b += bloom(W - 66, 156, BLUE[2], 11) + burst(W - 66, 156, th[2], 1, 32)
    save(f"3-head{s}.svg", W, H, b, "Featured projects: three favourites")
    for i, (key, kind, name, desc, stack, t) in enumerate(PROJECTS):
        url = P["project_links"].get(key, "").strip()
        last = i == len(PROJECTS) - 1
        action = "Explore the repository" if url else "Repository link coming soon"
        if not narrow:
            tx, maxw = 232, 590
            lines = wrap(desc, 17.5, maxw); stack_lines = wrap(stack, 14.5, maxw, "m")
            ih = 84 + len(lines) * 29 + len(stack_lines) * 22 + 62
            H = ih + (30 if last else 20)
            inner = f'<rect x="38" y="8" width="824" height="{ih}" rx="26" fill="#7C5F6B" opacity=".07" transform="translate(0 6)"/>'
            inner += f'<rect x="38" y="8" width="824" height="{ih}" rx="26" fill="{IVORY}" stroke="{t[2]}" stroke-width="1.5"/>'
            inner += f'<rect x="54" y="24" width="150" height="{ih-32}" rx="20" fill="{t[0]}"/>'
            inner += f'<g transform="translate(129 {8+ih/2})">{anim("pop", art(kind, t), i * 1.2)}</g>'
            inner += text(tx, 62, name, 29, "h")
            y = 100
            for l in lines: inner += text(tx, y, l, 17.5, "b", SOFT); y += 29
            y += 8
            for l in stack_lines: inner += text(tx, y, l, 14.5, "m", t[3]); y += 22
            y += 20
        else:
            tx, maxw = 62, 356
            nsize = min(31, maxw / width(name, 1, "h"))
            lines = wrap(desc, 19, maxw); stack_lines = wrap(stack, 16, maxw, "m")
            ih = 226 + len(lines) * 31 + len(stack_lines) * 25 + 66
            H = ih + (30 if last else 20)
            inner = f'<rect x="36" y="8" width="408" height="{ih}" rx="26" fill="{IVORY}" stroke="{t[2]}" stroke-width="1.5"/>'
            inner += f'<rect x="52" y="24" width="376" height="124" rx="20" fill="{t[0]}"/><g transform="translate(240 86)">{anim("pop", art(kind, t), i * 1.2)}</g>'
            inner += text(tx, 196, name, nsize, "h")
            y = 238
            for l in lines: inner += text(tx, y, l, 19, "b", SOFT); y += 31
            y += 10
            for l in stack_lines: inner += text(tx, y, l, 16, "m", t[3]); y += 25
            y += 22
        fs = 18 if narrow else 17
        inner += text(tx, y, action, fs, "i", t[3] if url else SOFT)
        if url:
            inner += anim("nudge", text(tx + width(action, fs, "i") + 10, y, "→", fs + 2, "m", t[3]), i)
        inner += burst(W - 80, 46, t[2], 2 + i * 2, 22) + bloom(W - 80, 46, t[2], 7, -i * 3)
        save(f"3-{key.replace('_','-')}{s}.svg", W, H, slab(W, H, th, f"p{i}", False, False) + anim("lift", inner, 1 + 1.4 * i),
             f"{name}. {desc} Built with {stack.replace(' · ', ', ')}. {action}.", PCSS)

# ---------------------------------------------------------------- card 4: connect
def contacts():
    u = P["github_username"].strip()
    c = [("github", "GitHub", f"https://github.com/{u}" if u else "", LAV),
         ("linkedin", "LinkedIn", P["linkedin_url"].strip(), BLUE),
         ("email", "Email", ("mailto:" + P["email"].strip()) if P["email"].strip() else "", BLUSH)]
    if P["portfolio_url"].strip():
        c.append(("portfolio", "Portfolio", P["portfolio_url"].strip(), SAGE))
    return c

GLYPH = {"linkedin": '<rect x="-15" y="-15" width="30" height="30" rx="7"/><path d="M-7-1v9M-7-7v.1M1 8V-1M1 3q1-5 7-3v8"/>',
         "email": '<rect x="-17" y="-12" width="34" height="24" rx="5"/><path d="M-15-9L0 3l15-12"/>',
         "portfolio": '<circle r="15"/><path d="M-15 0h30M0-15q-16 15 0 30M0-15q16 15 0 30"/>'}

def connect(narrow):
    th = ("#F6EDE0", "#FBF6EF", BEIGE, "#8A6747")
    W = 480 if narrow else 900
    s = "-m" if narrow else ""
    H = 320 if narrow else 190
    b = slab(W, H, th, "ch", True, False, SAGE, "04", "Connect")
    b += title(40 if narrow else 60, 112, "Let’s connect", 38 if narrow else 44, th[3], th[2])
    msg = "Have an idea, a question or something to build together? Say hello."
    t, _ = para(42 if narrow else 62, 160, msg, 19 if narrow else 18, 390 if narrow else 700, 30); b += anim("enter", t, .3)
    b += bloom(W - 68, 100, BLUSH[2], 12) + bloom(W - 108, 130, LAV[2], 8, -3) + burst(W - 68, 100, th[2], 1.5, 34)
    save(f"4-head{s}.svg", W, H, b, "Let’s connect. " + msg)
    items = contacts(); n = len(items); sw = W / n; H = 150 if narrow else 142
    for i, (key, label, url, t) in enumerate(items):
        # each slice draws the full card, shifted, so the walls line up across slices
        shell = f'<g transform="translate({-i*sw} 0)">{slab(W, H, th, f"c{i}", False, True)}</g>'
        pad_l = 30 if i == 0 else 6
        pad_r = 30 if i == n - 1 else 6
        bw = sw - pad_l - pad_r; cx = pad_l + bw / 2
        icon = (f'<path transform="translate(-15 -15) scale(1.25)" d="{I["github"]}" fill="{t[3]}"/>' if key == "github"
                else f'<g fill="none" stroke="{t[3]}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{GLYPH[key]}</g>')
        btn = f'<rect x="{pad_l}" y="8" width="{bw}" height="92" rx="24" fill="{t[0]}" stroke="{t[2]}" stroke-width="1.5"/><g transform="translate({cx} 40)">{icon}</g>'
        btn += text(cx, 82, label, 18 if narrow else 19, "m", INK, "middle")
        save(f"4-{key}{s}.svg", round(sw, 3), H, shell + anim("pop", btn, i * .45), label if url else f"{label}: link coming soon")
    H = 92
    end = f'<g class="bob">{bloom(W/2, 40, BLUSH[2], 9)}</g>' + bloom(W/2 - 34, 46, SAGE[2], 6, -2) + bloom(W/2 + 34, 46, LAV[2], 6, -5)
    save(f"4-end{s}.svg", W, H, end, "")

# ---------------------------------------------------------------- README
def pic(base, alt, pct="100%"):
    return f'<picture><source media="(max-width: 600px)" srcset="./assets/{base}-m.svg"><img src="./assets/{base}.svg" width="{pct}" align="top" alt="{esc(alt)}"></picture>'

def link(url, inner):
    return f'<a href="{esc(url)}">{inner}</a>' if url else inner

def label_of(base):
    s = (A / f"{base}.svg").read_text(encoding="utf-8")
    return html.unescape(s.split("<title>")[1].split("</title>")[0])

def build():
    for f in A.glob("*.svg"): f.unlink()
    about(False); skills(False); projects(False); connect(False)
    # Compose four wide cards; preserve separate clickable project and contact links below their cards.
    import re
    def compose(name, parts, label):
        y=0; body=[]
        for base in parts:
            raw=(A/(base+".svg")).read_text(encoding="utf-8")
            h=float(re.search(r'height="([0-9.]+)"',raw).group(1))
            body.append(f'<svg x="0" y="{y}" width="900" height="{h}" viewBox="0 0 900 {h}">'+raw.split('</style>',1)[1].rsplit('</svg>',1)[0]+'</svg>'); y+=h
        save(name+".svg",900,y,"".join(body),label,PCSS)
    rows=[f'<img src="./assets/1-about.svg" width="100%" alt="{esc(label_of("1-about"))}">',f'<img src="./assets/2-skills.svg" width="100%" alt="{esc(label_of("2-skills"))}">']
    for base in ["3-head"]+["3-"+k.replace("_","-") for k,*_ in PROJECTS]:
        url=next((P["project_links"].get(k,"") for k,*_ in PROJECTS if base=="3-"+k.replace("_","-")),"")
        rows.append(link(url,f'<img src="./assets/{base}.svg" width="100%" alt="{esc(label_of(base))}">'))
    rows.append('<img src="./assets/4-head.svg" width="100%" alt="Connect with me">')
    items=contacts(); rows.append("".join(link(url,f'<img src="./assets/4-{k}.svg" width="{100/len(items):.2f}%" alt="{esc(label)}">') for k,label,url,_ in items))
    (ROOT/"README.md").write_text('<p align="center">'+"<br>".join(rows)+"</p>\n",encoding="utf-8")
    print("Built README and wide SVG cards")

if __name__ == "__main__": build()
