import html, os
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">'
LOGO = '<svg viewBox="-12 -12 24 24" aria-hidden="true"><path fill="#c99a2e" d="M-1.6-11h3.2l.6 2.6 2.3 1 2.3-1.4 2.3 2.3-1.4 2.3 1 2.3 2.6.6v3.2l-2.6.6-1 2.3 1.4 2.3-2.3 2.3-2.3-1.4-2.3 1-.6 2.6h-3.2l-.6-2.6-2.3-1-2.3 1.4-2.3-2.3 1.4-2.3-1-2.3-2.6-.6v-3.2l2.6-.6 1-2.3-1.4-2.3 2.3-2.3 2.3 1.4 2.3-1z"/><circle r="3.4" fill="var(--bg)"/></svg>'

def head(title):
    return f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{E(title)}</title>\n{FONTS}\n<link rel="stylesheet" href="assets/site.css">\n</head>\n<body>\n'

def nav(cur=''):
    def l(href, t, k):
        ac = ' aria-current="page"' if cur == k else ''
        return f'<a class="l" href="{href}"{ac}>{t}</a>'
    return f'<nav><div class="wrap"><a class="home" href="index.html">{LOGO}Kamau Waiganjo</a>{l("index.html#projects","Projects","p")}{l("index.html#about","About","a")}{l("index.html#experience","Experience","e")}{l("#contact","Contact","c")}<a class="cv" href="resume.html">Résumé</a></div></nav>\n'

FOOT = '''<footer class="band" id="contact"><div class="wrap">
  <div><h2>Let's talk engineering.</h2><p>Open to mechanical, aerospace and simulation roles.</p></div>
  <div><p><a href="mailto:KamauWaiganjo2027@u.northwestern.edu">KamauWaiganjo2027@u.northwestern.edu</a><br>(773) 953-0061<br><a href="https://www.linkedin.com/in/kamau-waiganjo">linkedin.com/in/kamau-waiganjo</a></p></div>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
'''

PH_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-8 8"/></svg>'
import re
IMG_DIR = os.path.join(OUT, 'images')
MEDIA = []  # [filename stem, label, page]
def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
def gal(*caps):
    return '<div class="gallery">' + ''.join(ph(c, True) for c in caps) + '</div>'

def ph(t, wide=False):
    k = slug(t); MEDIA.append([k, t, None])
    ws = ' style="grid-column:1/-1"' if wide else ''
    for ext in ('jpg', 'jpeg', 'png', 'webp', 'gif', 'svg'):
        if os.path.exists(os.path.join(IMG_DIR, f'{k}.{ext}')):
            return f'<figure class="shot"{ws}><a href="images/{k}.{ext}" target="_blank" rel="noopener"><img src="images/{k}.{ext}" alt="{E(t)}" loading="lazy"></a><figcaption>{E(t)}</figcaption></figure>'
    for ext in ('mp4', 'webm'):
        if os.path.exists(os.path.join(IMG_DIR, f'{k}.{ext}')):
            return f'<figure class="shot"{ws}><video src="images/{k}.{ext}" controls muted loop playsinline preload="metadata" aria-label="{E(t)}"></video><figcaption>{E(t)}</figcaption></figure>'
    return f'<div class="ph"{ws}>{PH_ICON}<span>Placeholder<br>{E(t)}</span></div>'

# skill icons
SI = {
 'fea':'<path d="M3 20h18M5 20V9l7-5 7 5v11"/><path d="M5 9l14 11M19 9L5 20M12 4v16"/>',
 'calc':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M14 11h2M8 15h2M14 15h2"/>',
 'search':'<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
 'test':'<path d="M9 3h6M10 3v6l-5 9a2 2 0 002 3h10a2 2 0 002-3l-5-9V3"/>',
 'doc':'<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
 'dyn':'<circle cx="7" cy="17" r="3"/><path d="M9.5 15.5L19 6M15 5h5v5"/>',
 'frame':'<path d="M4 20V4M4 20h16"/><path d="M4 20l9-9M13 11h5M13 11V6"/>',
 'code':'<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
 'mem':'<rect x="4" y="6" width="16" height="12" rx="1"/><path d="M8 6V3M12 6V3M16 6V3M8 21v-3M12 21v-3M16 21v-3"/>',
 'api':'<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.3 11l7.4-3.8M8.3 13l7.4 3.8"/>',
 'map':'<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 'wave':'<path d="M2 12c2-6 4-6 6 0s4 6 6 0 4-6 6 0"/>',
 'gear':'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
 'cad':'<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
 'team':'<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20c0-3.5 2.7-6 6-6s6 2.5 6 6M14 20c0-2.6 1.4-4.6 3-4.6s4 1.8 4 4.6"/>',
 'mill':'<path d="M10 2h4v7l-1 3h-2l-1-3z"/><path d="M3 16h18v5H3z"/><path d="M12 12v4"/>',
 'ruler':'<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
}
def skills(items):
    out = []
    for ic, t, d in items:
        out.append(f'<div class="skill"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SI[ic]}</svg><div><b>{t}</b><span>{d}</span></div></div>')
    return '\n'.join(out)

# tile art (drawn on green)
B, W, S = 'var(--brass)', 'var(--ink)', 'var(--alt)'
def gear_d(cx, cy, n, r):
    import math
    pts = []
    for i in range(n):
        a = i * 2 * math.pi / n; p = 2 * math.pi / n
        for f, rr in [(-.5, r - 4), (-.27, r - 4), (-.17, r + 3), (.17, r + 3), (.27, r - 4)]:
            t = a + f * p; pts.append(f'{cx + rr * math.cos(t):.1f},{cy + rr * math.sin(t):.1f}')
    return 'M' + 'L'.join(pts) + 'Z'
