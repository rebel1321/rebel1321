"""Renders animated SVG cards for the GitHub profile README (rebel1321/rebel1321).
Run: python scripts/render_readme_cards.py      STATIC=1 shows the final frame."""
import os, html, textwrap
STATIC = os.environ.get("STATIC") == "1"
INK, PAPER, CARD, MUTED = "#14130f", "#f6f1e7", "#fffaf0", "#6b675c"
BLUE, RED, YEL = "#2f5bea", "#e5412d", "#f2b705"
SERIF = "'Instrument Serif',Georgia,'Times New Roman',serif"
SANS = "Geist,'Segoe UI',Helvetica,Arial,sans-serif"
e = html.escape
os.makedirs("cards", exist_ok=True)

CSS = f"""
text{{font-family:{SANS};fill:{INK}}} .serif{{font-family:{SERIF}}}
@keyframes rise{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes swing{{0%{{opacity:0;transform:translateY(40px) rotate(-4deg)}}70%{{opacity:1;transform:translateY(-6px) rotate(1deg)}}100%{{opacity:1;transform:none}}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@keyframes ring{{from{{r:4;opacity:.8}}to{{r:30;opacity:0}}}}
.a{{opacity:0;animation-fill-mode:forwards;animation-duration:.8s;animation-timing-function:cubic-bezier(.2,.8,.2,1)}}
.rise{{animation-name:rise}} .fade{{animation-name:fade}} .swing{{animation-name:swing;animation-duration:1s}}
.pulse{{animation:pulse 1.6s infinite}}
@media (prefers-reduced-motion:reduce){{.a{{animation:none;opacity:1}}.pulse{{animation:none}}*{{transition:none}}}}
""" + (".a{animation:none!important;opacity:1!important}.pulse{animation:none!important}" if STATIC else "")

def svg(name, w, h, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
         f'<style>{CSS}</style><rect width="{w}" height="{h}" rx="18" fill="{PAPER}"/>{body}</svg>')
    open(f"cards/{name}.svg", "w", encoding="utf-8").write(s)

def t(x, y, s, size=14, cls="", delay=0, anim="rise", fill=None, weight=400, anchor="start"):
    f = f' fill="{fill}"' if fill else ""
    return (f'<g class="a {anim}" style="animation-delay:{delay}s"><text x="{x}" y="{y}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" class="{cls}"{f}>{e(s)}</text></g>')

def chip(x, y, label, delay, color=INK):
    w = int(len(label) * 7 + 22)
    return (w, f'<g class="a rise" style="animation-delay:{delay}s"><rect x="{x}" y="{y}" width="{w}" height="26" rx="13" '
            f'fill="none" stroke="{color}" stroke-opacity=".35"/><text x="{x+11}" y="{y+17.5}" font-size="12">{e(label)}</text></g>')

def chips(x0, y0, labels, delay0, maxw, color=INK):
    out, x, y = "", x0, y0
    for i, l in enumerate(labels):
        w = int(len(l) * 7 + 22)
        if x + w > x0 + maxw: x, y = x0, y + 34
        _, c = chip(x, y, l, delay0 + i * .05, color); out += c; x += w + 8
    return out, y + 26

# ---------- hero ----------
hero = (
    f'<circle cx="46" cy="52" r="5" fill="{BLUE}" class="pulse"/>'
    + t(62, 57, "Open to full-stack roles · India", 13, delay=.1, anim="fade", fill=MUTED)
    + t(40, 130, "Satyam", 72, "serif", .2, weight=400)
    + f'<g class="a rise" style="animation-delay:.45s"><text x="320" y="130" font-size="72" class="serif" fill="{BLUE}">Tripathi</text></g>'
    + t(42, 172, "Full Stack Developer — MERN & Spring Boot", 20, delay=.7)
    + t(42, 200, "I build scalable web apps and backend systems, and contribute to open source.", 14, delay=.85, fill=MUTED)
    + chips(42, 220, ["React", "Node.js", "Spring Boot", "Go", "MongoDB", "MySQL"], 1.0, 800)[0]
)
svg("hero", 900, 275, hero)

# ---------- tiles ----------
def tile(name, color, label, n, caption, d):
    frames = ""
    for i in range(0, n + 1):
        begin = d + 0.5 + i * 0.07
        last = i == n
        end = '' if last else f' dur="0.07s"'
        fz = ' fill="freeze"' if last else ''
        op = "1" if STATIC and last else "0"
        frames += (f'<text x="28" y="118" font-size="64" class="serif" opacity="{op}">{i}'
                   f'<set attributeName="opacity" to="1" begin="{begin:.2f}s"{end}{fz}/></text>')
    if STATIC: frames = f'<text x="28" y="118" font-size="64" class="serif">{n}</text>'
    body = (f'<g class="a swing" style="animation-delay:{d}s;transform-origin:center bottom">'
            f'<rect x="4" y="4" width="282" height="172" rx="16" fill="{CARD}" stroke="{INK}" stroke-width="1.5"/>'
            f'<rect x="4" y="4" width="282" height="10" rx="5" fill="{color}"/>'
            f'<circle cx="256" cy="44" r="4" fill="{color}"><animate attributeName="r" values="4;22;4" dur="3s" begin="{d+1.5}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;0;1" dur="3s" begin="{d+1.5}s" repeatCount="indefinite"/></circle>'
            f'<text x="28" y="48" font-size="12" font-weight="700" letter-spacing="2" fill="{color}">{label}</text>'
            f'{frames}<text x="28" y="150" font-size="14" fill="{MUTED}">{e(caption)}</text></g>')
    svg(name, 290, 180, body)
