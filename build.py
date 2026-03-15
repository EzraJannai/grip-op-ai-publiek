import os

with open('ezra_lineart_strokes.svg', 'r') as f:
    ezra_svg = f.read()
with open('jochem_lineart_strokes.svg', 'r') as f:
    jochem_svg = f.read()

def get_paths(svg_text):
    lines = svg_text.strip().split('\n')
    return '\n'.join(lines[1:-1])

ezra_paths = get_paths(ezra_svg)
jochem_paths = get_paths(jochem_svg)

html = '''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GRIP OP AI</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;500&display=swap');

:root {
  --bg: #fafaf9;
  --ink: #1a1a1a;
  --ink-light: #555;
  --blue: #0052cc;
  --serif: 'Playfair Display','CMU Serif',Georgia,serif;
  --sans: 'Inter',-apple-system,sans-serif;
}

*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;overflow:hidden}
body{background:var(--bg);color:var(--ink);font-family:var(--serif);-webkit-font-smoothing:antialiased}

/* Grid */
.grid-overlay {
  position:fixed;inset:0;pointer-events:none;z-index:0;
  background-image:
    linear-gradient(0deg, transparent 24%, rgba(208,208,208,0.3) 25%, rgba(208,208,208,0.3) 26%, transparent 27%, transparent 74%, rgba(208,208,208,0.3) 75%, rgba(208,208,208,0.3) 76%, transparent 77%, transparent),
    linear-gradient(90deg, transparent 24%, rgba(208,208,208,0.3) 25%, rgba(208,208,208,0.3) 26%, transparent 27%, transparent 74%, rgba(208,208,208,0.3) 75%, rgba(208,208,208,0.3) 76%, transparent 77%, transparent);
  background-size: 50px 50px;
  transition: background-size 1.8s cubic-bezier(0.16,1,0.3,1), opacity 1.8s ease;
}
.grid-overlay.small {
  background-size: 22px 22px;
  opacity: 0.45;
}

/* Full-page layout */
.page {
  position:relative;z-index:1;
  height:100vh;width:100vw;
  display:flex;flex-direction:column;
  overflow:hidden;
}

/* Title: starts centered full screen, shrinks to top */
.header {
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  /* Start: takes full viewport */
  flex: 1 0 100vh;
  transition: flex 1.8s cubic-bezier(0.16,1,0.3,1);
  overflow:hidden;
}
.page.final .header {
  flex: 0 0 auto;
  padding: clamp(1rem, 2.5vh, 2rem) 1rem clamp(0.4rem, 1vh, 0.8rem);
}

.title {
  font-size: clamp(3.5rem, 10vw, 9rem);
  font-weight:700;letter-spacing:.07em;line-height:1;text-align:center;
  transition: font-size 1.8s cubic-bezier(0.16,1,0.3,1), letter-spacing 1.8s cubic-bezier(0.16,1,0.3,1);
}
.page.final .title {
  font-size: clamp(1.3rem, 2.8vw, 2rem);
  letter-spacing:.05em;
}

.tagline {
  font-size:clamp(0.9rem, 2vw, 1.3rem);
  font-style:italic;color:var(--ink-light);
  margin-top:0.8rem;letter-spacing:.02em;
  transition: font-size 1.8s cubic-bezier(0.16,1,0.3,1), margin-top 1.8s cubic-bezier(0.16,1,0.3,1);
}
.page.final .tagline {
  font-size:clamp(0.6rem, 0.9vw, 0.75rem);
  margin-top:0.3rem;
}

/* Main content: hidden initially, fills remaining space */
.main {
  flex:1;
  display:flex;flex-direction:column;
  align-items:center;justify-content:center;
  opacity:0;
  transform:translateY(25px);
  transition: opacity 1s ease, transform 1s cubic-bezier(0.16,1,0.3,1);
  pointer-events:none;
  padding: 0 clamp(1rem, 3vw, 3rem);
  min-height:0;
}
.page.final .main {
  opacity:1;transform:translateY(0);pointer-events:auto;
}

/* Statement between founders */
.statement {
  font-size:clamp(0.85rem, 1.6vw, 1.15rem);
  font-style:italic;
  color:var(--ink-light);
  text-align:center;
  max-width:600px;
  line-height:1.6;
  margin-bottom: clamp(0.8rem, 2vh, 1.5rem);
  opacity:0;
  transition: opacity 0.8s ease 0.5s;
}
.page.final .statement { opacity:1; }

/* Founders row */
.founders {
  display:grid;
  grid-template-columns:1fr 1fr;
  gap: clamp(1.5rem, 4vw, 4rem);
  max-width:950px;width:100%;
  align-items:end;
  flex:1;min-height:0;
}

.founder {
  display:flex;flex-direction:column;align-items:center;
  gap: clamp(0.5rem, 1.2vh, 1rem);
  height:100%;
  min-height:0;
}

.founder-portrait {
  flex:1;min-height:0;width:100%;
  display:flex;align-items:flex-end;justify-content:center;
  overflow:hidden;
}
.founder-portrait svg {
  max-width:98%;max-height:98%;
  display:block;
  flex-shrink:0;
}
.founder-portrait path {
  fill:none;stroke:var(--ink);stroke-linecap:round;stroke-linejoin:round;
  stroke-dashoffset:1;visibility:hidden;
}

.founder-details {
  text-align:center;flex-shrink:0;
  opacity:0;transform:translateY(8px);
  transition:opacity 0.6s ease, transform 0.6s ease;
}
.founder-details.vis {
  opacity:1;transform:translateY(0);
}
.founder-name {
  font-family:var(--serif);
  font-size:clamp(1.1rem, 2vw, 1.6rem);
  font-weight:700;letter-spacing:.015em;margin-bottom:0.3rem;
}
.founder-contact {
  display:flex;flex-direction:column;gap:0.2rem;
}
.founder-contact a {
  font-family:var(--sans);
  font-size:clamp(0.68rem, 0.85vw, 0.8rem);
  color:var(--ink-light);text-decoration:none;
  letter-spacing:.02em;transition:color 0.3s;
  display:inline-flex;align-items:center;justify-content:center;gap:0.4rem;
}
.founder-contact a:hover{color:var(--blue)}
.founder-contact a svg {
  width:12px;height:12px;stroke:currentColor;fill:none;
  stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0;
}

.footer {
  flex-shrink:0;text-align:center;
  padding:clamp(0.3rem,0.8vh,0.6rem) 1rem;
  font-family:var(--sans);font-size:.6rem;
  color:rgba(0,0,0,0.15);letter-spacing:.15em;
}

::selection{background:var(--blue);color:#fff}

@media(max-width:700px){
  .founders{grid-template-columns:1fr;gap:1.5rem;max-width:350px}
}
</style>
</head>
<body>

<div class="grid-overlay" id="grid"></div>

<div class="page" id="page">
  <header class="header">
    <div class="title">GRIP OP AI</div>
    <div class="tagline">Iedereen AI-wendbaar maken</div>
  </header>

  <div class="main">
    <p class="statement">Wij geloven dat AI geen raketwetenschap hoeft te zijn &mdash; wij maken organisaties wendbaar, zodat zij met vertrouwen de toekomst tegemoet gaan.</p>
    <div class="founders">
      <div class="founder">
        <div class="founder-portrait">
          <svg viewBox="0 0 731 768" xmlns="http://www.w3.org/2000/svg" id="svgEzra">
''' + ezra_paths + '''
          </svg>
        </div>
        <div class="founder-details" id="dEzra">
          <div class="founder-name">Ezra Hulleman</div>
          <div class="founder-contact">
            <a href="mailto:ezrahulleman@grip-op-ai.nl">
              <svg viewBox="0 0 24 24"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              ezrahulleman@grip-op-ai.nl
            </a>
            <a href="tel:+31637263967">
              <svg viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07 19.5 19.5 0 01-6-6 19.79 19.79 0 01-3.07-8.67A2 2 0 014.11 2h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L8.09 9.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/></svg>
              +31 6 37263967
            </a>
          </div>
        </div>
      </div>
      <div class="founder">
        <div class="founder-portrait">
          <svg viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg" id="svgJochem">
''' + jochem_paths + '''
          </svg>
        </div>
        <div class="founder-details" id="dJochem">
          <div class="founder-name">Jochem Lange</div>
          <div class="founder-contact">
            <a href="mailto:jochemlange@grip-op-ai.nl">
              <svg viewBox="0 0 24 24"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              jochemlange@grip-op-ai.nl
            </a>
            <a href="tel:+31657810942">
              <svg viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 01-2.18 2 19.79 19.79 0 01-8.63-3.07 19.5 19.5 0 01-6-6 19.79 19.79 0 01-3.07-8.67A2 2 0 014.11 2h3a2 2 0 012 1.72c.127.96.361 1.903.7 2.81a2 2 0 01-.45 2.11L8.09 9.91a16 16 0 006 6l1.27-1.27a2 2 0 012.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0122 16.92z"/></svg>
              +31 6 57810942
            </a>
          </div>
        </div>
      </div>
    </div>
  </div>

  <footer class="footer">&copy; 2026 Grip op AI</footer>
</div>

<script>
const page = document.getElementById('page');
const grid = document.getElementById('grid');

// Step 1: After 2s, shrink title + show content
setTimeout(() => {
  page.classList.add('final');
  grid.classList.add('small');
}, 2000);

// Step 2: After transition done, start drawing (at ~3.5s)
setTimeout(() => {
  animPortrait('svgEzra', 5000);
  animPortrait('svgJochem', 5000);
}, 3500);

// Step 3: Show names + contact after drawing done
setTimeout(() => {
  document.getElementById('dEzra').classList.add('vis');
  document.getElementById('dJochem').classList.add('vis');
}, 8000);

function animPortrait(svgId, dur) {
  const svg = document.getElementById(svgId);
  const paths = [...svg.querySelectorAll('path')];
  const lens = paths.map(p => {
    const l = p.getTotalLength();
    p.style.visibility = 'visible';
    p.style.strokeDasharray = l;
    p.style.strokeDashoffset = l;
    return l;
  });
  const total = lens.reduce((a, b) => a + b, 0);
  const start = performance.now();

  function tick(now) {
    const t = Math.min((now - start) / dur, 1);
    const e = t < 0.5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3) / 2;
    const drawn = e * total;
    let cum = 0;
    for (let i = 0; i < paths.length; i++) {
      if (cum + lens[i] <= drawn) {
        paths[i].style.strokeDashoffset = 0;
        cum += lens[i];
      } else if (cum < drawn) {
        paths[i].style.strokeDashoffset = lens[i] - (drawn - cum);
        cum = drawn;
      } else {
        paths[i].style.strokeDashoffset = lens[i];
      }
    }
    if (t < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}
</script>
</body>
</html>'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

size = os.path.getsize('index.html')
print(f"Done! index.html = {size:,} bytes ({size/1024:.0f} KB)")