ART = {
 'hyatt': f'<svg viewBox="0 0 200 120"><path d="M20 12h160" stroke="{W}" stroke-width="3"/><path d="M92 12v54M108 52v50" stroke="{W}" stroke-width="4"/><rect x="40" y="52" width="120" height="14" fill="none" stroke="{B}" stroke-width="3"/><rect x="40" y="90" width="120" height="14" fill="none" stroke="{B}" stroke-width="3"/><rect x="84" y="66" width="16" height="6" fill="{S}"/><path d="M60 72l-8 10M150 72l6 9" stroke="{S}" stroke-width="2.5"/></svg>',
 'jack': f'<svg viewBox="0 0 200 120"><rect x="62" y="16" width="86" height="86" fill="none" stroke="{B}" stroke-width="4" transform="rotate(-14 105 59)"/><g transform="rotate(25 100 76)"><path d="M86 76h28M100 62v28" stroke="{W}" stroke-width="3"/><circle cx="86" cy="76" r="4.5" fill="{S}"/><circle cx="114" cy="76" r="4.5" fill="{S}"/><circle cx="100" cy="62" r="4.5" fill="{S}"/><circle cx="100" cy="90" r="4.5" fill="{S}"/></g><path d="M30 58q8-12 16 0t16 0" stroke="{W}" stroke-width="2" fill="none" opacity=".6"/></svg>',
 'debugger': f'<svg viewBox="0 0 200 120"><rect x="30" y="14" width="140" height="92" rx="8" fill="none" stroke="{B}" stroke-width="3"/><path d="M30 30h140" stroke="{B}" stroke-width="2"/><circle cx="48" cy="48" r="4" fill="{S}"/><path d="M60 48h62M60 62h84M60 76h50M60 90h70" stroke="{W}" stroke-width="4" stroke-linecap="round"/><rect x="56" y="55" width="92" height="14" rx="2" fill="{W}" opacity=".18"/></svg>',
 'cta': f'<svg viewBox="0 0 200 120"><path d="M70 22v92" stroke="{W}" stroke-width="5"/><rect x="40" y="10" width="60" height="34" rx="4" fill="{B}"/><path d="M52 22h36M52 32h24" stroke="var(--panel)" stroke-width="4"/><rect x="108" y="40" width="70" height="56" rx="6" fill="none" stroke="{W}" stroke-width="3"/><path d="M118 56h40M118 68h50M118 80h30" stroke="{W}" stroke-width="3"/><circle cx="168" cy="80" r="4" fill="{S}"/></svg>',
 'vibration': f'<svg viewBox="0 0 200 120"><rect x="14" y="44" width="14" height="32" fill="none" stroke="{W}" stroke-width="2.5"/><path d="M28 56 C60 54 80 56 104 50 C130 44 150 38 184 30 L186 46 C150 56 130 64 104 66 C80 68 60 66 28 64Z" fill="{B}"/><path d="M28 60 C80 60 120 80 186 92" stroke="{S}" stroke-width="2" stroke-dasharray="4 4" fill="none"/><path d="M28 60h160" stroke="{W}" stroke-dasharray="14 4 3 4" opacity=".6"/></svg>',
 'gearbox': f'<svg viewBox="0 0 200 120"><path d="{gear_d(62,62,17,22)}" fill="{B}"/><circle cx="62" cy="62" r="7" fill="var(--panel)"/><path d="{gear_d(128,58,30,40)}" fill="{B}" opacity=".85"/><circle cx="128" cy="58" r="12" fill="var(--panel)"/><circle cx="128" cy="58" r="5" fill="{W}"/></svg>',
 'brake': f'<svg viewBox="0 0 200 120"><path d="M40 118a70 70 0 01120 0" stroke="{W}" stroke-width="10" fill="none" opacity=".4"/><path d="M68 92V40q0-14 14-18l18-6 18 6q14 4 14 18v52" stroke="{B}" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="100" cy="18" r="6" fill="{S}"/><rect x="60" y="88" width="16" height="10" fill="{W}"/><rect x="124" y="88" width="16" height="10" fill="{W}"/></svg>',
 'cfd': f'<svg viewBox="0 0 200 120"><rect x="52" y="8" width="96" height="104" rx="3" fill="none" stroke="{W}" stroke-width="2.5"/><rect x="66" y="22" width="68" height="76" rx="18" fill="none" stroke="{B}" stroke-width="9"/><path d="M100 22v18M100 80v18M66 60h16M118 60h16" stroke="{B}" stroke-width="9" stroke-linecap="round"/><circle cx="100" cy="60" r="7" fill="{S}"/></svg>',
 'mfg': f'<svg viewBox="0 0 200 120"><rect x="88" y="6" width="24" height="20" fill="{W}"/><path d="M92 26h16v34l-8 8-8-8z" fill="{B}"/><path d="M95 30l10 8M95 42l10 8M95 54l8 6" stroke="#f4f6f8" stroke-width="2"/><path d="M30 76h140v30H30z" fill="none" stroke="{W}" stroke-width="3"/><path d="M60 76v-6h40" stroke="{S}" stroke-width="3" fill="none"/><path d="M40 92h20M70 92h20M120 92h40" stroke="{W}" stroke-width="2" opacity=".5"/></svg>',
}

P = []  # projects in order
def proj(**k):
    P.append(k)
    for m in MEDIA:
        if m[2] is None: m[2] = k['slug']

proj(slug='hyatt', cat='struct', title='Hyatt Regency walkway collapse', course='ME 328', term='2025', team='Individual',
 role='Analysis, FEA and report', one='Forensic FEA of the box-beam hanger connection behind the 1981 Kansas City collapse.',
 chips=['Abaqus','FEA','Failure analysis'], fig='40.7 kips',
 kpis=[('20.3 kips','Load on the 4th-floor beam in the original design'),('40.7 kips','Load after the as-built rod change'),('~21 kips','Actual load at collapse, per the NBS report'),('3','FEA cases modelled')],
 skills=[('fea','Finite element analysis in Abaqus','Built a box-beam model of two A36 C-channels and ran three load cases.'),('calc','Hand calculations and statics','Worked out connection capacity by hand (40.6 kips) to check the FEA.'),('search','Failure analysis','Traced the collapse to a design change and tested whether the original would have held.'),('test','Test planning','Specified pull, fatigue, tensile and multi-rod tests to validate the model.'),('doc','Technical writing','Wrote an evidence-led report with a clear engineering opinion and citations.')],
 body='''<div class="cols"><div class="prose">
<h3>The event</h3><p>On July 17, 1981 two suspended walkways at the Hyatt Regency in Kansas City collapsed, killing 114 people and injuring 216. It remains one of the worst structural failures in US history. The cause traced back to an unvalidated change at the fourth-floor hanger connection.</p>
<h3>The design change</h3><p>The original design ran one continuous steel rod from the ceiling through the fourth-floor box beam down to the second-floor beam. That beam only had to carry its own walkway, about 20.3 kips. As built, the rod was split in two, so the fourth-floor connection carried both walkways: about 40.7 kips.</p>
<h3>Model</h3><ul class="pts"><li>Box beam of two A36 steel C-channels welded toe to toe: d = 8.5 in, t<sub>w</sub> = 0.179 in, b<sub>f</sub> = 1.874 in.</li><li>Yield strength 36,000 psi, E = 30,000,000 psi, Poisson ratio 0.3.</li><li>Hand calculations showed a code-compliant connection should carry 40.6 kips. The NBS investigation found it failed with only about 20.3 to 21 kips on it.</li></ul>
<h3>Findings</h3><ul class="pts"><li><b>As-built redesign at 40.6 kips:</b> failed well short of the design requirement.</li><li><b>Original design at 20.3 kips:</b> would also have fallen short, so the original concept was not safe either.</li><li><b>My reinforced variant</b> (stiffeners plus a bearing plate): moved the problem into bending and opened the weld. A real fix needed more section inertia, more material or more rods sharing the load.</li></ul>
<p>My conclusion: this was not a freak event but a poorly designed system.</p>
<h3>Recommended further testing</h3><ul class="pts"><li>Physical pull test of a welded C-channel prototype to get the true failure load.</li><li>Cyclic low-amplitude loading in a hydraulic frame to simulate foot traffic and fatigue.</li><li>Tensile tests on salvaged beam steel to confirm the 36 ksi yield assumption.</li><li>Multi-rod test at half load to check that more rods would have prevented failure.</li></ul>
</div><div>
<div class="hy"><figure><figcaption>Original design</figcaption><svg viewBox="0 0 280 300" id="hyA"></svg></figure><figure><figcaption>As built</figcaption><svg viewBox="0 0 280 300" id="hyB"></svg></figure></div>
<div class="bars" aria-label="Load on the fourth floor connection"><div class="bar"><span>Original design</span><i style="width:49.9%"></i><em>20.3 kips</em></div><div class="bar"><span>As built</span><i class="r" style="width:100%"></i><em>40.7 kips</em></div><div class="bar"><span>Load at collapse</span><i style="width:51.6%;background:var(--mute)"></i><em>~21 kips</em></div></div>
<div class="phs" style="margin-top:18px">''' + ph('Abaqus/Explicit simulation of the hanger connection, von Mises stress', True) + '''</div>
</div></div>''')