tile("build", BLUE, "BUILD", 5, "full-stack projects shipped, 4 live", 1.6)
tile("work", RED, "WORK", 3, "internships & open-source roles", 1.8)
tile("learn", YEL, "LEARN", 3, "languages: JS, Java & Go", 2.0)

# ---------- skills ----------
groups = [("Frontend", ["HTML", "CSS", "JavaScript", "React.js", "Tailwind CSS", "Redux Toolkit"], BLUE),
          ("Backend", ["Node.js", "Express.js", "Java", "Spring Boot", "GoLang"], RED),
          ("Data & Auth", ["MongoDB", "MySQL", "JWT", "OAuth", "Spring Security"], YEL),
          ("Tools", ["Git", "GitHub", "Postman", "VS Code", "Vercel", "Render"], INK)]
body, y = t(40, 46, "Stack", 34, "serif", 0), 70
for gi, (g, items, c) in enumerate(groups):
    body += f'<g class="a fade" style="animation-delay:{gi*.2}s"><rect x="40" y="{y+4}" width="6" height="22" rx="3" fill="{c}"/></g>'
    body += t(58, y + 21, g, 13, delay=gi * .2, weight=700)
    cs, _ = chips(170, y, items, gi * .2 + .1, 690, c)
    body += cs; y += 44
svg("skills", 900, y + 14, body)

# ---------- projects ----------
projects = [
 ("Global Connect", "Professional networking + jobs with live messaging and recruiter workflows.", ["React", "Node", "Socket.IO", "MongoDB"], "gncipl-global-connect.vercel.app"),
 ("Job Portal", "Hiring platform with employer & candidate flows and role-based access.", ["React", "Express", "MongoDB"], "jobportalfrontend-ivory.vercel.app"),
 ("Uber Clone", "Real-time ride booking with live location tracking over sockets.", ["React", "Leaflet", "Socket.IO"], "uber-sepia-five.vercel.app"),
 ("Blog Platform", "Auth-enabled blogging with rich text editing, on a custom Go backend.", ["React", "Go", "MongoDB", "JWT"], "blog-site-self-two.vercel.app"),
 ("E-Commerce API", "Secure REST backend for cart, products and orders.", ["Spring Boot", "MySQL", "JWT"], "github.com/rebel1321/EcommerceAPI-SpringBoot"),
]
accent = [BLUE, RED, YEL, BLUE, RED]
for i, (n, d, tech, url) in enumerate(projects):
    dl = 2.4 + i * .15
    b = f'<g class="a swing" style="animation-delay:{dl}s;transform-origin:center bottom"><rect x="4" y="4" width="437" height="182" rx="16" fill="{CARD}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="24" y="26" width="8" height="8" rx="2" fill="{accent[i]}"/>'
    b += f'<text x="42" y="35" font-size="26" class="serif">{e(n)}</text>'
    for j, line in enumerate(textwrap.wrap(d, 58)):
        b += f'<text x="24" y="{66+j*19}" font-size="13" fill="{MUTED}">{e(line)}</text>'
    b += chips(24, 108, tech, dl + .3, 390, accent[i])[0]
    b += f'<text x="24" y="170" font-size="12" font-weight="600" fill="{accent[i] if accent[i]!=YEL else INK}">↗ {e(url[:48])}</text></g>'
    svg(f"project{i+1}", 445, 190, b)

# ---------- README ----------
R = "https://github.com/rebel1321"
readme = f"""<div align="center">

<img src="./cards/hero.svg" width="100%" alt="Satyam Tripathi — Full Stack Developer" />

<a href="https://satyamtripathi.vercel.app"><img src="./cards/build.svg" width="32.5%" alt="5 projects" /></a>
<a href="https://linkedin.com/in/satyamtripathi1421"><img src="./cards/work.svg" width="32.5%" alt="3 roles" /></a>
<a href="{R}"><img src="./cards/learn.svg" width="32.5%" alt="3 languages" /></a>

<img src="./cards/skills.svg" width="100%" alt="Tech stack" />

<img src="https://ghstats.dev/api/card?username=rebel1321&theme=tokyonight" width="100%" alt="GitHub stats" />

</div>

## Featured projects

<div align="center">

<a href="https://gncipl-global-connect.vercel.app/"><img src="./cards/project1.svg" width="49%" alt="Global Connect" /></a>
<a href="https://jobportalfrontend-ivory.vercel.app"><img src="./cards/project2.svg" width="49%" alt="Job Portal" /></a>
<a href="https://uber-sepia-five.vercel.app"><img src="./cards/project3.svg" width="49%" alt="Uber Clone" /></a>
<a href="https://blog-site-self-two.vercel.app"><img src="./cards/project4.svg" width="49%" alt="Blog Platform" /></a>
<a href="{R}/EcommerceAPI-SpringBoot"><img src="./cards/project5.svg" width="49%" alt="E-Commerce API" /></a>

</div>

## Experience

- **MERN Stack Intern, GNCIPL** (Aug–Oct 2025): led a six-member team building a real-time collaboration platform (Socket.IO, Node-Cron, Cloudinary).
- **Backend Developer Intern, Luminaries** (Mar–May 2025): student/teacher/fee management APIs with JWT, RBAC and Nodemailer.
- **Open Source, GSSoC '24** (Oct–Nov 2024): issue fixes and docs improvements.

## Education

B.Tech in Information Technology, HNB Garhwal University (2022–2026), CGPA 7.3

## Connect

[Portfolio](https://satyamtripathi.vercel.app) · [LinkedIn](https://linkedin.com/in/satyamtripathi1421) · [Email](mailto:satyamtripathi1421@gmail.com)
"""
open("README.md", "w", encoding="utf-8").write(readme)
print("done")
