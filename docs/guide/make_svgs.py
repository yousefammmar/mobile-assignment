"""Generates the animated SVG diagrams for BUILD_GUIDE.md.
Run: python3 make_svgs.py <output-dir>
Animations are plain CSS inside each SVG, so GitHub plays them in <img> tags."""
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

NAVY, NAVY2, CYAN = "#09248C", "#081B70", "#00ACD6"
FONT = "-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def svg(w, h, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">'
            f'<style>{css}</style>'
            f'<rect width="{w}" height="{h}" rx="16" fill="#F5F7FD"/>{body}</svg>')


def t(x, y, s, size=10, fill="#111", weight="normal", anchor="middle", font=None, extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    f = f' font-family="{font}"' if font else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}"{f} {extra}>{s}</text>'


def win(name, start, end, fade=2.5, prop="opacity", on="1", off="0"):
    """Keyframes: hidden, visible from start% to end%, hidden again (no delays, so loops stay in sync)."""
    a, b = max(start, 0), min(end + fade, 100)
    return (f"@keyframes {name}{{0%,{a}%{{{prop}:{off}}}{min(a + fade, 100)}%,{end}%{{{prop}:{on}}}"
            f"{b}%,100%{{{prop}:{off}}}}}")


# ---------- the four app screens, drawn in a 140 x 250 box ----------

def bus_icon(x, y, s=1.0, color=NAVY):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect width="28" height="20" rx="4" fill="{color}"/>'
            f'<rect x="3" y="3" width="10" height="7" rx="1" fill="#fff"/><rect x="15" y="3" width="10" height="7" rx="1" fill="#fff"/>'
            f'<circle cx="7" cy="21" r="3" fill="#222"/><circle cx="21" cy="21" r="3" fill="#222"/></g>')


def back_btn():
    return (f'<circle cx="16" cy="14" r="7" fill="none" stroke="{NAVY2}" stroke-width="1.2"/>'
            + t(16, 17, "←", 8, NAVY2, "bold"))


def bottom_nav(active):
    out = f'<rect x="0" y="222" width="140" height="28" fill="#fff"/><line x1="0" y1="222" x2="140" y2="222" stroke="#E1E5EF"/>'
    for i, (lab, cx) in enumerate([("Chat", 18), ("Bus schedule", 52), ("QR code", 88), ("Settings", 122)]):
        on = i == active
        out += f'<rect x="{cx-5}" y="227" width="10" height="9" rx="2" fill="{NAVY2 if on else "none"}" stroke="{NAVY2}" stroke-width="1"/>'
        out += t(cx, 245, lab, 5.2, NAVY2, "bold" if on else "normal")
    return out


def welcome(hl=None):
    return ('<rect width="140" height="250" fill="#fff"/>'
            f'<rect width="140" height="20" fill="{NAVY}" class="{hl and "w-appbar" or ""}"/>'
            f'<g class="{hl and "w-logo" or ""}"><circle cx="70" cy="72" r="28" fill="#E8EEFF"/>{bus_icon(56, 61)}</g>'
            f'<g class="{hl and "w-title" or ""}">' + t(70, 125, "PSUT MyBus", 14, "#111", "bold") + '</g>'
            f'<g class="{hl and "w-login" or ""}"><rect x="12" y="142" width="116" height="24" rx="5" fill="{NAVY}"/>' + t(70, 158, "Login", 11, "#fff") + '</g>'
            f'<g class="{hl and "w-create" or ""}"><rect x="12" y="174" width="116" height="24" rx="5" fill="{NAVY}"/>' + t(70, 189, "Create new account", 9.5, "#fff") + '</g>')


def signup():
    out = '<rect width="140" height="250" fill="#fff"/>' + back_btn() + t(70, 40, "Sign up", 13, "#111", "bold")
    for i, lab in enumerate(["Name (First & Last Name)", "Student ID Number", "University Email", "Password", "Re-confirm Password"]):
        y = 52 + i * 26
        out += f'<rect x="12" y="{y}" width="116" height="17" rx="3" fill="#F1F3F8" stroke="#D5DAE6"/>' + t(17, y + 11, lab, 6.5, "#777", anchor="start")
        if i >= 3:
            out += f'<ellipse cx="119" cy="{y+8.5}" rx="4.5" ry="2.8" fill="none" stroke="#555"/><circle cx="119" cy="{y+8.5}" r="1.2" fill="#555"/>'
    return out + f'<rect x="12" y="196" width="116" height="22" rx="5" fill="{NAVY}"/>' + t(70, 211, "Agree & Continue", 9.5, "#fff")