proj(slug='jack', cat='dyn', title='Jack in a shaking cup', course='ME 314 final project', term='2025', team='Individual',
 role='Modelling and simulation', one='Lagrangian simulation of a jack bouncing inside a shaking, spinning cup, with elastic impacts.',
 chips=['Python','Lagrangian mechanics','Impacts'], fig='16 constraints',
 kpis=[('6 DOF','Cup and jack configuration'),('16','Impact constraint equations'),('16×6','Constraint Jacobian ∂φ/∂q'),('3','External forcing inputs')],
 skills=[('dyn','Lagrangian mechanics','Derived the forced Euler-Lagrange equations for two coupled rigid bodies.'),('frame','Rigid-body transforms','Built frames and transforms for every wall and every jack mass.'),('wave','Impact dynamics','Wrote impact update laws from the constraint Jacobian and picked the physical solution.'),('code','Symbolic and numerical computing','Used Python and SymPy to derive, solve and animate the system.'),('search','Debugging simulations','Found why the jack escaped the cup and fixed the impact tolerance.')],
 body='''<div class="cols"><div class="prose">
<h3>The problem</h3><p>A jack, modelled as four point masses on a cross, bounces inside a cup that is shaken up and down and spun. The goal was a physically correct simulation built from first principles.</p>
<h3>Approach</h3><ul class="pts"><li><b>Kinematics.</b> Frames on the cup, each wall's centre of mass and each jack mass, linked by rigid-body transforms.</li><li><b>Energy.</b> Cup kinetic energy from body velocity V<sub>b</sub> = (g<sup>-1</sup>ġ)<sup>∨</sup>; jack kinetic energy from point-mass velocities; potential energy from heights.</li><li><b>Dynamics.</b> L = KE<sub>jack</sub> + KE<sub>cup</sub> − PE<sub>jack</sub> − PE<sub>cup</sub>, solved with forcing: m<sub>cup</sub>g upward, a cosine shake, and a torque on θ.</li><li><b>Constraints.</b> Each jack mass expressed in each wall's frame gives 16 constraint equations φ.</li><li><b>Impacts.</b> When −ε &lt; φ &lt; ε, solve the impact equations with the Jacobian ∂φ/∂q, keeping the solution with λ ≠ 0.</li></ul>
<h3>What I learned debugging it</h3><p>Early runs let the jack fall out of the cup. Within one time step φ could jump from just below −ε to just above ε, so the impact was never detected. Widening ε caught every impact; widening it too far caused false ones. The remaining artefact is that impacts register a hair before contact, which a smaller tolerance and time step would fix at higher compute cost.</p>
</div><div>
<div class="card"><div class="fig" style="min-height:380px"><canvas id="jackCv" aria-label="Animated jack bouncing inside a shaking, rotating cup"></canvas></div></div>
<div class="ctl"><button id="jackPause" aria-pressed="false">Pause</button><button id="jackKick">Kick the jack</button></div>
<p class="cap">Live browser sketch of the same scenario with elastic impacts, simplified from the full model. The recording below is the actual simulation.</p>
<div class="phs" style="margin-top:16px">''' + ph('Simulation of the jack bouncing in the shaking cup', True) + ph('Cup with its frames and their corresponding geometric transformations', True) + ph('Jack with its frames and their corresponding geometric transformations', True) + '''</div>
</div></div>''')

proj(slug='debugger', cat='soft', title='nuPython debugger and interpreter', course='CS 211, projects 4 to 6', term='Winter 2026', team='Individual',
 role='Design, implementation, testing', one='A gdb-style debugger, memory module and executor for a subset of Python, in C and C++.',
 chips=['C','C++','Google Test'], fig='3 modules',
 kpis=[('10','Debugger commands'),('12','RAM module functions'),('0','Memory leaks under Valgrind'),('6','Value types supported')],
 skills=[('code','C and C++ programming','Wrote the debugger in C++ and the RAM module and executor in C.'),('mem','Memory management','Built a dynamically resizing memory with no leaks, checked with Valgrind.'),('test','Unit testing','Designed a Google Test suite against the RAM module specification.'),('frame','Interpreter design','Walked parser program graphs to step, break and execute statements.'),('team','Professional workflow','Worked in Docker with Git version control, as on a software team.')],
 body='''<div class="cols"><div class="prose">
<h3>What it does</h3><p>Given a nuPython program, a programmer can load it, step through it line by line, set breakpoints, run to them, and inspect variables and memory, like gdb for C.</p>
<h3>Three parts</h3><ul class="pts"><li><b>Debugger (C++).</b> Commands s, r, b, rb, lb, p, sm, ss, w and q, driven over the program graph from the nuPython parser.</li><li><b>RAM module (C).</b> Twelve functions for a dynamically resizing memory of typed values: int, real, string, boolean, pointer and None. Implemented to a header spec I could not change, with no leaks, plus my own Google Test unit tests.</li><li><b>Executor (C).</b> Runs straight-line code: assignments, binary expressions and calls to input(), int(), float() and print(), reporting semantic errors with line numbers.</li></ul>
<h3>Why it matters to a mechanical engineer</h3><p>The same habits carry into engineering software: tight specs, careful memory handling, and tests that prove each function before integration.</p>
</div><div>
<div class="term"><div class="tb"><span>nuPython debugger</span><span>Click a line to toggle a breakpoint</span></div>
<div class="dbg"><div class="code" id="code"></div><div class="mem"><table><thead><tr><th>addr</th><th>name</th><th>type</th><th>value</th></tr></thead><tbody id="mem"></tbody></table></div></div>
<div class="out" id="out" aria-live="polite"></div>
<form class="prompt" id="dbgForm"><span>&gt;</span><input id="dbgIn" autocomplete="off" spellcheck="false" aria-label="Debugger command" placeholder="s, r, w, b 5, rb 5, lb, p x, sm, ss, h"></form></div>
<div class="ctl"><button data-cmd="s">s  Step</button><button data-cmd="r">r  Run</button><button data-cmd="ss">ss  State</button><button data-cmd="reset">Reset</button></div>
<p class="cap">A working replica of the command set. The sample program reads x = 2 as its input.</p>
</div></div>''')

proj(slug='cta', cat='soft', title='Campus map and CTA bus tracker', course='CS 211, projects 2 and 3', term='Winter 2026', team='Individual',
 role='Design and implementation', one='An OpenStreetMap app for the Evanston campus with live CTA bus arrival predictions, in C++.',
 chips=['C++','libcurl','JSON'], fig='Live API',
 kpis=[('1000s','OSM nodes parsed from XML'),('2','Nearest stops per building, north and south'),('1','Live web API integrated')],
 skills=[('code','Object-oriented C++','Classes for nodes, buildings, footways and amenities, with inheritance to share code.'),('frame','Data structures and STL','Moved node storage to a map and replaced nested loops with STL algorithms.'),('api','Web APIs','Called the CTA Bus Tracker with libcurl and parsed JSON predictions.'),('map','Geospatial computing','Computed great-circle distances to find the nearest fast food and bus stops.'),('search','Robust error handling','Handled missing predictions and failed requests without crashing.')],
 body='''<div class="cols"><div class="prose">
<h3>What it does</h3><p>The app loads Northwestern's campus OpenStreetMap export and answers practical questions: what is in a building, where the nearest fast food is, and when the next bus will reach the closest stop.</p>
<h3>How I built it</h3><ul class="pts"><li>Parsed nodes and ways from the OSM XML with TinyXML into C++ classes.</li><li>Refactored nodes from a vector to a map for fast lookup by id.</li><li>Used inheritance to remove duplicated code between buildings and amenities.</li><li>Added an f command that finds the nearest fast food from each building's centroid.</li><li>Loaded CTA stops, found the nearest northbound and southbound stop for any building, and called the CTA Bus Tracker API with libcurl, parsing JSON into arrival predictions.</li></ul>
</div><div>
<div class="ctl" style="margin:0 0 12px" role="group" aria-label="Building to look up" id="ctaPick"><span>Run the b command for</span></div>
<div class="term"><div class="tb"><span>Program output</span><span id="ctaCmd">&gt; b Mudd</span></div><div class="out" id="ctaOut" aria-live="polite" style="height:auto;min-height:190px"></div></div>
<p class="cap">A replica of what the program prints in the terminal; that text output is the whole interface. Arrival times here are sample values, not live CTA data.</p>
</div></div>''')

