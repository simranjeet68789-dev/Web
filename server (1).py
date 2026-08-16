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
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@400;500;600;700&family=Rubik:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #0a0d12;
    --bg-panel: #10141b;
    --line: #1e2530;
    --cyan: #43e5ff;
    --violet: #9b5cff;
    --text: #e7edf5;
    --text-dim: #7c8797;
  }
  * { margin:0; padding:0; box-sizing:border-box; }
  html { scroll-behavior: smooth; }
  body {
    background: var(--bg);
    color: var(--text);
    font-family: 'Rubik', sans-serif;
    overflow-x: hidden;
  }
  header {
    display:flex; justify-content:space-between; align-items:center;
    padding: 26px 6vw; border-bottom: 1px solid var(--line);
    position: sticky; top:0; background: rgba(10,13,18,0.85); backdrop-filter: blur(10px); z-index: 10;
  }
  .logo { font-family:'Chakra Petch',sans-serif; font-weight:700; font-size:1.15rem; letter-spacing:.06em; }
  .logo span { color: var(--cyan); }
  nav { display:flex; gap:32px; }
  nav a { color: var(--text-dim); text-decoration:none; font-size:.9rem; transition:.2s; }
  nav a:hover { color: var(--text); }

  .hero {
    min-height: 78vh; display:flex; flex-direction:column; align-items:center; justify-content:center;
    text-align:center; padding: 60px 6vw;
  }
  .eyebrow { font-family:'Chakra Petch',sans-serif; font-size:.78rem; letter-spacing:.35em; color:var(--cyan); text-transform:uppercase; margin-bottom:22px; }
  .hero h1 { font-family:'Chakra Petch',sans-serif; font-weight:700; font-size:clamp(2.4rem,7vw,5.2rem); line-height:1.05; }
  .hero h1 .accent { background:linear-gradient(100deg,var(--cyan),var(--violet)); -webkit-background-clip:text; background-clip:text; color:transparent; }
  .hero p { margin-top:22px; max-width:600px; color:var(--text-dim); font-size:1.05rem; line-height:1.7; }
  .cta-row { margin-top:36px; display:flex; gap:16px; flex-wrap:wrap; justify-content:center; }
  .btn { font-family:'Chakra Petch',sans-serif; font-weight:600; font-size:.92rem; padding:14px 28px; border-radius:6px; text-decoration:none; transition:.15s; display:inline-block; }
  .btn-primary { background:linear-gradient(100deg,var(--cyan),var(--violet)); color:#06080b; }
  .btn-primary:hover { transform:translateY(-2px); box-shadow:0 10px 30px -10px rgba(67,229,255,.5); }
  .btn-ghost { border:1px solid var(--line); color:var(--text); background:rgba(255,255,255,.03); }
  .btn-ghost:hover { border-color:var(--cyan); transform:translateY(-2px); }

  section { max-width: 1000px; margin: 0 auto; padding: 90px 6vw; }
  .tag { font-family:'Chakra Petch',sans-serif; font-size:.75rem; letter-spacing:.3em; color:var(--violet); text-transform:uppercase; margin-bottom:14px; }
  h2 { font-family:'Chakra Petch',sans-serif; font-size:clamp(1.6rem,3.2vw,2.3rem); margin-bottom:18px; }

  #about p { color: var(--text-dim); line-height:1.8; font-size:1.02rem; max-width: 680px; }

  .grid3 { display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:36px; }
  .card {
    background: var(--bg-panel); border:1px solid var(--line); border-radius:10px; padding:26px;
  }
  .card .n { font-family:'Chakra Petch',sans-serif; color:var(--cyan); font-size:.8rem; letter-spacing:.1em; margin-bottom:10px; }
  .card h3 { font-family:'Chakra Petch',sans-serif; font-size:1.05rem; margin-bottom:8px; }
  .card p { color: var(--text-dim); font-size:.9rem; line-height:1.6; }

  .contact-box {
    background: var(--bg-panel); border:1px solid var(--line); border-radius:12px;
    padding: 44px; text-align:center;
  }
  .contact-box h2 { margin-bottom: 10px; }
  .contact-box p { color: var(--text-dim); margin-bottom: 26px; }

  footer {
    border-top:1px solid var(--line); padding: 30px 6vw; display:flex; justify-content:space-between;
    align-items:center; flex-wrap:wrap; gap:12px;
  }
  footer .socials { display:flex; gap:22px; }
  footer a { color: var(--text-dim); text-decoration:none; font-size:.85rem; transition:.2s; }
  footer a:hover { color: var(--cyan); }
  footer .copy { color: var(--text-dim); font-size:.8rem; }

  @media (max-width:700px){
    .grid3 { grid-template-columns:1fr; }
    nav { gap:18px; }
    nav a { font-size:.82rem; }
  }
  a:focus-visible { outline:2px solid var(--cyan); outline-offset:3px; }
</style>
</head>
<body>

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
    <a href="#" class="btn btn-primary">Watch on YouTube</a>
    <a href="#about" class="btn btn-ghost">Learn more</a>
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
    <p>Follow along, drop a comment, or just say hi — new here, and every bit of support helps.</p>
    <a href="#" class="btn btn-primary">Subscribe on YouTube</a>
  </div>
</section>

<footer>
  <div class="copy">© 2026 AlphaPlayz</div>
  <div class="socials">
    <a href="#">YouTube</a>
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
