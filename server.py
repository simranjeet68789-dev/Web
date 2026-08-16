import os
import http.server
import socketserver

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AlphaPlayz</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=Chakra+Petch:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #0b0505;
    --bg-panel: #150a0a;
    --line: #331414;
    --red: #ff2d2d;
    --orange: #ff8a1f;
    --text: #f5eeee;
    --text-dim: #9a8181;
  }
  * { margin:0; padding:0; box-sizing:border-box; }
  html { scroll-behavior:smooth; }
  body {
    background: var(--bg);
    color: var(--text);
    font-family:'Rajdhani',sans-serif;
    font-weight:500;
    overflow-x:hidden;
    position:relative;
  }

  /* diagonal slash texture */
  body::before {
    content:'';
    position:fixed; inset:0;
    background-image: repeating-linear-gradient(-45deg, rgba(255,45,45,0.035) 0 2px, transparent 2px 40px);
    pointer-events:none; z-index:0;
  }
  .glow { position:fixed; border-radius:50%; filter:blur(140px); pointer-events:none; z-index:0; }
  .glow-1 { top:-200px; left:0; width:520px; height:520px; background:var(--red); opacity:.18; }
  .glow-2 { bottom:-220px; right:0; width:560px; height:560px; background:var(--orange); opacity:.14; }

  header {
    position:relative; z-index:10;
    display:flex; justify-content:space-between; align-items:center;
    padding:24px 6vw; border-bottom:1px solid var(--line);
    position:sticky; top:0; background:rgba(11,5,5,0.88); backdrop-filter:blur(10px);
  }
  .logo { font-family:'Chakra Petch',sans-serif; font-weight:700; font-size:1.2rem; letter-spacing:.05em; text-transform:uppercase; }
  .logo span { color: var(--red); }
  nav { display:flex; gap:32px; }
  nav a { color: var(--text-dim); text-decoration:none; font-size:.95rem; font-weight:600; transition:.2s; text-transform:uppercase; letter-spacing:.03em; }
  nav a:hover { color: var(--orange); }

  .hero {
    position:relative; z-index:2;
    min-height:82vh; display:flex; flex-direction:column; align-items:center; justify-content:center;
    text-align:center; padding:60px 6vw;
  }
  .eyebrow {
    font-family:'Chakra Petch',sans-serif; font-size:.8rem; letter-spacing:.4em; color:var(--orange);
    text-transform:uppercase; margin-bottom:24px;
  }
  .hero h1 {
    font-family:'Chakra Petch',sans-serif; font-weight:700; font-size:clamp(2.8rem,9vw,6.4rem);
    line-height:1; text-transform:uppercase; letter-spacing:-.01em;
  }
  .hero h1 .accent {
    background:linear-gradient(100deg,var(--red),var(--orange));
    -webkit-background-clip:text; background-clip:text; color:transparent;
    filter: drop-shadow(0 0 30px rgba(255,45,45,.35));
  }
  .hero p { margin-top:24px; max-width:600px; color:var(--text-dim); font-size:1.15rem; line-height:1.6; font-weight:500; }

  .cta-row { margin-top:40px; display:flex; gap:16px; flex-wrap:wrap; justify-content:center; }
  .btn {
    font-family:'Chakra Petch',sans-serif; font-weight:700; font-size:.92rem; letter-spacing:.05em;
    text-transform:uppercase; padding:16px 32px; text-decoration:none; display:inline-block;
    clip-path: polygon(12px 0, 100% 0, calc(100% - 12px) 100%, 0 100%);
    transition:.15s;
  }
  .btn-primary { background:linear-gradient(100deg,var(--red),var(--orange)); color:#0b0505; }
  .btn-primary:hover { transform:translateY(-2px); box-shadow:0 12px 34px -10px rgba(255,45,45,.55); }
  .btn-soon {
    background: var(--bg-panel); border:1px solid var(--line); color: var(--text-dim);
    cursor:default; position:relative;
  }
  .btn-soon:hover { border-color: var(--red); color: var(--text); }
  .btn-soon .dot {
    display:inline-block; width:7px; height:7px; border-radius:50%; background:var(--red);
    margin-right:8px; box-shadow:0 0 8px var(--red);
    animation:pulse 1.6s ease infinite;
  }
  @keyframes pulse { 0%,100%{opacity:1;} 50%{opacity:.3;} }

  section { position:relative; z-index:2; max-width:1000px; margin:0 auto; padding:90px 6vw; }
  .tag { font-family:'Chakra Petch',sans-serif; font-size:.78rem; letter-spacing:.3em; color:var(--red); text-transform:uppercase; margin-bottom:14px; }
  h2 { font-family:'Chakra Petch',sans-serif; font-size:clamp(1.7rem,3.4vw,2.4rem); text-transform:uppercase; margin-bottom:18px; }

  #about p { color:var(--text-dim); line-height:1.8; font-size:1.08rem; max-width:680px; font-weight:500; }

  .grid3 { display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:36px; }
  .card {
    background: var(--bg-panel); border:1px solid var(--line); border-left:3px solid var(--red);
    padding:28px;
  }
  .card .n { font-family:'Chakra Petch',sans-serif; color:var(--orange); font-size:.85rem; letter-spacing:.1em; margin-bottom:10px; }
  .card h3 { font-family:'Chakra Petch',sans-serif; font-size:1.1rem; margin-bottom:8px; text-transform:uppercase; }
  .card p { color:var(--text-dim); font-size:.95rem; line-height:1.6; font-weight:500; }

  .contact-box {
    background: var(--bg-panel); border:1px solid var(--line); border-top:3px solid var(--red);
    padding:48px; text-align:center;
  }
  .contact-box h2 { margin-bottom:10px; }
  .contact-box p { color:var(--text-dim); margin-bottom:30px; font-weight:500; }

  .discord-pill {
    display:inline-flex; align-items:center; gap:10px;
    background:#0b0505; border:1px solid var(--line);
    padding:12px 22px; margin-top:6px;
    font-family:'Chakra Petch',sans-serif; font-size:.95rem; color:var(--text);
    clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%);
  }
  .discord-pill b { color: var(--orange); }

  footer {
    position:relative; z-index:2;
    border-top:1px solid var(--line); padding:30px 6vw;
    display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;
  }
  footer .socials { display:flex; gap:22px; }
  footer a { color:var(--text-dim); text-decoration:none; font-size:.9rem; font-weight:600; text-transform:uppercase; transition:.2s; }
  footer a:hover { color:var(--red); }
  footer .copy { color:var(--text-dim); font-size:.85rem; }

  @media (max-width:700px){
    .grid3 { grid-template-columns:1fr; }
    nav { gap:18px; }
    nav a { font-size:.82rem; }
  }
  a:focus-visible, button:focus-visible { outline:2px solid var(--orange); outline-offset:3px; }