proj(slug='vibration', cat='dyn', title='Vibrations of a home-run ball', course='ME 363 Mechanical Vibrations', term='Spring 2025', team='Individual',
 role='FEM code, convergence, modulus fit', one='FEM and laser vibrometry of wood and aluminum bats to explain the sting of a mishit.',
 chips=['MATLAB','FEM','Modal testing'], fig='<1% error',
 kpis=[('<1%','Error on half the measured modes'),('73.2 GPa','Aluminum bat modulus, fitted'),('12.1 GPa','Wood modulus, transverse'),('~130','Nodes in the taper at convergence')],
 skills=[('fea','Finite element method','Assembled Euler-Bernoulli mass and stiffness matrices and solved the eigenproblem.'),('wave','Experimental modal analysis','Measured bat response with a laser vibrometer under fixed-free conditions.'),('calc','Signal processing','Picked natural frequencies from FFT magnitude spectra.'),('search','Model fitting','Tuned Young\'s modulus by minimising mean squared error against test data.'),('code','MATLAB data pipeline','Wrote a parser that cleaned raw vibrometer files and extracted time and velocity data.')],
 body='''<div class="card"><div class="batfig"><svg id="batSvg" role="img" aria-label="Bat clamped at the grip oscillating in its selected bending mode"></svg></div>
<div class="ctl"><span>Bending mode</span><button data-mode="0" aria-pressed="true">Mode 1</button><button data-mode="1" aria-pressed="false">Mode 2</button><button data-mode="2" aria-pressed="false">Mode 3</button><span style="margin-left:12px">Bat</span><button data-bat="wood" aria-pressed="true">Wood</button><button data-bat="al" aria-pressed="false">Aluminum</button></div>
<div class="readout" aria-live="polite"><div><small>Measured</small><b id="rMeas">16.0 Hz</b></div><div><small>FEM model</small><b id="rFem">14.96 Hz</b></div><div><small>Error</small><b id="rErr">6.6%</b></div></div>
<p class="cap">True cantilever mode shapes, motion slowed for viewing. Transverse values shown for the wooden bat.</p></div>
<div class="cols" style="margin-top:36px"><div class="prose">
<h3>The question</h3><p>Players feel a sting when they miss the sweet spot, and that same vibration costs distance. I set out to find how material and geometry shape a bat's bending modes, and whether that helps explain why Major League Baseball requires solid wood.</p>
<h3>Model</h3><ul class="pts"><li>Each bat split into knob, grip, taper and barrel; Euler-Bernoulli beam elements with three DOF per node (u, v, φ).</li><li>Fixed at the grip, free at the barrel. Wood is solid; the aluminum bat has a 2 mm wall.</li><li>Densities from measured mass and volume: 691 kg/m³ wood, 5245 kg/m³ aluminum composite.</li><li>Convergence study until frequencies changed by less than 1% (64 to 130 nodes per section).</li></ul>
<h3>Experiment</h3><ul class="pts"><li>Bats clamped at the handle and struck at each end, top and side, with velocity recorded by laser vibrometer.</li><li>MATLAB parser for the raw files, FFT peaks for the first two modes, then MSE fit of Young's modulus.</li><li>Wood is orthotropic, so it needed separate axial (10.6 GPa) and transverse (12.1 GPa) moduli.</li></ul>
<h3>What I found</h3><p>The wooden bat has lower natural frequencies and likely more damping, which fits its preferred feel. The aluminum bat is stiffer with higher frequencies, consistent with its different performance and league restrictions.</p>
</div><div>
<div class="scroll"><table class="data"><thead><tr><th>Mode</th><th class="l">Bat, direction</th><th>Measured Hz</th><th>FEM Hz</th><th>Error</th></tr></thead><tbody>
<tr><td>1</td><td class="l">Wood, axial</td><td>15.23</td><td>14.0</td><td>8.1%</td></tr><tr><td>2</td><td class="l">Wood, axial</td><td>222.07</td><td>221.3</td><td>0.35%</td></tr><tr><td>1</td><td class="l">Wood, transverse</td><td>16.02</td><td>14.96</td><td>6.6%</td></tr><tr><td>2</td><td class="l">Wood, transverse</td><td>236.37</td><td>236.4</td><td>0.44%</td></tr><tr><td>1</td><td class="l">Aluminum</td><td>20.51</td><td>23.63</td><td>15%</td></tr><tr><td>2</td><td class="l">Aluminum</td><td>295.3</td><td>295.3</td><td>0.008%</td></tr></tbody></table></div>
<h3 style="margin:26px 0 10px">Bending mode shapes from the FEM</h3>
<div class="phs">''' + ph('Bending mode shapes, wooden bat, axial direction', True) + '''</div>
</div></div>
<div class="two">''' + ph('Bending mode shapes, wooden bat, transverse direction') + ph('Bending mode shapes, aluminum bat') + '''<h3 class="span">Convergence and measured response</h3>''' + ph('Frequency convergence, first two modes of each bat') + ph('Frequency response, wooden bat struck on top at the barrel') + ph('Frequency response, aluminum bat struck on top at the barrel') + '''</div>''')