def schedule():
    out = '<rect width="140" height="250" fill="#fff"/>' + back_btn() + t(70, 16, "Bus Schedule", 9, "#111", "bold") + t(70, 31, "Madinah Line", 12, NAVY2, "bold")
    stops = [("PSUT", "Al-Waha Circle", "7:00"), ("Al-Waha Circle", "Harmeen Int.", "7:05"), ("Nexus Mall", "7th Circle", "7:10"), ("Nexus Mall", "8th Circle", "7:15")]
    for i, (a, b, tm) in enumerate(stops):
        y = 40 + i * 44
        out += f'<rect x="8" y="{y}" width="124" height="38" rx="6" fill="#fff" stroke="#78909C"/>'
        out += t(40, y + 11, "14 Sept 2023, 8:00 AM", 5.5, "#999") + t(104, y + 11, f"Arriving {tm} AM", 5.5, "#999")
        out += bus_icon(13, y + 19, 0.32, NAVY2)
        out += f'<rect x="26" y="{y+19}" width="16" height="10" rx="3" fill="{CYAN}"/>' + t(34, y + 27, "3", 7, "#111")
        out += t(46, y + 27, a, 5.6, "#888", anchor="start") + t(86, y + 27, "→", 6, "#888") + t(92, y + 27, b, 5.6, "#888", anchor="start")
    return out + bottom_nav(1)


def qr_page():
    out = '<rect width="140" height="250" fill="#fff"/>' + back_btn() + t(70, 38, "QR Code", 12, "#111", "bold")
    out += '<circle cx="70" cy="68" r="17" fill="#E8EEFF"/><circle cx="70" cy="63" r="6" fill="#8FA3D8"/><path d="M58 80 q12 -14 24 0" fill="#8FA3D8"/>'
    x0, y0, c = 33, 96, 8.2
    pat = [
        "111111101",
        "100000101",
        "101110100",
        "101110111",
        "100000100",
        "111111101",
        "001010011",
        "110101110",
        "101100101",
    ]
    for r, row in enumerate(pat):
        for k, ch in enumerate(row):
            if ch == "1":
                out += f'<rect x="{x0+k*c:.1f}" y="{y0+r*c:.1f}" width="{c}" height="{c}" fill="#111"/>'
    return out + bottom_nav(2)


def phone(x, y, screen, scale=1.0, cls=""):
    return (f'<g transform="translate({x},{y}) scale({scale})" class="{cls}">'
            f'<rect x="-8" y="-8" width="156" height="266" rx="20" fill="#1B1F2A"/>'
            f'<svg x="0" y="0" width="140" height="250" viewBox="0 0 140 250"><rect width="140" height="250" rx="12" fill="#fff"/>{screen}</svg></g>')


SCREENS = [("Welcome", welcome()), ("Sign up", signup()), ("Bus Schedule", schedule()), ("QR Code", qr_page())]

# ---------- 1. hero: phone cycling through the four screens + a bus driving by ----------
css = ".scr{opacity:0;animation:12s infinite}"
body = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="#0B3BC4"/></linearGradient></defs>'
        '<rect width="840" height="330" rx="16" fill="url(#g)"/>'
        + t(48, 92, "PSUT MyBus", 44, "#fff", "bold", "start")
        + t(48, 128, "Build a four-screen Flutter app, step by step", 18, "#DCE4FF", anchor="start"))
for i, chip in enumerate(["Flutter", "Dart", "Named routes", "setState", "Reusable widgets"]):
    x = 48 + sum(len(c) * 8.2 + 34 for c in ["Flutter", "Dart", "Named routes", "setState", "Reusable widgets"][:i])
    w = len(chip) * 8.2 + 22
    body += f'<rect x="{x}" y="152" width="{w}" height="28" rx="14" fill="rgba(255,255,255,.14)"/>' + t(x + w / 2, 171, chip, 13, "#fff")