</style>
</head>
<body>

<div class="glow glow-1"></div>
<div class="glow glow-2"></div>

<header>
  <div class="logo">ALPHA<span>PLAYZ</span></div>
  <nav>
    <a href="#about">About</a>
    <a href="#content">Content</a>
    <a href="#contact">Contact</a>
  </nav>
</header>

<main class="hero">
  <div class="eyebrow">Gaming · Content Creator</div>
  <h1>Hello, I'm<br><span class="accent">AlphaPlayz</span></h1>
  <p>I create gaming content — gameplay, highlights, and honest commentary. Building a channel and community worth sticking around for, one upload at a time.</p>
  <div class="cta-row">
    <span class="btn btn-soon"><span class="dot"></span>Watch on YouTube — Coming Soon</span>
    <a href="#contact" class="btn btn-primary">Join Discord</a>
  </div>
</main>

<section id="about">
  <div class="tag">About Me</div>
  <h2>Who I am</h2>
  <p>I'm AlphaPlayz — a gamer and content creator focused on building something real. Every video is made with effort, not filler. Whether it's clutch gameplay, honest reviews, or just hanging out with the community, the goal is content people actually want to watch.</p>
</section>

<section id="content">
  <div class="tag">What I Do</div>
  <h2>Content pillars</h2>
  <div class="grid3">
    <div class="card">
      <div class="n">01</div>
      <h3>Gameplay</h3>
      <p>High-effort gameplay videos — highlights, clutch moments, and full sessions across the games I love.</p>
    </div>
    <div class="card">
      <div class="n">02</div>
      <h3>Community</h3>
      <p>Live streams and community events where viewers aren't just watching — they're part of it.</p>
    </div>
    <div class="card">
      <div class="n">03</div>
      <h3>Consistency</h3>
      <p>New content on a regular schedule. No disappearing for months — the channel keeps moving forward.</p>
    </div>
  </div>
</section>

<section id="contact">
  <div class="contact-box">
    <h2>Let's connect</h2>
    <p>YouTube channel is coming soon — until then, the Discord is the place to hang out.</p>
    <div class="discord-pill">Discord: <b>Alphatheboyz</b></div>
  </div>
</section>

<footer>
  <div class="copy">© 2026 AlphaPlayz</div>
  <div class="socials">
    <a href="#">Discord</a>
    <a href="#">Twitter / X</a>
  </div>
</footer>

</body>
</html>
"""

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_PAGE.encode("utf-8"))

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    port = int(os.environ.get("SERVER_PORT", os.environ.get("PORT", 8080)))
    host = "0.0.0.0"

    with socketserver.TCPServer((host, port), Handler) as httpd:
        print(f"Serving on {host}:{port}")
        httpd.serve_forever()