proj(slug='gearbox', cat='design', title='Two-stage gearbox: shaft, gear and bearing design', course='ME 315 Theory of Machines', term='Fall 2025', team='Individual',
 role='Shaft system 1 and overall results', one='A 65 kW, 3000 to 360 rpm spur gear transmission designed for five years of infinite-life service.',
 chips=['NX CAD','Fatigue design','Bearings'], fig='65 kW',
 kpis=[('65 kW','Transmitted power'),('3000 → 361','Input to output rpm'),('1.87','Shaft 1 Goodman factor of safety'),('3,646 M','Bearing revolutions at 99% reliability')],
 skills=[('gear','Shaft fatigue design','Goodman line with Marin factors and von Mises stresses to size shaft 1.'),('calc','Gear rating','Bending and contact stress checks with dynamic, size and hardness factors.'),('ruler','Bearing selection','L10 life adjusted to 99% reliability to choose an SKF 6409.'),('cad','CAD and drawings','NX models, assembly and part drawings with fits and tolerances.'),('dyn','Belt drive analysis','Flat-belt tensions from the capstan equation to load the input shaft.'),('frame','System-level design','Sized three shafts, four gears and their bearings to work as one transmission.')],
 body='''<div class="card" style="background:var(--hbg)"><div class="gearfig" style="height:clamp(260px,34vw,420px)"><svg id="gearSvg" role="img" aria-label="The two-stage gear train turning at its design ratios"></svg></div>
<div class="rpm" style="padding:0 6px 4px"><span>Shaft 1 <b>3000 rpm</b></span><span>Shaft 2 <b>1041 rpm</b></span><span>Shaft 3 <b>360 rpm</b></span><span>Scroll to turn the input shaft</span></div></div>
<div class="cols" style="margin-top:36px"><div class="prose">
<h3>The brief</h3><p>Design a transmission that takes 65 kW at 3000 rpm from a belt-driven input and delivers it at about 360 rpm, with every component meeting a 1.27 factor of safety and lasting five years at 99% reliability.</p>
<h3>Shaft 1</h3><ul class="pts"><li><b>Loads.</b> Flat-belt pulley tensions from F<sub>2</sub>/F<sub>1</sub> = e<sup>μθ</sup>: F<sub>1</sub> = 109 N, F<sub>2</sub> = 522 N, so 631 N on the shaft, plus gear tangential and radial forces. Reactions solved at bearings B and D.</li><li><b>Critical section.</b> Shear, moment and torque diagrams in both planes put it at G−: M<sub>max</sub> = 232 N·m, T<sub>max</sub> = 207 N·m.</li><li><b>Fatigue.</b> 1050 steel, keyway 14 × 4.5 mm, K<sub>f</sub> = K<sub>fs</sub> = 1.6. Marin factors brought the endurance limit from 275 to 100 MPa. Goodman governs over yield.</li><li><b>Sizing.</b> 30 mm failed the target; stepping up 1 mm at a time gave a 40 mm minimum. I used 45 mm so the bearing mounts cleanly.</li><li><b>Gear 1.</b> Spur gears, chosen for pure radial loads and simpler machining. Pinion harder than its mate, Q<sub>v</sub> = 10.</li><li><b>Bearing.</b> Required C = 43.6 kN; the SKF 6409 is rated 76.1 kN. Adjusting L10 to 99% reliability (×0.21) gives 3,646 million revolutions, about 20,250 hours, enough for five years.</li></ul>
</div><div>
<h3 style="margin-bottom:10px">Gear train</h3>
<div class="scroll"><table class="data"><thead><tr><th class="l">Gear</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead><tbody>
<tr><td>Teeth</td><td>17</td><td>49</td><td>17</td><td>49</td></tr><tr><td>Module, mm</td><td>5</td><td>5</td><td>6</td><td>6</td></tr><tr><td>Torque, N·m</td><td>207</td><td>596</td><td>596</td><td>1724</td></tr><tr><td>Hardness, HB</td><td>400</td><td>250</td><td>450</td><td>375</td></tr><tr><td>Contact FOS</td><td>1.43</td><td>1.76</td><td>1.15</td><td>1.15</td></tr><tr><td>Bending FOS</td><td>2.91</td><td>1.64</td><td>1.16</td><td>1.16</td></tr></tbody></table></div>
<h3 style="margin:24px 0 10px">Shafts and bearings</h3>
<div class="scroll"><table class="data"><thead><tr><th class="l">Shaft</th><th>1</th><th>2</th><th>3</th></tr></thead><tbody>
<tr><td>Speed, rpm</td><td>3000</td><td>1041</td><td>360</td></tr><tr><td>Max torque, N·m</td><td>207</td><td>596</td><td>1724</td></tr><tr><td>Goodman FOS</td><td>1.87</td><td>2.59</td><td>1.36</td></tr><tr><td>Bearing</td><td>SKF 6409</td><td>SKF 6411</td><td>SKF 6411</td></tr><tr><td>Bearing life, years</td><td>5.56</td><td>2.75</td><td>5</td></tr></tbody></table></div>
<p class="cap">Lowest factor of safety anywhere in the design: 1.15.</p>
</div></div>
''' + gal('Final gearbox assembly, rendered animation', 'Shaft 1 assembly drawing', 'Shaft 1 part drawing', 'Gear 1 drawing'))

proj(slug='brake', cat='design', title='Bike caliper brake system', course='ME 240 final design project', term='Spring 2025', team='Individual',
 role='Concepts, CAD, FEA, prototyping', one='A lighter brake caliper designed to ISO 4210, iterated through printed prototypes and testing.',
 chips=['CAD','FEA','ISO 4210'], fig='~35% lighter',
 kpis=[('~35%','Weight reduction'),('3','Design iterations'),('±1 mm','Toleranced pivot adjustment')],
 skills=[('doc','Needs and metrics','Set targets from ISO 4210 for strength, stopping distance and actuation force.'),('fea','FEA and optimisation','Removed material along the load path while keeping safety margins.'),('test','Prototyping and testing','Built and tested printed calipers, then fed results into the next design.'),('ruler','GD&T','Controlled fit and alignment on critical features such as the pivot.'),('mill','Design for manufacture','Weighed casting, forging and CNC machining for different production volumes.')],
 body='''<div><div class="prose">
<h3>The brief</h3><p>Design, build and test a bicycle brake caliper that meets ISO 4210 safety requirements for structural strength, stopping distance and actuation force, while cutting weight.</p>
<h3>What I did</h3><ul class="pts"><li>Set early concepts and project objectives against the ISO 4210 metrics.</li><li>Reduced weight about 35% across three iterations through CAD modelling and structural optimisation, checking each version with FEA.</li><li>Coordinated prototype fabrication and testing, refining geometry between test rounds.</li><li>Applied GD&amp;T to critical features, including a ±1 mm pivot adjustment, to control fit, function and alignment.</li><li>Assessed how an aluminum version would be made at scale, comparing casting, forging, CNC machining and additive manufacturing for an entry-level bike, a high-performance road bike and a custom frame shop.</li></ul>
</div></div>
''' + gal('Three caliper design iterations in CAD', 'Von Mises stress in the right and left caliper arms', 'Displacement of the right and left caliper arms', 'Topology-optimised left arm and caliper, von Mises stress'))