labels = ""
for i, (name, scr) in enumerate(SCREENS):
    css += win(f"s{i}", i * 25, i * 25 + 22, 3) + f".s{i}{{animation-name:s{i}}}"
    body += f'<g class="scr s{i}">' + phone(640, 36, scr) + "</g>"
    labels += f'<g class="scr s{i}">' + t(48, 228, f"Screen {i+1} of 4: {name}", 15, "#fff", "bold", "start") + "</g>"
body += labels
css += "@keyframes drive{from{transform:translateX(-80px)}to{transform:translateX(900px)}}.bus{animation:drive 9s linear infinite}"
body += '<line x1="0" y1="300" x2="840" y2="300" stroke="rgba(255,255,255,.25)" stroke-dasharray="14 10"/>'
body += f'<g class="bus"><g transform="translate(0,268) scale(1.4)">{bus_icon(0, 0, 1, "#FFC93C")}</g></g>'
open(f"{OUT}/hero.svg", "w").write(svg(840, 330, body, css))

# ---------- 2. app flow: phones light up in order, arrows flow ----------
css = ("@keyframes flow{to{stroke-dashoffset:-24}}.arr{stroke-dasharray:8 4;animation:flow .9s linear infinite}"
       ".ring{fill:none;stroke:#FFB020;stroke-width:5;opacity:0;animation:10s infinite}")
order = [0, 1, 2, 3, 2]  # Welcome -> Sign up -> Bus -> QR -> back to Bus
xs = [40, 260, 480, 700]
body = '<defs><marker id="m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#555"/></marker></defs>'
for i, (name, scr) in enumerate(SCREENS):
    body += phone(xs[i] + 8, 70, scr, 0.82)
    body += t(xs[i] + 65, 305, name, 15, "#111", "bold")
for step, idx in enumerate(order):
    css += win(f"r{step}", step * 20, step * 20 + 16, 2) + f".r{step}{{animation-name:r{step}}}"
    body += f'<rect class="ring r{step}" x="{xs[idx]-1}" y="61" width="134" height="225" rx="18"/>'
arrows = [  # (path, label, lx, ly)
    ("M 175 190 L 252 190", "New account", 213, 178),
    ("M 395 190 L 472 190", "Agree & Continue", 433, 178),
    ("M 615 150 L 692 150", "QR code tab", 653, 140),
    ("M 692 230 L 615 230", "back / Bus tab", 653, 250),
    ("M 105 62 C 105 10, 545 10, 545 62", "Login", 325, 27),
]
for d, lab, lx, ly in arrows:
    w = len(lab) * 5.6 + 10
    body += (f'<path class="arr" d="{d}" fill="none" stroke="#555" stroke-width="2" marker-end="url(#m)"/>'
             f'<rect x="{lx - w/2}" y="{ly - 11}" width="{w}" height="15" rx="4" fill="#F5F7FD"/>' + t(lx, ly, lab, 10, "#333"))
open(f"{OUT}/flow.svg", "w").write(svg(880, 325, body, css))

# ---------- 3. route stack: push, push, pop ----------
code = [
    ("initialRoute: AppRoutes.landing", 0, 22),
    ("Navigator.pushNamed(context, AppRoutes.busSchedule);", 25, 47),
    ("Navigator.pushNamed(context, AppRoutes.qrCode);", 50, 72),
    ("Navigator.pop(context);", 75, 95),
]
css = ".hl{opacity:0;animation:12s infinite}.card{animation:12s infinite ease-out}"
body = f'<rect x="24" y="24" width="440" height="252" rx="12" fill="#0F1630"/>' + t(44, 52, "What the code does", 13, "#9FB2FF", "bold", "start")
for i, (line, a, b) in enumerate(code):
    y = 92 + i * 44
    css += win(f"h{i}", a, b, 2) + f".h{i}{{animation-name:h{i}}}"
    body += f'<rect class="hl h{i}" x="34" y="{y-20}" width="420" height="30" rx="6" fill="#2D47B8"/>'
    body += t(46, y, line, 12.5, "#E8ECFF", anchor="start", font=MONO)
