#!/usr/bin/env python3
"""Regenerates README.md and assets/ from profile.json. Standard library only.
Run from anywhere:  python3 customize/build.py
Blank fields in profile.json are simply left out, so no link is ever broken."""
import html, json, pathlib, re
from lettering import text as letters, width as measure

HERE = pathlib.Path(__file__).resolve().parent
ROOT, DATA = HERE.parent, HERE / "data"
A = ROOT / "assets"; A.mkdir(exist_ok=True)
P = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
I = json.loads((DATA / "icons.json").read_text(encoding="utf-8"))
esc = html.escape

IVORY, CREAM, INK, SOFT = "#FBF7F0", "#F5EDE1", "#4A3F4B", "#7A6B76"
BLUSH, SAGE, LAV, BLUE, BEIGE = "#EBC8C6", "#B7C4AA", "#C9BFD9", "#C3D6E0", "#E8DCCB"
ROSE, MOSS, PLUM, SLATE = "#A8676F", "#657555", "#75648F", "#547283"

MOTION = "@keyframes float{50%{transform:translateY(-7px)}}@keyframes sway{50%{transform:rotate(3deg)}}@keyframes glow{50%{opacity:.35}}.f{animation:float 7s ease-in-out infinite}.f2{animation:float 9s ease-in-out -3s infinite}.w{animation:sway 8s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}.g{animation:glow 5s ease-in-out infinite}@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def svg(name, w, h, body, label, css=""):
    (A / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}"><title>{esc(label)}</title><style>{css}</style>{body}</svg>', encoding="utf-8")

def text(x, y, s, size, cls="n", fill=INK, anchor="start", spacing=0):
    return letters(x, y, s, size, cls, fill, anchor, spacing)

def flower(x, y, c, r=9, cls="f"):
    petals = "".join(f'<ellipse cy="{-r}" rx="{r*.62}" ry="{r}" fill="{c}" transform="rotate({a})"/>' for a in range(0, 360, 72))
    return f'<g transform="translate({x} {y})"><g class="{cls}">{petals}<circle r="{r*.42}" fill="#F3E3BE"/></g></g>'