proj(slug='cfd', cat='comp', title='Pattern formation with the Gray-Scott model', course='ME 423 Computational Fluid Dynamics', term='Fall 2026', team='Individual',
 role='Solver, verification, analysis', one='A finite-volume solver for two coupled reaction-diffusion equations that grows self-organising patterns from a small seed.',
 chips=['MATLAB','Finite volume','Sparse solvers'], fig='6,400 cells',
 kpis=[('6,400','Cells per species, 80 × 80 grid'),('10,000','Time steps to t = 5000'),('2','Coupled nonlinear PDEs'),('1','Matrix factorisation per species, reused every step')],
 skills=[('frame','Finite-volume discretisation','Built the 2D five-point diffusion operator cell by cell.'),('dyn','Semi-implicit time stepping','Diffusion implicit for stability, nonlinear reaction terms explicit.'),('mem','Sparse linear algebra','Assembled sparse matrices and factorised them once before the time loop.'),('ruler','Boundary conditions','Zero-flux boundaries built into the boundary cell coefficients.'),('test','Verification','Conservation checks and a time-step sensitivity study.'),('code','MATLAB','Vectorised source terms, snapshots and plotting of the evolving fields.')],
 body='''<div class="card"><div class="gsbox"><canvas id="gsCv" width="80" height="80" aria-label="Live Gray-Scott simulation of chemical v concentration"></canvas>
<div class="gsside"><div class="readout"><div><small>Time</small><b id="gsT">0</b></div><div><small>Max v</small><b id="gsMax">0.25</b></div></div>
<div class="gsbar" aria-hidden="true"><span>0</span><i></i><span>0.35</span></div>
<div class="ctl"><button id="gsPlay" aria-pressed="true">Pause</button><button id="gsReset">Restart</button></div>
<div class="ctl"><span>Speed</span><button data-gs="10" aria-pressed="true">1×</button><button data-gs="40" aria-pressed="false">4×</button><button data-gs="120" aria-pressed="false">12×</button></div>
<p class="cap">Concentration of v, with the same parameters as my solver (F = 0.035, k = 0.060, D<sub>u</sub> = 0.16, D<sub>v</sub> = 0.08, Δt = 0.5). This browser version steps explicitly, so timing and the final pattern differ slightly from my MATLAB results below.</p></div></div></div>
<div class="cols" style="margin-top:36px"><div class="prose">
<h3>The problem</h3><p>The Gray-Scott model describes two chemicals that diffuse and react. Chemical u is fed in, v consumes it to make more of itself, and v decays. Started from a small square of v, the system organises itself into rings, stripes and labyrinths with no pattern imposed from outside.</p>
<p class="eq">∂u/∂t = D<sub>u</sub>∇²u − uv² + F(1 − u)<br>∂v/∂t = D<sub>v</sub>∇²v + uv² − (F + k)v</p>
<h3>Method</h3><ul class="pts"><li>80 × 80 finite-volume grid: 6,400 unknowns per species.</li><li>Semi-implicit scheme: diffusion is implicit, and the nonlinear coupling uv² is taken from the previous step. That decouples u and v into two linear systems.</li><li>Because D<sub>u</sub>, D<sub>v</sub> and the mesh never change, both sparse five-diagonal matrices are factorised once before the loop, so each of the 10,000 steps needs only fast back-substitutions.</li><li>Zero-flux boundaries, applied by adjusting the coefficients of the boundary cells.</li></ul>
<h3>Verification</h3><ul class="pts"><li><b>Conservation.</b> With the reactions off, the totals of u and v stay constant to four decimal places for 5,000 time units, so the zero-flux boundaries leak nothing.</li><li><b>Steady state.</b> A uniform u = 1, v = 0 field stays exactly unchanged, as it should.</li><li><b>Time step.</b> Smaller steps give the same kind of pattern with features slightly shifted, the expected effect of time truncation error.</li></ul>
<h3>What I found</h3><p>The seed starts as a solid square and expands into a hollow ring with rounded edges. By t = 2500 it has become a labyrinth buckling inwards from the sides, and the labyrinth then breaks apart, with sections heading towards the domain boundary.</p>
</div><div>
<h3 style="margin-bottom:10px">Parameters</h3>
<div class="scroll"><table class="data"><thead><tr><th class="l">Quantity</th><th>Value</th></tr></thead><tbody>
<tr><td>Domain</td><td>80 × 80</td></tr><tr><td>Grid</td><td>80 × 80 cells</td></tr><tr><td>Diffusivity D<sub>u</sub></td><td>0.16</td></tr><tr><td>Diffusivity D<sub>v</sub></td><td>0.08</td></tr><tr><td>Feed rate F</td><td>0.035</td></tr><tr><td>Kill rate k</td><td>0.060</td></tr><tr><td>Time step Δt</td><td>0.5</td></tr><tr><td>Final time</td><td>5000</td></tr></tbody></table></div>
<h3 style="margin:24px 0 10px">Initial condition</h3><p>u = 1 and v = 0 everywhere, except an 8 × 8 square in the centre with u = 0.5 and v = 0.25 plus a small random perturbation.</p>
</div></div>
''' + gal('v concentration from t = 0 to t = 5000', 'Conservation checks, total u and v held constant') + '''<div class="narrow">''' + gal('Pattern at t = 5000 for two time steps') + '''</div>
<h3 style="margin:40px 0 6px">Building up to it: verifying a 2D solver</h3>
<p>Earlier in the course I solved unsteady advection-diffusion in a cellular flow, u = sin x cos y, v = −cos x sin y, and compared it with the exact solution T = e<sup>−2t</sup> cos x cos y.</p>
<div class="two">''' + ph('Numerical solution at t = 1 s') + ph('Exact solution at t = 1 s') + '''</div>''')

proj(slug='mfg', cat='design', title='Manufacturing processes and CNC machining', course='Manufacturing Processes, Northwestern', term='Fall 2025', team='Individual',
 role='Machinist and analyst', one='Hands-on CNC milling, injection moulding, sand casting, 3D printing and welding, with metrology and process comparison.',
 chips=['CNC','Casting','Metrology'], fig='5 processes',
 kpis=[('5','Processes used hands-on'),('Mill → mould','Machined a mold, then moulded parts in it'),('2','Families compared: additive vs subtractive')],
 skills=[('mill','CNC milling','Facing, pocketing and drilling on a CNC mill, plus tapped holes for mounting.'),('cad','Injection moulding','Moulded plastic parts in a mold I machined myself.'),('gear','Sand casting','Packed a two-part sand mold around a pattern and cast a metal anvil.'),('test','3D printing','Printed FDM parts and compared them with machined ones.'),('frame','Welding','Operated welding equipment to join metal parts.'),('ruler','Metrology','Measured parts to check precision against design intent.'),('calc','Process selection','Compared cost, precision and throughput of additive and subtractive methods.')],
 body='''<div class="procnav">
<a href="#p-cnc"><b>CNC milling</b><span>Subtractive</span></a>
<a href="#p-inj"><b>Injection moulding</b><span>Forming</span></a>
<a href="#p-cast"><b>Sand casting</b><span>Casting</span></a>
<a href="#p-am"><b>3D printing</b><span>Additive</span></a>
</div>
<p style="margin-top:22px">Each process taught me what it can and can't hold: tolerances, surface finish, cost and speed. Those lessons shaped how I toleranced the gearbox shaft drawings and judged manufacturability on the brake caliper. I also operated welding equipment and ran metrology on finished parts.</p>
<section class="proc" id="p-cnc"><h3>CNC milling</h3>
<p>I milled a metal mold on a CNC mill: faced the stock, cut the rectangular pocket and the five conical features that form the part, then drilled and tapped holes in the back face for mounting.</p>
<div class="chips"><span>Facing</span><span>Pocketing</span><span>Drilling and tapping</span><span>Workholding and setup</span><span>Surface finish</span></div>
''' + gal('CNC-milled mold cavity', 'The same mold, back face with tapped holes') + '''</section>
<section class="proc" id="p-inj"><h3>Injection moulding</h3>
<p>I then used that mold to injection mould plastic parts. The part reproduces the pocket and all five features, tying the machining work directly to a finished moulded part.</p>
<div class="chips"><span>Mold to part</span><span>Moulding cycle</span><span>Part inspection</span></div>
''' + gal('Injection-moulded part made in the milled mold') + '''</section>
<section class="proc" id="p-cast"><h3>Sand casting</h3>
<p>I packed sand around a pattern in a two-part flask, removed the pattern to leave the cavity, opened the holes for pouring, and cast a small anvil.</p>
<div class="chips"><span>Pattern and parting line</span><span>Mold packing</span><span>Pouring</span><span>Finishing the casting</span></div>
''' + gal('Sand casting mold, both halves', 'Cast anvil from the sand mold') + '''</section>
<section class="proc" id="p-am"><h3>3D printing</h3>
<p>I printed parts by FDM and compared additive with subtractive methods for cost, precision and throughput.</p>
<div class="chips"><span>FDM printing</span><span>Layer orientation</span><span>Additive vs subtractive trade-offs</span></div>
''' + gal('3D-printed parts') + '''</section>''')

CATS = {'struct':'Structures','dyn':'Dynamics and vibration','comp':'Computational','design':'Machine design','soft':'Software'}