body += t(660, 52, "Route stack (top = what you see)", 14, "#111", "bold")
cards = [("Welcome  /", "#DCE4FF", 222, None), ("Bus Schedule  /bus-schedule", "#C6F0FA", 172, "bs"), ("QR Code  /qr-code", "#FFE7B3", 122, "qr")]
css += ("@keyframes bs{0%,22%{transform:translateY(-90px);opacity:0}28%,92%{transform:translateY(0);opacity:1}97%,100%{transform:translateY(0);opacity:0}}"
        "@keyframes qr{0%,47%{transform:translateY(-90px);opacity:0}53%,73%{transform:translateY(0);opacity:1}80%,100%{transform:translateY(-90px);opacity:0}}"
        ".bs{animation-name:bs}.qr{animation-name:qr}")
for lab, col, y, cls in cards:
    body += (f'<g class="{"card " + cls if cls else ""}"><rect x="520" y="{y}" width="280" height="42" rx="10" fill="{col}" stroke="#7A86A8"/>'
             + t(660, y + 26, lab, 13, "#111", "bold") + "</g>")
for i, cap in enumerate(["App starts on Welcome", "Login → Bus Schedule pushed on top", "QR tab → QR Code pushed on top", "pop → QR Code removed, Bus Schedule shows"]):
    body += f'<g class="hl h{i}">' + t(660, 292, cap, 12.5, "#333") + "</g>"
open(f"{OUT}/route-stack.svg", "w").write(svg(840, 305, body, css))

# ---------- 4. widget tree for the Welcome page, built node by node ----------
nodes = [  # (depth, label, ui-class or None)
    (0, "Scaffold", None), (1, "AppBar  (navy)", "w-appbar"), (1, "SafeArea → Center → Padding(20)", None),
    (2, "Column  (stretch)", None), (3, "Image.asset('logo.png')", "w-logo"), (3, "Text('PSUT MyBus')", "w-title"),
    (3, "ElevatedButton('Login')", "w-login"), (3, "OutlinedButton('Create new account')", "w-create"),
]
css = ".nd{opacity:0;animation:12s infinite}"
body = t(40, 42, "LandingPage.build() returns this tree", 15, "#111", "bold", "start")
for i, (dep, lab, ui) in enumerate(nodes):
    start = 4 + i * 9
    css += win(f"n{i}", start, 88, 3) + f".n{i}{{animation-name:n{i}}}"
    x, y = 48 + dep * 34, 78 + i * 30
    line = f'<path d="M{x-20} {y-22} V{y-5} H{x-4}" fill="none" stroke="#9AA6C4" stroke-width="1.5"/>' if dep else ""
    body += (f'<g class="nd n{i}">{line}<rect x="{x}" y="{y-16}" width="{len(lab)*7.4+20}" height="24" rx="6" fill="#fff" stroke="{NAVY}"/>'
             + t(x + 10, y, lab, 12, NAVY2, anchor="start", font=MONO) + "</g>")
    if ui:
        css += f".{ui}{{opacity:0;animation:n{i} 12s infinite}}"
body += phone(620, 40, welcome(hl=True))
body += t(690, 312, "…and this is what it draws", 12, "#444")
open(f"{OUT}/widget-tree.svg", "w").write(svg(840, 330, body, css))

# ---------- 5. password eye toggle (setState) ----------
css = (win("hid", -3, 47, 3) + win("shw", 50, 97, 3)
       + ".hid{animation:hid 6s infinite}.shw{opacity:0;animation:shw 6s infinite}"
       "@keyframes tap{0%,44%{r:0;opacity:0}47%{r:4;opacity:.5}53%{r:26;opacity:0}94%{r:0;opacity:0}97%{r:4;opacity:.5}100%{r:26;opacity:0}}"
       ".tap{animation:tap 6s infinite}")
