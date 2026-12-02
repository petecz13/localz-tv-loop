"""Builds the December 2026 TV loop slides into deploy/.

Holiday Parties, Bucs December, New Year's Eve, December Calendar,
Holiday Hours and Bowl Season. Self-contained HTML (local fonts) like
Happy Holidays.html, with falling snow and the Localz footer.

Run: python3 tools/december_slides.py
"""
import os

DEPLOY = os.path.join(os.path.dirname(__file__), '..', 'deploy')

HEAD = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<style>
  @font-face { font-family: 'Anton'; src: url('fonts/anton-latin-400-normal.woff2') format('woff2'); }
  @font-face { font-family: 'Great Vibes'; src: url('fonts/great-vibes-latin-400-normal.woff2') format('woff2'); }
  @font-face { font-family: 'Barlow Condensed'; font-weight: 600; src: url('fonts/barlow-condensed-latin-600-normal.woff2') format('woff2'); }
  @font-face { font-family: 'Barlow Condensed'; font-weight: 700; src: url('fonts/barlow-condensed-latin-700-normal.woff2') format('woff2'); }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: 100%%; height: 100%%; background: #06142a; overflow: hidden; display: flex; align-items: center; justify-content: center; }
  #stage { position: relative; flex-shrink: 0; width: 1920px; height: 1080px; overflow: hidden; transform-origin: center center;
    background: %(bg)s; font-family: 'Barlow Condensed', sans-serif; color: #fff; }
  .snow { position: absolute; inset: 0; pointer-events: none; z-index: 1; }
  .flake { position: absolute; top: -20px; border-radius: 50%%; background: #fff; animation: fall linear infinite; }
  @keyframes fall { to { transform: translate3d(var(--dx), 1120px, 0); } }
  .z { position: relative; z-index: 2; }
  .anton { font-family: 'Anton', sans-serif; text-transform: uppercase; }
  .script { font-family: 'Great Vibes', cursive; color: #F2AF32; text-shadow: 0 6px 18px rgba(0,0,0,.45); }
  .kicker { font-weight: 700; text-transform: uppercase; letter-spacing: 10px; color: #aed6ee; }
  .footer { position: absolute; left: 0; right: 0; bottom: 0; height: 92px; z-index: 3; display: flex; align-items: center; gap: 26px; padding: 0 70px;
    background: rgba(4,12,26,.85); border-top: 3px solid #F2AF32; }
  .footer img { height: 72px; width: auto; }
  .footer .tag { font-family: 'Anton', sans-serif; font-size: 34px; letter-spacing: 4px; text-transform: uppercase; color: #F2AF32; }
  .footer .url { margin-left: auto; font-weight: 700; font-size: 30px; letter-spacing: 5px; text-transform: uppercase; color: #c2d7ef; }
%(css)s
</style>
</head>
<body>
<div id="stage">
  <div class="snow" id="snow"></div>
%(body)s
  <div class="footer">
    <img src="uploads/St.peteLogo.webp" alt="Localz Sports Bar &amp; Grill">
    <span class="tag">%(tag)s</span>
    <span class="url">www.localzsportsbar.com</span>
  </div>
</div>
<script>
  (function () {
    var stage = document.getElementById('stage');
    function fit() {
      var s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
      if (s && isFinite(s)) stage.style.transform = 'scale(' + s + ')';
    }
    fit(); window.addEventListener('resize', fit);
    var snow = document.getElementById('snow'), seed = %(seed)d;
    function r() { seed = (seed * 16807) %% 2147483647; return (seed - 1) / 2147483646; }
    for (var i = 0; i < %(flakes)d; i++) {
      var f = document.createElement('div'), size = 3 + r() * 6;
      f.className = 'flake';
      f.style.left = (r() * 1920) + 'px';
      f.style.width = f.style.height = size + 'px';
      f.style.opacity = (0.3 + r() * 0.5).toFixed(2);
      f.style.setProperty('--dx', ((r() - 0.5) * 160).toFixed(0) + 'px');
      f.style.animationDuration = (9 + r() * 10).toFixed(1) + 's';
      f.style.animationDelay = (-r() * 18).toFixed(1) + 's';
      snow.appendChild(f);
    }
  })();
</script>
</body>
</html>
"""

NAVY_BG = 'radial-gradient(80% 100% at 50% 30%, #1d4478 0%, #0C2340 55%, #06142a 100%)'


def write(name, title, body, css='', bg=NAVY_BG, tag="Downtown St. Pete's #1 Sports Bar", seed=5, flakes=60):
    html = HEAD % dict(title=title, body=body, css=css, bg=bg, tag=tag, seed=seed, flakes=flakes)
    with open(os.path.join(DEPLOY, name), 'w') as fh:
        fh.write(html)
    print('wrote', name)


# ── 1. Holiday Parties ─────────────────────────────────────────────────────
write('Holiday Parties.html', 'Holiday Parties', seed=11, body="""
  <img class="z" src="uploads/localz-xmas-logo.webp" alt="" style="position:absolute; left:110px; top:150px; width:700px; filter:drop-shadow(0 24px 40px rgba(0,0,0,.5));">
  <div class="z" style="position:absolute; left:880px; right:90px; top:110px; display:flex; flex-direction:column; align-items:center; text-align:center;">
    <div class="script" style="font-size:104px; line-height:1;">Book Your</div>
    <div class="anton" style="font-size:190px; line-height:.92; text-shadow:0 8px 0 #9b0f18, 0 18px 40px rgba(0,0,0,.5);">Holiday</div>
    <div class="anton" style="font-size:190px; line-height:.92; color:#F2AF32; text-shadow:0 8px 0 #7a4e05, 0 18px 40px rgba(0,0,0,.5);">Party</div>
    <div style="margin-top:34px; padding:16px 46px; background:#c8141c; border:3px solid #F2AF32; border-radius:14px;">
      <span class="anton" style="font-size:58px; letter-spacing:3px;">Private Room &#8226; Up to 100 Guests</span>
    </div>
    <div style="margin-top:34px; font-weight:700; font-size:46px; letter-spacing:4px; text-transform:uppercase; color:#c2d7ef;">
      Office &#8226; Team &#8226; Friends &amp; Family
    </div>
    <div style="margin-top:22px; font-weight:700; font-size:40px; letter-spacing:3px; text-transform:uppercase; color:#F2AF32;">
      Ask a Manager to Reserve Your Date
    </div>
  </div>
""")

# ── 2. Bucs December ───────────────────────────────────────────────────────
BUCS_CSS = """
  .row { display:grid; grid-template-columns: 250px 1fr 360px; align-items:center; gap:30px; padding:14px 40px;
    background:rgba(4,12,26,.78); border-left:12px solid #d50a0a; border-radius:14px; }
  .row.home { background:linear-gradient(90deg, rgba(213,10,10,.9), rgba(122,12,18,.9)); border-left-color:#F2AF32; }
  .row .date { font-family:'Anton',sans-serif; font-size:56px; color:#F2AF32; letter-spacing:2px; }
  .row .opp { font-family:'Anton',sans-serif; font-size:72px; text-transform:uppercase; letter-spacing:1px; }
  .row .opp small { font-family:'Barlow Condensed',sans-serif; font-weight:700; font-size:40px; letter-spacing:4px; color:#ffd166; margin-right:16px; }
  .row .time { text-align:right; font-weight:700; font-size:44px; letter-spacing:3px; text-transform:uppercase; color:#fff; }
"""
write('Bucs December.html', 'Bucs December', css=BUCS_CSS, seed=21, flakes=40, tag='Your Bucs Home in DTSP',
      bg='radial-gradient(120% 110% at 50% -10%, #3a3f45 0%, #1c1f23 55%, #0b0c0e 100%)', body="""
  <div class="z" style="position:absolute; top:40px; left:0; right:0; display:flex; align-items:center; justify-content:center; gap:40px;">
    <img src="uploads/bucs-helmet-clean.webp" alt="" style="height:200px; width:auto; filter:drop-shadow(0 14px 30px rgba(0,0,0,.7));">
    <div style="display:flex; flex-direction:column; align-items:flex-start;">
      <span class="kicker" style="font-size:40px; color:#ffd166;">Every Game &#8226; Every TV</span>
      <span class="anton" style="font-size:150px; line-height:.95; color:#d50a0a; text-shadow:0 6px 0 #000;">Bucs December</span>
    </div>
  </div>
  <div class="z" style="position:absolute; top:300px; left:110px; right:110px; display:flex; flex-direction:column; gap:22px;">
    <div class="row home"><span class="date">SUN 12/6</span><span class="opp"><small>VS</small>Chargers</span><span class="time">1:00 PM &#8226; CBS</span></div>
    <div class="row"><span class="date">SUN 12/13</span><span class="opp"><small>AT</small>Ravens</span><span class="time">1:00 PM &#8226; FOX</span></div>
    <div class="row home"><span class="date">SUN 12/20</span><span class="opp"><small>VS</small>Saints</span><span class="time">1:00 PM</span></div>
    <div class="row"><span class="date">12/26&#8211;27</span><span class="opp"><small>AT</small>Falcons</span><span class="time">Date &amp; Time TBD</span></div>
  </div>
""")

# ── 3. New Year's Eve ──────────────────────────────────────────────────────
NYE_CSS = """
  .burst { position:absolute; border-radius:50%; background:radial-gradient(circle, rgba(242,175,50,.55) 0%, rgba(242,175,50,.12) 40%, transparent 70%);
    animation: nye-pulse 4s ease-in-out infinite; }
  @keyframes nye-pulse { 0%,100% { opacity:.55; transform:scale(.95); } 50% { opacity:1; transform:scale(1.05); } }
  .flake { background:#F2AF32 !important; border-radius:2px !important; }
"""
write("New Years Eve.html", "New Year's Eve", css=NYE_CSS, seed=31, flakes=80, tag='Ring in 2027 at Localz',
      bg='radial-gradient(90% 100% at 50% 35%, #1a1a1f 0%, #0b0b10 60%, #000 100%)', body="""
  <div class="burst" style="left:560px; top:60px; width:800px; height:800px;"></div>
  <div class="z" style="position:absolute; top:70px; left:0; right:0; display:flex; flex-direction:column; align-items:center; text-align:center;">
    <span class="kicker" style="font-size:44px; color:#F2AF32;">Thursday &#8226; December 31</span>
    <div class="script" style="font-size:130px; line-height:1.05; margin-top:6px; margin-bottom:24px;">New Year's Eve</div>
    <div class="anton" style="font-size:240px; line-height:.95; letter-spacing:6px; color:#fff; text-shadow:0 8px 0 #7a4e05, 0 0 60px rgba(242,175,50,.45);">2027</div>
    <div style="margin-top:30px; padding:20px 60px; border:4px solid #F2AF32; border-radius:16px; background:rgba(0,0,0,.55);">
      <span class="anton" style="font-size:72px; letter-spacing:4px; color:#F2AF32;">Champagne Toast at Midnight</span>
    </div>
    <div style="margin-top:28px; font-weight:700; font-size:44px; letter-spacing:6px; text-transform:uppercase; color:#e8e2cf;">
      Countdown on Every TV &#8226; Ring It In Downtown
    </div>
  </div>
""")

# ── 4. Holiday Hours ───────────────────────────────────────────────────────
write('Holiday Hours.html', 'Holiday Hours', seed=41, body="""
  <div class="z" style="position:absolute; top:170px; left:0; right:0; display:flex; flex-direction:column; align-items:center; text-align:center;">
    <div class="script" style="font-size:120px; line-height:1;">Holiday Hours</div>
    <div style="margin-top:50px; display:flex; flex-direction:column; align-items:center; padding:40px 110px; border-radius:24px;
         background:linear-gradient(160deg, #c8141c 0%, #7a0c12 100%); border:4px solid #F2AF32; box-shadow:0 24px 50px rgba(0,0,0,.45);">
      <span class="kicker" style="font-size:46px; color:#ffd166;">Christmas Eve &#8226; Thursday Dec 24</span>
      <span class="anton" style="font-size:180px; line-height:1; margin-top:10px;">Open Until 8 PM</span>
    </div>
    <div style="margin-top:46px; font-weight:700; font-size:48px; letter-spacing:6px; text-transform:uppercase; color:#c2d7ef;">
      Merry Christmas from all of us at Localz
    </div>
  </div>
""")

# ── 5. Bowl Season ─────────────────────────────────────────────────────────
BOWL_CSS = """
  .card { display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:26px 18px;
    border-radius:18px; background:rgba(4,12,26,.8); border:3px solid rgba(242,175,50,.6); }
  .card.hot { background:linear-gradient(160deg, #c8141c, #7a0c12); border-color:#F2AF32; }
  .card .d { font-family:'Anton',sans-serif; font-size:58px; color:#F2AF32; letter-spacing:2px; }
  .card.hot .d { color:#ffd166; }
  .card .t { font-family:'Anton',sans-serif; font-size:56px; line-height:1.02; text-transform:uppercase; margin-top:8px; }
  .card .s { font-weight:700; font-size:32px; letter-spacing:3px; text-transform:uppercase; color:#c2d7ef; margin-top:10px; }
"""
write('Bowl Season.html', 'Bowl Season', css=BOWL_CSS, seed=51, flakes=45, tag='Every Bowl Game on Every TV',
      bg='radial-gradient(90% 100% at 50% 20%, #23502f 0%, #12301b 55%, #071a0d 100%)', body="""
  <div class="z" style="position:absolute; top:50px; left:0; right:0; display:flex; flex-direction:column; align-items:center; text-align:center;">
    <span class="kicker" style="font-size:42px; color:#ffd166;">College Football &#8226; Watch It Here</span>
    <span class="anton" style="font-size:200px; line-height:.95; letter-spacing:4px; text-shadow:0 8px 0 #000, 0 18px 40px rgba(0,0,0,.5);">Bowl Season</span>
    <span style="font-weight:700; font-size:46px; letter-spacing:6px; text-transform:uppercase; color:#F2AF32; margin-top:8px;">Every Game &#8226; Every TV &#8226; All December</span>
  </div>
  <div class="z" style="position:absolute; top:450px; left:90px; right:90px; display:grid; grid-template-columns:repeat(4, 1fr); gap:26px; height:420px;">
    <div class="card"><span class="d">SAT 12/12</span><span class="t">Bowl Season Kicks Off</span><span class="s">Noon on ABC</span></div>
    <div class="card hot"><span class="d">FRI 12/18</span><span class="t">Gasparilla Bowl</span><span class="s">Tampa &#8226; 2:30 &#8226; ESPN</span></div>
    <div class="card hot"><span class="d">12/18 &#8211; 12/19</span><span class="t">CFP First Round</span><span class="s">4 CFP Games &#8226; 2 Days</span></div>
    <div class="card"><span class="d">SAT 12/26</span><span class="t">Bowl Saturday</span><span class="s">5 Bowl Games &#8226; All Day</span></div>
  </div>
""")

# ── 6. December Calendar ───────────────────────────────────────────────────
CAL_CSS = """
  .dow { background:#F2AF32; border-radius:6px; text-align:center; font-family:'Anton',sans-serif; font-size:28px; line-height:40px; letter-spacing:3px; color:#0C2340; }
  .cell { position:relative; overflow:hidden; border-radius:8px; padding:6px 12px; display:flex; flex-direction:column; gap:3px;
    background:rgba(255,255,255,.05); border:2px solid rgba(174,214,238,.18); }
  .cell.blank { background:transparent; border-color:transparent; }
  .cell.bucs { background:linear-gradient(160deg, #c8141c 0%, #7a0c12 100%); border-color:#F2AF32; }
  .cell.col { background:rgba(242,175,50,.16); border-color:#F2AF32; }
  .cell.hol { background:linear-gradient(160deg, #17692f 0%, #0a3a1a 100%); border-color:#F2AF32; }
  .cell .n { font-family:'Anton',sans-serif; font-size:30px; line-height:1; }
  .cell.bucs .n { color:#ffd257; } .cell.col .n { color:#F2AF32; } .cell.hol .n { color:#ffd257; }
  .cell .k { font-weight:700; font-size:21px; line-height:1.05; letter-spacing:1.5px; text-transform:uppercase; }
  .cell .t { font-weight:700; font-size:26px; line-height:1.02; text-transform:uppercase; color:#fff; }
  .wk { flex:1 1 auto; display:flex; align-items:center; justify-content:center; gap:10px; text-align:center; padding:12px 10px; border-radius:8px;
    background:rgba(4,12,26,.7); border:2px solid rgba(242,175,50,.5); }
  .wk b { white-space:nowrap; font-family:'Anton',sans-serif; font-size:28px; color:#F2AF32; letter-spacing:2px; font-weight:400; }
  .wk span { white-space:nowrap; font-weight:700; font-size:23px; line-height:1.05; text-transform:uppercase; }
  .footer { height:70px; } .footer img { height:56px; } .footer .tag { font-size:28px; } .footer .url { font-size:26px; }
"""

G, B, T, W = '#F2AF32', '#8fc3ec', '#aed6ee', '#ffffff'


def e(k, t='', kc=G):
    return (k, t, kc)


trivia = e('Trivia &#8226; 7:30 PM', 'Win Prizes', G)
mnf = e('Monday Night Football', '', T)
ev = {
    2: [trivia],
    3: [e('TNF &#8226; 8:15 PM', 'Chiefs at Rams', T)],
    6: [e('Bucs &#8226; 1 PM', 'vs. Chargers', '#ffd257')],
    7: [mnf],
    9: [trivia],
    10: [e('TNF &#8226; 8:15 PM', 'Vikings at Patriots', T)],
    12: [e('Bowl Season', 'Kicks Off', G)],
    13: [e('Bucs &#8226; 1 PM', 'at Ravens', '#ffd257')],
    14: [mnf],
    16: [trivia],
    17: [e('Thursday Night Football', '', T)],
    18: [e('Gasparilla Bowl &#8226; 2:30', ''), e('CFP Round 1 &#8226; 8 PM', '', G)],
    19: [e('CFP First Round', 'Triple-Header', G)],
    20: [e('Bucs &#8226; 1 PM', 'vs. Saints', '#ffd257')],
    21: [mnf],
    23: [trivia],
    24: [e('Christmas Eve', 'Open Til 8 PM', '#ffd257')],
    25: [e('Merry', 'Christmas', '#ffd257')],
    26: [e('Bowl Saturday', '5 Games', G)],
    27: [e('Bucs at Falcons*', 'Sat or Sun', '#ffd257')],
    28: [mnf],
    30: [trivia],
    31: [e('New Year’s Eve', 'Midnight Champagne Toast', '#ffd257')],
}
bucs, col, hol = {6, 13, 20, 27}, {12, 18, 19, 26}, {24, 25, 31}
cells = ['<div class="cell blank"></div>'] * 2   # Dec 1, 2026 is a Tuesday
for d in range(1, 32):
    cls = 'bucs' if d in bucs else 'col' if d in col else 'hol' if d in hol else ''
    inner = ''.join(
        '<div style="display:flex;flex-direction:column;"><span class="k" style="color:%s">%s</span>%s</div>'
        % (kc, k, ('<span class="t">%s</span>' % t) if t else '') for k, t, kc in ev.get(d, []))
    cells.append('<div class="cell %s"><span class="n">%d</span>%s</div>' % (cls, d, inner))
cells += ['<div class="cell blank"></div>'] * 2

weekly = [
    ('MON', 'Free Pool &#8226; $10 Burgers'),
    ('TUE', 'Taco Tuesday'),
    ('WED', 'Trivia &#8226; Wiener Wed'),
    ('THU', '$1 Wing Thursday'),
    ('FRI', 'Philly Friday'),
    ('M&#8211;F', 'Happy Hour 3&#8211;6 PM'),
    ('10 PM+', '$1 Wingz Nightly'),
]

write('December Calendar.html', 'December Calendar', css=CAL_CSS, seed=61, flakes=30, tag='Game &amp; Event Calendar',
      bg='radial-gradient(120% 120% at 50% 20%, #13284a 0%, #081327 70%)', body="""
  <div class="z" style="position:absolute; inset:24px 40px 84px; display:flex; flex-direction:column; gap:10px;">
    <div style="display:flex; align-items:baseline; gap:22px; height:96px;">
      <span class="anton" style="font-size:104px; line-height:.95; letter-spacing:3px;">December</span>
      <span class="anton" style="font-size:64px; color:#F2AF32;">2026</span>
      <div style="margin-left:auto; display:flex; gap:26px; align-self:center;">
        <span style="display:flex; align-items:center; gap:10px; font-weight:700; font-size:26px; letter-spacing:2px; text-transform:uppercase;"><i style="width:26px;height:26px;border-radius:6px;background:linear-gradient(160deg,#c8141c,#7a0c12);border:2px solid #F2AF32;"></i>Bucs Watch Party</span>
        <span style="display:flex; align-items:center; gap:10px; font-weight:700; font-size:26px; letter-spacing:2px; text-transform:uppercase;"><i style="width:26px;height:26px;border-radius:6px;background:rgba(242,175,50,.22);border:2px solid #F2AF32;"></i>Bowl Games</span>
        <span style="display:flex; align-items:center; gap:10px; font-weight:700; font-size:26px; letter-spacing:2px; text-transform:uppercase;"><i style="width:26px;height:26px;border-radius:6px;background:linear-gradient(160deg,#17692f,#0a3a1a);border:2px solid #F2AF32;"></i>Holiday</span>
      </div>
    </div>
    <div style="display:flex; gap:8px;">
      %(wk)s
    </div>
    <div style="display:grid; grid-template-columns:repeat(7, minmax(0,1fr)); gap:8px;">
      %(dows)s
    </div>
    <div style="flex:1; min-height:0; display:grid; grid-template-columns:repeat(7, minmax(0,1fr)); grid-template-rows:repeat(5, minmax(0,1fr)); gap:8px;">
      %(cells)s
    </div>
    <div style="font-weight:600; font-size:22px; letter-spacing:2px; text-transform:uppercase; color:#aecbe8;">*Bucs at Falcons date &amp; time set by the NFL &#8226; Schedule subject to change</div>
  </div>
""" % dict(
    wk=''.join('<div class="wk"><b>%s</b><span>%s</span></div>' % w for w in weekly),
    dows=''.join('<div class="dow">%s</div>' % d for d in ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']),
    cells=''.join(cells)))

# ── 7. Christmas Football (NFL Christmas Eve + Christmas Day) ──────────────
XMAS_FB_CSS = """
  .grp { font-family:'Anton',sans-serif; font-size:40px; letter-spacing:4px; text-transform:uppercase; color:#ffd166; margin:6px 0 0 6px; }
  .grp small { font-family:'Barlow Condensed',sans-serif; font-weight:700; font-size:34px; letter-spacing:5px; color:#aed6ee; margin-left:18px; }
  .gm { display:grid; grid-template-columns: 230px 1fr 330px; align-items:center; gap:30px; padding:6px 40px;
    background:rgba(4,12,26,.78); border-left:12px solid #17692f; border-radius:14px; }
  .gm.eve { background:linear-gradient(90deg, rgba(200,20,28,.92), rgba(122,12,18,.92)); border-left-color:#F2AF32; }
  .gm .tm { font-family:'Anton',sans-serif; font-size:60px; color:#F2AF32; letter-spacing:2px; }
  .gm.eve .tm { color:#ffd166; }
  .gm .mu { font-family:'Anton',sans-serif; font-size:68px; text-transform:uppercase; letter-spacing:1px; }
  .gm .mu small { font-family:'Barlow Condensed',sans-serif; font-weight:700; font-size:40px; letter-spacing:4px; color:#ffd166; margin:0 16px; }
  .gm .nw { text-align:right; font-weight:700; font-size:46px; letter-spacing:4px; text-transform:uppercase; color:#fff; }
"""
write('Christmas Football.html', 'Christmas Football', css=XMAS_FB_CSS, seed=71, flakes=55, tag='Holiday Football on Every TV', body="""
  <div class="z" style="position:absolute; top:22px; left:0; right:0; display:flex; align-items:center; justify-content:center; gap:44px;">
    <img src="uploads/localz-xmas-logo.webp" alt="" style="height:230px; width:auto; filter:drop-shadow(0 18px 34px rgba(0,0,0,.55));">
    <div style="display:flex; flex-direction:column; align-items:flex-start;">
      <span class="kicker" style="font-size:36px; color:#ffd166;">NFL Holiday Games</span>
      <span class="script" style="font-size:84px; line-height:1;">Christmas</span>
      <span class="anton" style="font-size:128px; line-height:.92; text-shadow:0 8px 0 #9b0f18, 0 18px 40px rgba(0,0,0,.5);">Football</span>
    </div>
  </div>
  <div class="z" style="position:absolute; top:296px; left:120px; right:120px; display:flex; flex-direction:column; gap:12px;">
    <div class="grp">Christmas Eve<small>Thursday Dec 24</small></div>
    <div class="gm eve"><span class="tm">8:15 PM</span><span class="mu">Texans<small>AT</small>Eagles</span><span class="nw">Prime Video</span></div>
    <div class="grp">Christmas Day<small>Friday Dec 25 &#8226; Tripleheader</small></div>
    <div class="gm"><span class="tm">1:00 PM</span><span class="mu">Packers<small>AT</small>Bears</span><span class="nw">Netflix</span></div>
    <div class="gm"><span class="tm">4:30 PM</span><span class="mu">Bills<small>AT</small>Broncos</span><span class="nw">Netflix</span></div>
    <div class="gm"><span class="tm">8:15 PM</span><span class="mu">Rams<small>AT</small>Seahawks</span><span class="nw">FOX</span></div>
  </div>
""")
