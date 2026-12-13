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
    + t(62, 57, "Open to backend roles · Bangalore, India", 13, delay=.1, anim="fade", fill=MUTED)
    + t(40, 130, "Satyam", 72, "serif", .2)
    + f'<g class="a rise" style="animation-delay:.45s"><text x="320" y="130" font-size="72" class="serif" fill="{BLUE}">Tripathi</text></g>'
    + t(42, 172, "Backend Engineer — Java (Spring Boot) & Node.js", 20, delay=.7)
    + t(42, 200, "Secure, scalable REST APIs, real-time systems and clean modular architecture.", 14, delay=.85, fill=MUTED)
    + chips(42, 220, ["Java", "Spring Boot", "Node.js", "MongoDB", "MySQL", "Docker"], 1.0, 800)[0]
)
svg("hero", 900, 275, hero)

# ---------- tiles ----------
def tile(name, color, label, n, caption, d):
    frames = ""
    for i in range(0, n + 1):
        begin = d + 0.5 + i * 0.12
        last = i == n
        end = '' if last else ' dur="0.12s"'
        fz = ' fill="freeze"' if last else ''
        frames += (f'<text x="28" y="118" font-size="64" class="serif" opacity="0">{i}'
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
tile("build", BLUE, "BUILD", 4, "backend platforms built", 1.6)
tile("work", RED, "WORK", 2, "roles: GNCIPL & freelance", 1.8)
tile("learn", YEL, "LEARN", 3, "certs: DSA, SQL, Postman", 2.0)

# ---------- skills ----------
groups = [("Languages", ["Java", "JavaScript", "SQL"], BLUE),
          ("Backend", ["Spring Boot", "Spring Security", "Hibernate/JPA", "Node.js", "Express.js"], RED),
          ("Data", ["MySQL", "MongoDB", "Oracle", "Redis"], YEL),
          ("Security & RT", ["JWT", "RBAC", "BCrypt", "WebSockets", "Socket.IO"], BLUE),
          ("Tools", ["Git", "Docker", "Maven", "Postman", "CI/CD", "Agile"], INK)]
body, y = t(40, 46, "Stack", 34, "serif", 0), 70
for gi, (g, items, c) in enumerate(groups):
    body += f'<g class="a fade" style="animation-delay:{gi*.2}s"><rect x="40" y="{y+4}" width="6" height="22" rx="3" fill="{c}"/></g>'
    body += t(58, y + 21, g, 13, delay=gi * .2, weight=700)
    cs, _ = chips(190, y, items, gi * .2 + .1, 670, c)
    body += cs; y += 44
svg("skills", 900, y + 14, body)

# ---------- projects ----------
projects = [
 ("Uber Clone", "Ride booking backend with live tracking, 2 roles and Ola Maps fare estimation.", ["Spring Boot", "JWT", "MongoDB", "WebSockets", "Docker"], "github.com/rebel1321/Uber", BLUE),
 ("E-Commerce API", "Spring Boot REST API: cart, checkout, orders, payments, filtering & pagination.", ["Java 17", "Spring Boot", "JPA", "MySQL", "JWT"], "github.com/rebel1321/EcommerceAPI-SpringBoot", RED),
 ("Global Connect API", "4 backend modules: jobs, profiles, networking and real-time messaging.", ["Node.js", "Express", "MongoDB", "Socket.IO"], "github.com/rebel1321/GNCIPL_GLOBAL_CONNECT", YEL),
 ("Lumina (Freelance)", "Coaching management backend: 6 modules, JWT + RBAC, MVC architecture.", ["Node.js", "Express", "MongoDB", "Multer"], "Client project · private", BLUE),
]
for i, (n, d, tech, url, col) in enumerate(projects):
    dl = 2.4 + i * .15
    b = f'<g class="a swing" style="animation-delay:{dl}s;transform-origin:center bottom"><rect x="4" y="4" width="437" height="182" rx="16" fill="{CARD}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="24" y="26" width="8" height="8" rx="2" fill="{col}"/>'
    b += f'<text x="42" y="35" font-size="26" class="serif">{e(n)}</text>'
    for j, line in enumerate(textwrap.wrap(d, 58)):
        b += f'<text x="24" y="{66+j*19}" font-size="13" fill="{MUTED}">{e(line)}</text>'
    b += chips(24, 108, tech, dl + .3, 390, col)[0]
    b += f'<text x="24" y="170" font-size="12" font-weight="600" fill="{col if col!=YEL else INK}">↗ {e(url)}</text></g>'
    svg(f"project{i+1}", 445, 190, b)

# ---------- README ----------
R = "https://github.com/rebel1321"
S = "./profile-summary-card-output/tokyonight"
readme = f"""<div align="center">

<img src="./cards/hero.svg" width="100%" alt="Satyam Tripathi — Backend Engineer" />

<a href="{R}?tab=repositories"><img src="./cards/build.svg" width="32.5%" alt="4 backend platforms" /></a>
<a href="https://linkedin.com/in/satyamtripathi1421"><img src="./cards/work.svg" width="32.5%" alt="2 roles" /></a>
<a href="https://satyamtripathi.vercel.app"><img src="./cards/learn.svg" width="32.5%" alt="3 certifications" /></a>

<img src="./cards/skills.svg" width="100%" alt="Backend stack" />

</div>

## Featured backend projects

<div align="center">

<a href="https://github.com/rebel1321/Uber"><img src="./cards/project1.svg" width="49%" alt="Uber Clone" /></a>
<a href="https://github.com/rebel1321/EcommerceAPI-SpringBoot"><img src="./cards/project2.svg" width="49%" alt="E-Commerce API" /></a>
<a href="https://github.com/rebel1321/GNCIPL_GLOBAL_CONNECT"><img src="./cards/project3.svg" width="49%" alt="Global Connect API" /></a>
<a href="https://satyamtripathi.vercel.app"><img src="./cards/project4.svg" width="49%" alt="Lumina" /></a>

</div>

## Experience

- **Software Developer, Freelance** (Mar–May 2026): built the full backend of *Lumina*, a coaching management system (Node.js, Express, MongoDB, MVC) with REST APIs for 6 modules, JWT + RBAC for Admin/Teacher, Multer + Cloudinary uploads, all tested in Postman.
- **Software Developer, GNCIPL** (Aug–Oct 2025): built secured REST APIs for *Global Connect* (4 modules), real-time messaging with Socket.IO, and faster queries via MongoDB indexing and pagination.

## Education & certifications

B.Tech in Information Technology, Hemvati Nandan Bahuguna Garhwal University (2022–2026), CGPA 7.4/10
DSA Basic (GFG) · SQL (Udemy) · Postman API Fundamentals Student Expert

## GitHub activity

<div align="center">

<img src="{S}/3-stats.svg" width="49%" alt="GitHub stats" />
<img src="{S}/2-most-commit-language.svg" width="49%" alt="Top languages" />

</div>

## Connect

[Portfolio](https://satyamtripathi.vercel.app) · [LinkedIn](https://linkedin.com/in/satyamtripathi1421) · [Email](mailto:satyamtripathi1421@gmail.com)
"""
open("README.md", "w", encoding="utf-8").write(readme)
print("done")