def project_page(i, p):
    prv, nxt = P[i-1], P[(i+1) % len(P)]
    meta = ''.join(f'<div><small>{k}</small><b>{E(v)}</b></div>' for k, v in [('Course',p['course']),('Term',p['term']),('Team',p['team']),('My role',p['role'])])
    kp = ''.join(f'<div class="kpi"><b>{E(a)}</b><small>{E(b)}</small></div>' for a, b in p['kpis'])
    h = head(p['title'] + ' | Kamau Waiganjo') + nav('p')
    h += f'''<header class="hero phero band"><div class="wrap">
<div class="ptxt"><a class="crumb" href="index.html#projects">← All projects</a>
<h1 class="ptitle">{E(p['title'])}</h1>
<p class="lead">{E(p['one'])}</p>
</div>
<div class="part" aria-hidden="true">{ART[p['slug']]}</div>
<div class="kpis">{kp}</div>
</div></header>
<section class="band skillband" aria-labelledby="sk"><div class="wrap"><h2 id="sk">Skills built</h2><div class="skills">{skills(p['skills'])}</div></div></section>
<section class="band" aria-labelledby="wk"><div class="wrap"><h2 id="wk" style="margin-bottom:24px">The work</h2>
{p['body']}
</div></section>
<section class="band" style="padding-top:0"><div class="wrap next">
<a href="{prv['slug']}.html"><small>Previous project</small><b>{E(prv['title'])}</b></a>
<a href="{nxt['slug']}.html"><small>Next project</small><b>{E(nxt['title'])}</b></a>
</div></section>
''' + FOOT
    open(os.path.join(OUT, p['slug'] + '.html'), 'w').write(h)

def tile(p, n):
    ch = ''.join(f'<span>{E(c)}</span>' for c in p['chips'])
    return f'''<a class="tile" href="{p['slug']}.html" data-cat="{p['cat']}"><div class="art">{ART[p['slug']]}<span class="fig-n">{E(p['fig'])}</span></div>
<div class="body"><h3>{E(p['title'])}</h3><p>{E(p['one'])}</p><div class="chips">{ch}</div><span class="open">Open project</span></div></a>'''

DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
INT_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/></svg>'

def landing():
    h = head('Kamau Waiganjo') + nav()
    h += '''<header class="hero band"><div class="wrap">
<div class="txt">
<h1 class="name">Kamau Waiganjo</h1>
<p class="lead">Mechanical engineer bridging hardware design, physical modeling, and software.</p>
<div class="plate"><i></i><dl>
<dt>Major</dt><dd>Mechanical Engineering, Aerospace Concentration</dd>
<dt>Graduate</dt><dd>Pursuing a Master's in Mechanical Engineering</dd>
<dt>School</dt><dd>Northwestern University</dd>
<dt>GPA</dt><dd>3.6 / 4.0</dd>
<dt>Graduating</dt><dd>June 2027</dd>
<dt>Based in</dt><dd>Evanston, Illinois</dd>
</dl></div>
<div class="hcta"><a class="btn p" href="resume.html">View résumé</a><a class="btn" href="files/Kamau_Waiganjo_Resume.pdf" download data-dl>''' + DL + '''Download PDF</a></div>
</div>
<div class="gearcol"><div class="gearfig"><svg id="gearSvg" role="img" aria-label="Brass gear train from a gearbox Kamau designed, turning as the page scrolls"></svg></div>
<div class="rpm"><span>Input <b>3000 rpm</b></span><span>Intermediate <b>1041 rpm</b></span><span>Output <b>360 rpm</b></span><span>A two-stage gearbox I designed. Scroll to drive it.</span></div></div>
</div></header>

<section class="band" id="about"><div class="wrap">
<div class="about">
<figure class="me"><img src="images/kamau-portrait.jpg" alt="Portrait of Kamau Waiganjo" width="800" height="1200"></figure>
<div><h2>About me</h2>
<p style="margin-top:14px">I'm a mechanical engineering student at Northwestern with an aerospace concentration, pursuing a Master's in Mechanical Engineering.</p>
<p>My work sits where hands-on design meets computation: FEA and fatigue design, dynamics and vibration, and Python, MATLAB and C++ to tie it together. This past summer I worked on turbochargers at Progress Rail, a Caterpillar company, and I do thermal transport research in the Balogun group.</p>
<p>I'm a member of the National Society of Black Engineers at Northwestern.</p>
<h3 style="margin:28px 0 12px">Outside engineering</h3>
<div class="interests">
<figure class="int"><div class="ipic"><img src="images/interest-photography.jpg" alt="Orange hibiscus flower among green leaves, photographed by Kamau" loading="lazy"></div><figcaption><b>Photography</b><small>I enjoy photography. Here is a hibiscus I photographed.</small></figcaption></figure>
<figure class="int"><div class="ipic"><img src="images/interest-travel.jpg" alt="Red dirt path past thatched cottages toward distant mountains" loading="lazy" style="object-position:50% 70%"></div><figcaption><b>Travel</b><small>I like to travel and see new places.</small></figcaption></figure>
<figure class="int"><div class="ipic ball" role="img" aria-label="Animation of a basketball arcing through a hoop"><svg class="hoopanim" viewBox="0 0 200 150">
<path d="M10 140h182" stroke="#111418" stroke-width="2"/>
<g fill="none" stroke="#111418" stroke-linecap="round" stroke-linejoin="round">
<path d="M186 140V44h-10" stroke-width="4"/>
<rect x="169" y="24" width="6" height="46" rx="1" fill="#111418" stroke="none"/>
</g>
<path stroke="#111418" stroke-width="1.3" fill="none" d="M149 61L153 82M154 61L156.5 82M159 61L159 82M164 61L161.5 82M169 61L165 82M151 70L167 70M152.5 77L165.5 77"><animate attributeName="d" dur="3s" repeatCount="indefinite" keyTimes="0;.55;.6;.68;1" values="M149 61L153 82M154 61L156.5 82M159 61L159 82M164 61L161.5 82M169 61L165 82M151 70L167 70M152.5 77L165.5 77;M149 61L153 82M154 61L156.5 82M159 61L159 82M164 61L161.5 82M169 61L165 82M151 70L167 70M152.5 77L165.5 77;M149 61L155 89M154 61L157.5 89M159 61L159 89M164 61L160.5 89M169 61L163 89M151 72L167 72M153.5 82L164.5 82;M149 61L153 82M154 61L156.5 82M159 61L159 82M164 61L161.5 82M169 61L165 82M151 70L167 70M152.5 77L165.5 77;M149 61L153 82M154 61L156.5 82M159 61L159 82M164 61L161.5 82M169 61L165 82M151 70L167 70M152.5 77L165.5 77"/></path>
<g>
<animateMotion dur="3s" repeatCount="indefinite" path="M14 116Q92-32 159 52L159 92L159 132" keyPoints="0;.76;.88;1;1" keyTimes="0;.55;.63;.75;1" calcMode="linear"/>
<animate attributeName="opacity" dur="3s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;.06;.82;.88;1"/>
<g><animateTransform attributeName="transform" type="rotate" from="0" to="-720" dur="3s" repeatCount="indefinite"/>
<circle r="7.5" fill="#d9661f" stroke="#111418" stroke-width="1.6"/>
<path d="M-7.5 0h15M0-7.5v15M-4.5-6c2.5 3 2.5 9 0 12M4.5-6c-2.5 3-2.5 9 0 12" stroke="#111418" stroke-width="1.1" fill="none"/>
</g>
</g>
<path d="M147 61h24" stroke="#d9661f" stroke-width="3.5" stroke-linecap="round"/>
</svg></div><figcaption><b>Basketball</b><small>I like basketball, both watching and playing, and I'm a Detroit Pistons fan.</small></figcaption></figure>
</div>
</div>
</div>
</div></section>

<section class="band" id="projects" style="background:var(--panel);border-block:1px solid var(--rule)"><div class="wrap">
<h2>Projects</h2>
<p class="lead" style="margin-top:12px">Nine projects across structures, dynamics, computation, machine design and software. Open any one for the full write-up, the skills it built and a live demo where there is one.</p>
<div class="filters" role="group" aria-label="Filter projects"><button data-f="all" aria-pressed="true">All</button>''' + ''.join(f'<button data-f="{k}" aria-pressed="false">{v}</button>' for k, v in CATS.items()) + '''</div>
<div class="tiles">''' + ''.join(tile(p, i) for i, p in enumerate(P)) + '''</div>
</div></section>

<section class="band" id="experience"><div class="wrap">
<h2>Experience</h2>
<div class="xp">
<div><small>June to September 2026</small><h3>Turbocharger Engineering Intern</h3><div class="org">Progress Rail Services, a Caterpillar company</div><p>CAD test fixtures for turbocharger assembly and gear flow testing; rotor bending-force analysis with beam theory and Python fits to FEA data; GD&amp;T change documentation and an automated workflow that cut processing time 74%.</p></div>
<div><small>June 2025 to present</small><h3>Undergraduate Researcher</h3><div class="org">Balogun Research Group, Northwestern</div><p>Ported six MATLAB programs to a Python time-domain thermoreflectance pipeline, matching results within 1e-7, and validated anisotropic heat transport with Hankel transforms.</p></div>
<div><small>June to August 2024</small><h3>Student Lab Member</h3><div class="org">Center for Robotics and Biosystems, Northwestern</div><p>Annotated 500+ images for occluded-object detection and built autoencoder and VAE models in PyTorch reaching 95% accuracy on CIFAR-10 and MNIST.</p></div>
</div>
<div class="sk">
<div><h3>Analysis</h3><div class="chips"><span>ANSYS</span><span>Abaqus</span><span>FEA</span><span>Fatigue</span><span>Modal analysis</span></div></div>
<div><h3>Design</h3><div class="chips"><span>NX CAD</span><span>SolidWorks</span><span>Fusion 360</span><span>AutoCAD</span><span>GD&amp;T</span></div></div>
<div><h3>Programming</h3><div class="chips"><span>Python</span><span>MATLAB</span><span>C</span><span>C++</span><span>PyTorch</span><span>Racket</span></div></div>
<div><h3>Coursework</h3><div class="chips"><span>CFD</span><span>Machine design</span><span>Vibrations</span><span>Manufacturing</span><span>Thermo-fluids</span></div></div>
</div>
</div></section>
''' + FOOT
    open(os.path.join(OUT, 'index.html'), 'w').write(h)