body = t(40, 44, "Tap the eye → setState() → build() runs again", 15, "#111", "bold", "start")
body += '<rect x="40" y="74" width="360" height="54" rx="10" fill="#fff" stroke="#C8CFE0" stroke-width="1.5"/>'
body += f'<g class="hid">' + t(62, 109, "• • • • • • • •", 20, "#333", anchor="start") + "</g>"
body += f'<g class="shw">' + t(62, 108, "mybus2026", 19, "#333", anchor="start", font=MONO) + "</g>"
eye = '<ellipse cx="365" cy="101" rx="13" ry="8" fill="none" stroke="#444" stroke-width="2"/><circle cx="365" cy="101" r="3.5" fill="#444"/>'
body += f'<g class="hid">{eye}</g><g class="shw">{eye}<line x1="352" y1="112" x2="378" y2="90" stroke="#444" stroke-width="2.4"/></g>'
body += f'<circle class="tap" cx="365" cy="101" r="0" fill="{CYAN}"/>'
body += t(220, 160, "obscureText: _hidePassword", 13, "#555", font=MONO)
body += '<rect x="440" y="62" width="370" height="130" rx="12" fill="#0F1630"/>'
body += t(460, 92, "bool _hidePassword =", 14, "#E8ECFF", anchor="start", font=MONO)
body += '<g class="hid">' + t(640, 92, "true", 14, "#7CE38B", "bold", "start", font=MONO) + "</g>"
body += '<g class="shw">' + t(640, 92, "false", 14, "#FF8A80", "bold", "start", font=MONO) + "</g>"
body += t(460, 128, "setState(() {", 13, "#9FB2FF", anchor="start", font=MONO)
body += t(478, 150, "_hidePassword = !_hidePassword;", 13, "#E8ECFF", anchor="start", font=MONO)
body += t(460, 172, "});", 13, "#9FB2FF", anchor="start", font=MONO)
open(f"{OUT}/password-toggle.svg", "w").write(svg(840, 210, body, css))

# ---------- 6. BusScheduleCard anatomy ----------
parts = [  # (constructor arg, value, label x,y on the card, highlight box on the card)
    ("date:", "'14 Sept 2023, 8:00 AM'", (60, 92, 190, 26)),
    ("arrivalTime:", "'7:00 AM'", (282, 92, 150, 26)),
    ("busNumber:", "'3'", (100, 140, 52, 32)),
    ("departure:", "'Princess Sumaya Univ…'", (160, 140, 140, 32)),
    ("destination:", "'Al-Waha Circle'", (330, 140, 120, 32)),
]
css = ".pt{opacity:0;animation:12s infinite}"
body = t(40, 42, "One BusScheduleCard = five values passed to its constructor", 15, "#111", "bold", "start")
body += '<rect x="40" y="70" width="430" height="120" rx="18" fill="#fff" stroke="#78909C" stroke-width="2"/>'
body += t(155, 110, "14 Sept 2023, 8:00 AM", 13, "#999") + t(357, 110, "Arriving 7:00 AM", 13, "#999")
body += bus_icon(58, 145, 0.85, NAVY2)
body += f'<rect x="102" y="142" width="46" height="26" rx="8" fill="{CYAN}"/>' + t(125, 160, "3", 14, "#111")
body += t(165, 160, "Princess Sumaya Univ…", 12, "#888", anchor="start") + t(312, 160, "······→", 12, "#888") + t(335, 160, "Al-Waha Circle", 12, "#888", anchor="start")
body += '<rect x="500" y="62" width="320" height="200" rx="12" fill="#0F1630"/>' + t(520, 90, "BusScheduleCard(", 13, "#9FB2FF", anchor="start", font=MONO)
for i, (arg, val, (bx, by, bw, bh)) in enumerate(parts):
    css += win(f"p{i}", 4 + i * 16, 4 + i * 16 + 13, 2) + f".p{i}{{animation-name:p{i}}}"
    y = 116 + i * 24
    body += f'<rect class="pt p{i}" x="508" y="{y-16}" width="304" height="22" rx="5" fill="#2D47B8"/>'
    body += t(536, y, arg, 12, "#7CE38B", anchor="start", font=MONO) + t(536 + len(arg) * 7.6 + 8, y, val + ",", 12, "#E8ECFF", anchor="start", font=MONO)
    body += f'<rect class="pt p{i}" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="none" stroke="#FFB020" stroke-width="3"/>'
body += t(520, 250, ")", 13, "#9FB2FF", anchor="start", font=MONO)
body += t(255, 225, "Same widget, five different values → five cards in a ListView", 12.5, "#444")
open(f"{OUT}/card-anatomy.svg", "w").write(svg(840, 280, body, css))

print("wrote", sorted(os.listdir(OUT)))