def illustration():
    """An arch window holding a plant whose blossoms are the nodes of a small neural network."""
    o = [f'<path d="M0 330V130a120 120 0 0 1 240 0v200z" fill="url(#arch)" stroke="{BEIGE}" stroke-width="2"/>',
         f'<path d="M14 330V132a106 106 0 0 1 212 0v198" fill="none" stroke="#fff" stroke-width="2" opacity=".8"/>',
         f'<circle class="f2" cx="170" cy="82" r="24" fill="#F6E4C8"/>', '<g class="w">']
    layers = [[(120, 238)], [(76, 188), (164, 180)], [(50, 120), (118, 128), (190, 126)]]
    for a, b in zip(layers, layers[1:]):
        for x, y in a:
            for u, v in b:
                o.append(f'<path d="M{x} {y}Q{x} {(y+v)/2} {u} {v}" fill="none" stroke="{SAGE}" stroke-width="2"/>')
    o.append(f'<path d="M120 278V238" stroke="{SAGE}" stroke-width="3"/>')
    for x, y, r in [(98, 216, -40), (146, 212, 40), (60, 155, -20), (182, 154, 25), (118, 180, 0)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="13" fill="{SAGE}" opacity=".75" transform="rotate({r} {x} {y})"/>')
    o += [f'<circle cx="76" cy="188" r="8" fill="{BLUE}"/><circle cx="164" cy="180" r="8" fill="{BLUE}"/><circle cx="120" cy="238" r="8" fill="{LAV}"/>',
          flower(50, 118, BLUSH, 11, "g0"), flower(118, 126, LAV, 12, "g0"), flower(190, 124, BLUSH, 10, "g0"), '</g>',
          f'<path d="M84 278h72l-9 46H93z" fill="#DDB9AA"/><rect x="78" y="270" width="84" height="12" rx="6" fill="#E7C9BC"/>',
          f'<path d="M0 330h240" stroke="{BEIGE}" stroke-width="3"/>']
    return "".join(o)

DEFS = f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{IVORY}"/><stop offset=".6" stop-color="#FAF1EC"/><stop offset="1" stop-color="#F0ECF4"/></linearGradient><linearGradient id="arch" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#E6EEF1"/><stop offset="1" stop-color="#F7E9E6"/></linearGradient></defs>'

PHRASES = ["AI/ML Developer", "Computer Science Student", "Python and Java Developer", "Building intelligent applications"]
def typing(x, y, size, anchor="start"):
    """CSS-only typewriter: each phrase is revealed letter by letter, held, then cleared."""
    n, slot, css, out = len(PHRASES), 4.0, "", []
    total = n * slot
    for k, ph in enumerate(PHRASES):
        width = measure(ph, size)
        left = x - width / 2 if anchor == "middle" else x
        s = k * slot
        pct = lambda t: f"{t/total*100:.3f}%"
        steps = len(ph)
        frames = [f"0%{{transform:scaleX(0)}}"]
        for j in range(steps + 1):
            frames.append(f"{pct(s + 1.5*j/steps + .001)}{{transform:scaleX({j/steps:.4f})}}")
        frames.append(f"{pct(s + 3.5)}{{transform:scaleX(1)}}")
        for j in range(8, -1, -1):
            frames.append(f"{pct(s + 3.5 + .45*(8-j)/8 + .002)}{{transform:scaleX({j/8})}}")
        frames.append("100%{transform:scaleX(0)}")
        css += f"@keyframes t{k}{{{''.join(frames)}}}#r{k}{{transform:scaleX({1 if k==0 else 0});transform-origin:{left}px 0;animation:t{k} {total}s step-end infinite}}"
        out.append(f'<clipPath id="c{k}"><rect id="r{k}" x="{left}" y="{y-size}" width="{width+3}" height="{size*1.45}"/></clipPath><g clip-path="url(#c{k})">{text(left, y, ph, size, "n", ROSE)}</g>')
    return "".join(out), css

def heroes():
    name = P["name"].strip() or "Your Name"
    label = f"{name}: B.Tech Computer Science and Engineering (AI and ML) at SR University. AI/ML developer, Python and Java developer, building intelligent applications."
    # desktop
    t, css = typing(56, 262, 21)
    size = min(66, int(540 / max(measure(name, 1, "s"), .1)))
    body = DEFS + f'<rect width="900" height="420" rx="28" fill="url(#bg)"/><rect x="14" y="14" width="872" height="392" rx="20" fill="none" stroke="{BEIGE}"/>'
    body += text(58, 80, "A DEVELOPER’S JOURNAL", 12, "n", MOSS, spacing=3.5)
    body += text(54, 155, name, size, "s")
    body += text(56, 195, "B.Tech CSE (AI & ML) · SR University · 2023–2027", 17, "n", SOFT)
    body += f'<path d="M56 220h60" stroke="{BLUSH}" stroke-width="3" stroke-linecap="round"/>' + t
    body += text(56, 320, "Teaching models to read MRI scans,", 28, "i") + text(56, 354, "SQL queries and sign language.", 28, "i")
    body += f'<g transform="translate(610 54)">{illustration()}</g>'
    body += flower(585, 100, LAV, 7, "f2") + flower(868, 255, BLUSH, 6) + flower(530, 385, SAGE, 5, "f2")
    svg("hero.svg", 900, 420, body, label, css + MOTION)
    # phone
    t, css = typing(240, 548, 24, "middle")
    size = min(62, int(420 / max(measure(name, 1, "s"), .1)))
    m = "middle"
    body = DEFS + '<rect width="480" height="720" rx="28" fill="url(#bg)"/>'
    body += f'<g transform="translate(120 36)">{illustration()}</g>'
    body += text(240, 440, name, size, "s", INK, m)
    body += text(240, 478, "B.Tech CSE (AI & ML) · SR University", 19, "n", SOFT, m) + text(240, 504, "2023–2027", 19, "n", SOFT, m) + t
    body += text(240, 624, "Teaching models to read MRI scans,", 28, "i", INK, m) + text(240, 662, "SQL queries and sign language.", 28, "i", INK, m)
    body += flower(70, 130, LAV, 9, "f2") + flower(415, 300, BLUSH, 8)
    svg("hero-mobile.svg", 480, 720, body, label, css + MOTION)

def heading(file, title, note, c, dot):
    body = f'<rect x="1" y="1" width="878" height="86" rx="22" fill="{IVORY}" stroke="{c}"/>' + flower(46, 44, c, 10, "w") + text(78, 56, title, 38, "s") + text(850, 53, note, 22, "i", dot, "end")
    svg(file, 880, 88, body, title, MOTION)
    small = f'<rect x="1" y="1" width="478" height="76" rx="20" fill="{IVORY}" stroke="{c}"/>' + flower(40, 39, c, 9, "w") + text(70, 50, title, 34, "s")
    svg(file.replace(".svg", "-mobile.svg"), 480, 78, small, title, MOTION)

def card(file, num, title, sub, c, ink, motif):
    body = f'<rect width="880" height="132" rx="22" fill="{c}" opacity=".42"/><rect width="880" height="132" rx="22" fill="{IVORY}" opacity=".35"/>'
    body += f'<rect x="1" y="1" width="878" height="130" rx="21" fill="none" stroke="{c}" stroke-width="2"/>'
    body += text(34, 82, num, 46, "i", ink) + f'<path d="M100 32v68" stroke="{ink}" opacity=".3"/>'
    body += text(126, 68, title, 39, "s") + text(127, 103, sub, 22, "i", ink)
    body += f'<g transform="translate(780 66)" fill="none" stroke="{ink}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle r="42" fill="{IVORY}" stroke="none"/><g class="f">{motif}</g></g>'
    # solid ivory base keeps the card readable in GitHub's dark mode
    svg(file, 880, 132, f'<rect width="880" height="132" rx="22" fill="{IVORY}"/>' + body, f"{title}: {sub}", MOTION)
    fit = lambda s, size, cls: min(size, round(432 / measure(s, 1, cls), 1))
    small = f'<rect width="480" height="136" rx="22" fill="{IVORY}"/><rect x="1" y="1" width="478" height="134" rx="21" fill="{c}" fill-opacity=".3" stroke="{c}" stroke-width="2"/>'
    small += text(24, 38, num, 26, "i", ink) + text(24, 83, title, fit(title, 36, "s"), "s") + text(24, 116, sub, fit(sub, 23, "i"), "i", ink)
    svg(file.replace(".svg", "-mobile.svg"), 480, 136, small, f"{title}: {sub}")

def chip(label, icon, c):
    fid = "chip-" + re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-") + ".svg"
    tw = measure(label, 13)
    w = round(tw + 52)
    mark = f'<path transform="translate(14 9) scale(.6667)" d="{I[icon]}" fill="{INK}"/>' if icon else f'<circle cx="22" cy="17" r="5" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
    body = f'<rect x="1" y="1" width="{w-2}" height="32" rx="16" fill="{IVORY}"/><rect x="1" y="1" width="{w-2}" height="32" rx="16" fill="{c}" fill-opacity=".38" stroke="{c}" stroke-width="1.5"/>{mark}' + text(37, 22, label, 13)
    svg(fid, w, 34, body, label)
    return f'<img src="./assets/{fid}" height="34" alt="{esc(label)}">'

STACK = [
 ("Programming languages", BLUSH, [("Java","openjdk"),("Python","python"),("JavaScript","javascript"),("SQL",None),("Bash","gnubash")]),
 ("AI and machine learning", LAV, [("Machine Learning",None),("Deep Learning",None),("Reinforcement Learning",None),("NLP",None),("PyTorch","pytorch"),("TensorFlow","tensorflow"),("Keras","keras")]),
 ("Generative AI", BLUE, [("Generative AI",None),("Hugging Face","huggingface"),("Transformers",None),("LangChain","langchain"),("LangGraph","langgraph"),("Groq",None)]),
 ("Web development", SAGE, [("HTML","html5"),("CSS","css"),("React","react"),("Node.js","nodedotjs"),("Express","express"),("FastAPI","fastapi"),("Three.js","threedotjs")]),
 ("Databases", BEIGE, [("MongoDB Atlas","mongodb"),("PostgreSQL","postgresql")]),
 ("Tools and platforms", BLUSH, [("Git","git"),("GitHub","github"),("Linux","linux"),("Docker","docker"),("Kubernetes","kubernetes"),("AWS",None),("Vercel","vercel"),("Render","render"),("Vitest","vitest")]),
]

def L(key): return P["links"].get(key, "").strip()
def linked(label, key): return f"[{label}]({L(key)})" if L(key) else label
def links(*pairs):
    s = [f'<a href="{esc(L(k))}">{t} ↗</a>' for t, k in pairs if L(k)]
    return ("\n\n" + " &nbsp;·&nbsp; ".join(s)) if s else ""
def img(file, alt): return f'<picture><source media="(max-width: 600px)" srcset="./assets/{file.replace(".svg", "-mobile.svg")}"><img src="./assets/{file}" width="100%" alt="{esc(alt)}"></picture>'
DIV = '\n<p align="center"><img src="./assets/divider.svg" width="100%" alt=""></p>\n'
def section(file, title): return f'{DIV}\n<h2>{img(file, title)}</h2>\n'

def contacts():
    user = P["github_username"].strip()
    items = []
    if P["linkedin_url"].strip(): items.append(("linkedin", "LinkedIn", P["linkedin_url"].strip(), BLUE))
    if user: items.append(("github", "GitHub", f"https://github.com/{user}", LAV))
    if P["email"].strip(): items.append(("email", "Email", "mailto:" + P["email"].strip(), BLUSH))
    if P["portfolio_url"].strip(): items.append(("portfolio", "Portfolio", P["portfolio_url"].strip(), SAGE))
    out = []
    for key, label, url, c in items:
        tag = chip(label, "github" if key == "github" else None, c)
        out.append(f'<a href="{esc(url)}">{tag}</a>')
    return ('<p align="center">\n  ' + "\n  ".join(out) + "\n</p>\n") if out else ""

def build():
    for f in A.glob("chip-*.svg"): f.unlink()
    heroes()
    svg("divider.svg", 880, 30, f'<path d="M20 15Q75 3 130 15T240 15T350 15T400 15M480 15Q505 3 530 15T640 15T750 15T860 15" fill="none" stroke="{SAGE}" stroke-width="1.6" stroke-dasharray="6 7" class="d"/>' + flower(440, 15, "#D9A9AC", 6, "g"),
        "Decorative divider", MOTION + "@keyframes dash{to{stroke-dashoffset:-130}}.d{animation:dash 12s linear infinite}")
    heading("h-about.svg", "About me", "a short introduction", BLUSH, ROSE)
    heading("h-toolkit.svg", "My toolkit", "what I build with", LAV, PLUM)
    heading("h-work.svg", "Selected work", "a small collection", SAGE, MOSS)
    heading("h-experience.svg", "Experience", "learning by doing", BLUE, SLATE)
    heading("h-recognition.svg", "Beyond the code", "wins, courses, community", BEIGE, ROSE)
    heading("h-rhythm.svg", "GitHub rhythm", "drawn from real activity", LAV, PLUM)
    heading("h-connect.svg", "Say hello", "let’s connect", BLUSH, ROSE)
    card("p-motion.svg", "01", "Motion-S", "Text to 3D sign language motion", LAV, PLUM, '<circle cy="-18" r="7"/><path d="M0-10V8M-20-12L-9-2 0-4 11-2 21-17M-11 24L0 8l11 16"/>')
    card("p-sql.svg", "02", "Agentic SQL Optimizer", "Think, act, observe, then rewrite the query", BLUE, SLATE, '<ellipse cy="-16" rx="19" ry="7"/><path d="M-19-16v32c0 9 38 9 38 0v-32M-19 0c0 9 38 9 38 0"/>')
    card("p-brain.svg", "03", "Brain Tumor Classification", "Four deep learning models, compared on MRI", BLUSH, ROSE, '<rect x="-22" y="-22" width="44" height="44" rx="10"/><ellipse rx="12" ry="15"/><path d="M0-15v30M-8-4q4 3 8 0M0 6q4 3 8 0"/>')
    card("p-skill.svg", "04", "Skill Gap Analyzer", "Learning paths shaped by Q-learning", SAGE, MOSS, '<path d="M-22 20h12V6H2V-8h12v-14h9"/><circle cx="-17" cy="-10" r="4"/>')

    toolkit = ""
    for title, c, items in STACK:
        toolkit += f'\n**{title}**\n\n<p>\n' + "\n".join(chip(l, i, c) for l, i in items) + "\n</p>\n"

    user = P["github_username"].strip()
    views = f'\n<p align="center"><img src="https://komarev.com/ghpvc/?username={user}&color=a8676f&style=flat&label=profile+views" alt="Profile view counter"></p>\n' if user and P.get("show_profile_views") else ""

    study = links(("Code", "studyspot_code"), ("Live site", "studyspot_site"))
    closing = '<p align="center"><img src="./assets/closing.svg" width="100%" alt="Learning in layers, building with care."></p>'
    svg("closing.svg", 880, 190, f'{DEFS}<rect width="880" height="190" rx="28" fill="url(#bg)"/>' + flower(95, 100, BLUSH, 16, "w") + flower(135, 135, LAV, 9, "f2") + flower(785, 85, LAV, 15, "w") + flower(742, 128, SAGE, 8)
        + text(440, 92, "Learning in layers,", 44, "i", INK, "middle") + text(440, 140, "building with care.", 44, "i", ROSE, "middle"),
        "Learning in layers, building with care.", MOTION)

    md = f'''<picture>
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile.svg">
  <img src="./assets/hero.svg" width="100%" alt="{esc(P["name"])}: Computer Science (AI and ML) student at SR University. AI/ML developer, Python and Java developer, building intelligent applications.">
</picture>

{contacts()}
{section("h-about.svg", "About me")}
I'm a Computer Science and Engineering student specialising in **AI & ML** at SR University (2023–2027, CGPA 8.8).

I like projects where a model has to do something you can actually see or use: turning a sentence into a signing 3D avatar, working out why a database query is slow, or comparing networks on MRI scans. I enjoy the full-stack side too, from REST APIs and authentication to tests and deployment.

Right now I'm interning in web development at Quantumnique Solutions and helping fellow undergraduates debug their way through programming as a teaching assistant.
{section("h-toolkit.svg", "My toolkit")}{toolkit}
**Foundations** &nbsp; Data Structures and Algorithms · Operating Systems · DBMS · Computer Networks

**Networking** &nbsp; Routing and Switching · VLANs · Subnetting · Network Security · Enterprise Network Automation
{section("h-work.svg", "Selected work")}
{img("p-motion.svg", "Motion-S: text to 3D sign language motion")}

A full-stack AI app that turns text into real-time 3D sign language animation.

- I built a Transformer encoder–decoder (positional encoding, attention) that generates motion token sequences from text.
- I engineered the data pipeline: tokenization, vocabulary mapping and padding to 4800 tokens, giving `[B, 4800, 513]` tensors for GPU training.
- I mapped predicted tokens to skeletal joint positions to animate a Three.js avatar, and deployed the app.

<sub>Python · PyTorch · Transformers · NLP · FastAPI · React · Three.js</sub>{links(("View repository", "motion_s"))}

<br>

{img("p-sql.svg", "Agentic AI system for SQL query debugging and optimization")}

An agent that debugs and optimizes SQL through autonomous think → act → observe cycles.

- I designed a multi-tool pipeline that detects sequential scans, missing indexes and inefficient joins.
- I added PostgreSQL schema introspection, so the agent reads live table structures before writing SQL.
- I integrated a Groq LLM through LangChain for plain-language explanations and optimized rewrites.

<sub>FastAPI · PostgreSQL · LangGraph · LangChain · Groq</sub>{links(("View repository", "sql_agent"))}

<br>

{img("p-brain.svg", "Brain tumor classification using deep learning")}

Research internship work at SR University under Prof. Sallauddin Md: MRI-based brain tumor classification.

- I engineered and benchmarked four architectures: CNN, VGG15, MobileNetV2 and ResNet50.
- I reached **88.8% test accuracy**, with precision, recall and F1 of about 0.88 across all classes.
- I applied transfer learning with VGG15 and MobileNetV2, and analysed the trade-off between accuracy and compute cost.

<sub>Python · TensorFlow · Keras</sub>{links(("View repository", "brain_tumor"))}

<br>

{img("p-skill.svg", "Skill gap analyzer using reinforcement learning")}

A system for personalised skill gap analysis and course recommendation.

- I used Q-learning to model changing learning paths and optimize course order.
- I designed a reward mechanism that aims to shrink skill gaps and improve learning efficiency.
- I analysed training through reward trends and gap metrics across episodes.

<sub>Python · Q-Learning</sub>{links(("View repository", "skill_gap"))}
{section("h-experience.svg", "Experience")}
### Software Development Intern, Web
**Quantumnique Solutions Pvt. Ltd.** &nbsp;·&nbsp; <sub>AUG 2025 – PRESENT</sub>

On **StudySpot**, a study space availability platform:
- Built JWT/bcrypt authentication with role-based access control and hashed, single-use moderator invite tokens.
- Developed REST APIs with fresh/stale report logic, pagination and multi-filter search.
- Deployed on Vercel, Render and MongoDB Atlas, and wrote 58 automated tests.

<sub>React · Node.js · Express · MongoDB Atlas · JWT · Vitest · Supertest · Git</sub>{study}

### Undergraduate Teaching Assistant
**SR University** &nbsp;·&nbsp; <sub>AUG 2025 – PRESENT</sub>

Mentor undergraduates in programming, debugging and problem solving, and support lab sessions with implementation and troubleshooting.

### Research Intern
**SR University**, under Prof. Sallauddin Md &nbsp;·&nbsp; <sub>MAY 2025 – OCT 2025</sub>

Deep learning for MRI brain tumor classification (project 03 above). <sub>Python · TensorFlow · Keras</sub>
{section("h-recognition.svg", "Beyond the code: achievements, certifications and leadership")}
### Hackathons
🌿 &nbsp;**Smart India Hackathon 2024, Level 1 Winner**<br>
Developed {linked("an Ayurvedic Plant web application", "ayurvedic_plant")} for medicinal plant awareness.

🧭 &nbsp;**Smart India Hackathon 2025, Level 1 Winner**<br>
Built {linked("TouristA", "tourista")}, a tourism platform with recommendation features.

### Certifications
- {linked("CCNA: Enterprise Networking, Security, and Automation", "cert_ccna_ensa")}
- {linked("CCNA: Switching, Routing, and Wireless Essentials", "cert_ccna_srwe")}
- {linked("Microsoft Azure AI Fundamentals", "cert_azure")}
- {linked("Introduction to Cyber Security", "cert_cyber")}

### Community
| Role | Where | When |
|:--|:--|:--|
| Awards Head | SR Mock United Nations | 2025 |
| Event Organizer | MathWorks / Genesis / Nutanix | 2025 |
| Membership Head | Cyber Security Club | 2024–2025 |
| Volunteer | National Service Scheme | 2024 |
{section("h-rhythm.svg", "GitHub rhythm")}
<p align="center"><img src="./assets/stats.svg" width="100%" alt="GitHub contributions, current and longest streak, and most used languages"></p>
<p align="center"><img src="./assets/activity.svg" width="100%" alt="GitHub contribution activity over the last 31 days"></p>
{views}{section("h-connect.svg", "Say hello")}
{contacts()}
{closing}
'''
    (ROOT / "README.md").write_text(md, encoding="utf-8")
    print("Built README.md and", len(list(A.glob('*.svg'))), "SVG files.")

if __name__ == "__main__":
    build()