def resume_page():
    h = head('Résumé | Kamau Waiganjo') + nav()
    h += '''<header class="hero band" style="padding-block:clamp(30px,4vw,52px)"><div class="wrap" style="display:block">
<a class="crumb" href="index.html">← Home</a>
<h1 class="ptitle">Résumé</h1>
<p class="lead">One page: education, experience, projects and skills. Download the PDF or read it below.</p>
</div></header>
<section class="band"><div class="wrap rs">
<article class="sheet" aria-label="Résumé">
<h1>Kamau Waiganjo</h1>
<p class="ct">KamauWaiganjo2027@u.northwestern.edu &nbsp;|&nbsp; (773) 953-0061 &nbsp;|&nbsp; linkedin.com/in/kamau-waiganjo</p>
<h2>Education</h2>
<div class="row">Northwestern University, Evanston, IL<span>Graduating June 2027 &nbsp; GPA 3.6/4.0</span></div>
<p>B.S. Mechanical Engineering, aerospace concentration; minor in Data Science and Machine Learning</p>
<p><b>Relevant courses:</b> Computational Fluid Dynamics, Machine Design and Dynamics, Manufacturing Processes, Scientific and Embedded Programming in Python, Electronics Design, Materials Science, Mechanics of Materials, Thermodynamics, Fluid Mechanics, Mechanical Vibrations.</p>
<p><b>Organizations:</b> National Society of Black Engineers, Northwestern chapter</p>
<h2>Technical skills</h2>
<p><b>Languages:</b> Python, MATLAB, PyTorch, Racket, C, C++</p>
<p><b>Tools:</b> NX CAD, ANSYS, Abaqus, SolidWorks, AutoCAD, Fusion 360, GD&amp;T, solid modelling, manufacturing processes, data analysis, technical documentation, Microsoft Office, Google Workspace</p>
<h2>Professional experience</h2>
<div class="row">Progress Rail Services, a Caterpillar company: Turbocharger Engineering Intern<span>June 2026 to September 2026</span></div>
<ul><li>Designed and optimized CAD test fixtures for turbocharger assembly and planetary gear flow testing; inspected assembly line processes and precision rotor balancing.</li><li>Analysed turbocharger rotors for bending force with Euler-Bernoulli beam theory, using Python to fit moments of inertia and joint stiffness from FEA deflection data.</li><li>Authored GD&amp;T design change documentation and built an automated, asynchronous workflow that cut processing time by 74%.</li><li>Investigated warranty cost drivers in large historical datasets with Power Query and pivot tables.</li></ul>
<div class="row">Balogun Research Group, Northwestern: Undergraduate Researcher<span>June 2025 to present</span></div>
<ul><li>Converted six MATLAB programs (500+ lines) into a Python time-domain thermoreflectance pipeline for elliptical-beam experiments, reproducing MATLAB results within 1e-7.</li><li>Applied Hankel transforms, Gaussian integration and theoretical derivations to validate anisotropic heat transport.</li></ul>
<div class="row">Center for Robotics and Biosystems, Northwestern: Student Lab Member<span>June 2024 to August 2024</span></div>
<ul><li>Curated and annotated a 500+ image dataset in CVAT to train CNNs to detect partly obstructed objects.</li><li>Built object detection with autoencoders and variational autoencoders in PyTorch at 95% accuracy on CIFAR-10 and MNIST.</li><li>Developed remotely on Linux servers over SSH with version control and documentation on GitHub.</li></ul>
<h2>Projects</h2>
<div class="row">Gear shaft and bearing system design, transmission project<span>September 2025 to December 2025</span></div>
<ul><li>Designed a complete gear shaft and bearing system in NX CAD; performed bending and torsional stress analysis, bearing reactions and tolerance fits; drafted annotated models and section drawings.</li></ul>
<div class="row">Bike caliper brake system, final design project<span>April 2025 to June 2025</span></div>
<ul><li>Developed caliper designs to ISO 4210; cut weight about 35% over three iterations with CAD and FEA; coordinated prototyping and testing and applied GD&amp;T to critical features.</li></ul>
<div class="row">Manufacturing processes and CNC machining, Northwestern<span>September 2025 to December 2025</span></div>
<ul><li>Operated CNC mills, welding, casting and injection moulding equipment; ran metrology comparing additive and subtractive methods.</li></ul>
</article>
<aside class="rside">
<a class="btn p" href="files/Kamau_Waiganjo_Resume.pdf" download data-dl>''' + DL + '''Download PDF</a>
<a class="btn" href="files/Kamau_Waiganjo_Resume.pdf" target="_blank" rel="noopener">Open PDF in a new tab</a>
<p>The PDF is the official version. This page shows the same content so it can be read on any screen.</p>
</aside>
</div></section>
''' + FOOT
    open(os.path.join(OUT, 'resume.html'), 'w').write(h)

landing()
resume_page()
for i, p in enumerate(P): project_page(i, p)
os.makedirs(IMG_DIR, exist_ok=True)
with open(os.path.join(IMG_DIR, 'MEDIA_LIST.txt'), 'w') as f:
    f.write('Drop a file with one of these names (any of .jpg .png .webp .gif .svg .mp4 .webm) into this folder, then run: python3 build.py\n\n')
    for k, t, pg in MEDIA:
        f.write(f'{pg + ".html":16} {k}   ({t})\n')
print('built', 2 + len(P), 'pages,', len(MEDIA), 'media slots')
