"""Writes the one-page site: hook, info, videos, end. Run after editing: python build_pages.py"""
import pathlib

HERE = pathlib.Path(__file__).parent
V = "39"  # bump to bust the browser cache after changing css/js

REELS = [
    ("s1", "Margin Notes", "Talking-head reel", False),
    ("s2", "Yap", "Kinetic-type reel", False),
    ("s3", "Trailer", "Podcast trailer, 16:9", True),
    ("s4", "Still Life", "Voice only, every frame built", False),
    ("s5", "Live Edit", "70% motion graphics", False),
    ("s6", "Orbit", "One seated shot", False),
]

LATEST = [  # 2026-11-25: the newest edits, newest first (the Wolves International / Rishika trials stay off the site)
    ("l6", "Pick one niche?", "Glass UI, captions behind the head"),  # the user added it 2026-11-30 (Training trial - Off niche v2)
    ("l2", "Free PR box, void edit", "One camera through a white void"),
    ("l3", "Brand deal payment delay", "Flowing full-screen graphics"),
    ("l5", "Free PR box", "Margin Notes, 69 seconds"),
    ("s5", "Brand deal payment", "Live Edit, 70% motion graphics"),  # the user added it 2026-11-25 (same clip as the Six styles card)
]

SPK = '<path d="M4 9h4l5-4v14l-5-4H4z"/>'
SVG = '<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
SPK_OFF = SVG.format(c=' class="off"') + SPK + '<path d="m17 9 5 6m0-6-5 6"/></svg>'
SPK_ON = SVG.format(c=' class="on"') + SPK + '<path d="M16.5 8.5a5 5 0 0 1 0 7M19.5 5.5a9 9 0 0 1 0 13"/></svg>'
SPK_PLAY = SVG.format(c="") + SPK + '<path d="M16.5 8.5a5 5 0 0 1 0 7M19.5 5.5a9 9 0 0 1 0 13"/></svg>'


def sound_btn(i):
    """The yellow on-video toggle: muted until tapped (site.js wires it)."""
    return f'<button type="button" class="sound-btn" id="{i}" aria-pressed="false">{SPK_OFF}{SPK_ON}<span>Tap for sound</span></button>'


def cards(items):
    return "".join(f"""
      <button type="button" class="reel{' wide' if w else ''}" data-play="{k}" data-title="{n}" aria-label="Watch {n} with sound">
        <span class="reel-media">
          <video src="media/{k}-loop.mp4" poster="media/{k}-poster.jpg" muted loop playsinline preload="none"></video>
          <span class="sound-pill" aria-hidden="true">{SPK_PLAY}<span>Watch with sound</span></span>
        </span>
        <span class="reel-cap"><strong>{n}</strong> {d}</span>
      </button>""" for k, n, d, w in items)


reels = cards(REELS)
latest = cards([(k, n, d, False) for k, n, d in LATEST])

BODY = f"""
<section class="hook" id="hook">
  <h1>You stopped scrolling.</h1>
  <p class="job">That's the job.</p>
  <div class="hook-foot">
    <p>Saksham Pandey, video editor for creators and brands.</p>
    <a class="btn" data-book href="#end">Book an edit</a>
  </div>
</section>

<section class="info" id="info">
  <div class="info-stage">
    <h2>I'm Saksham</h2>
    <p class="lit" id="lit">For 3+ years I've edited reels, trailers and YouTube videos so that every word lands on the frame it's spoken, every cut lands on a beat, and nobody gets a reason to leave.</p>
  </div>
</section>

<section class="work" id="videos">
  <div class="feature" id="latest">
    <div class="feature-text">
      <p class="eyebrow">Latest edit · @earlyest.in</p>
      <h2>1 reel = 18 hours.</h2>
      <p class="note">A 2:09 raw cut to 87 seconds: retakes out, every caption on its word, and one full-screen world the camera flies through, a screen for every step of the work.</p>
    </div>
    <div class="feature-frame">
      <video id="prVideo" src="media/latest-full.mp4" poster="media/latest-poster.jpg" muted loop playsinline preload="none" aria-label="The 1 reel = 18 hours reel"></video>
      {sound_btn("prSound")}
    </div>
  </div>
  <div class="strip" id="fresh">
    <div class="strip-stage">
      <h2>Latest work</h2>
      <div class="track">{latest}
      </div>
    </div>
  </div>
  <div class="same" id="same">
    <div class="same-stage">
      <div class="same-text">
        <h2>Three edits.</h2>
        <p class="quote" id="sameQuote">“Toh aakhir ye 90 din tak hamara paisa ghoom kahan raha?”</p>
        <p class="note" id="sameNote">Your face carries it, and a clean card explains the money.</p>
      </div>
      <div class="same-frame">
        <video data-k="margin" src="media/same-margin.mp4" poster="media/same-margin.jpg" muted playsinline preload="none" aria-label="The line edited as Margin Notes"></video>
        <video data-k="live" src="media/same-live.mp4" poster="media/same-live.jpg" muted playsinline preload="none" aria-label="The line edited as Live Edit"></video>
        <video data-k="still" src="media/same-still.mp4" poster="media/same-still.jpg" muted playsinline preload="none" aria-label="A bank-fraud reel edited as Still Life"></video>
        {sound_btn("sound")}
      </div>
      <div class="pick" role="group" aria-label="Choose an edit">
        <button type="button" data-k="margin" aria-pressed="true">Margin Notes</button>
        <button type="button" data-k="live" aria-pressed="false">Live Edit</button>
        <button type="button" data-k="still" aria-pressed="false">Still Life</button>
      </div>
    </div>
  </div>
  <div class="strip" id="strip">
    <div class="strip-stage">
      <h2>Six styles, one editor</h2>
      <div class="track" id="track">{reels}
      </div>
    </div>
  </div>
</section>

<section class="end" id="end">
  <h2>Your turn.</h2>
  <a class="mail" href="mailto:sakshammpandey.9@gmail.com?subject=Video%20edit%20enquiry">sakshammpandey.9@gmail.com</a>
  <div class="ways" id="ways"></div>
  <p class="small">© 2026 Saksham Pandey. Orbit sample footage: <a href="https://www.youtube.com/watch?v=D_UU8Mty6u8" rel="noopener">Fireside Chat, Resilience Conference</a> (CC BY). Podcast trailer: footage from Young and Profiting (YAP Media) with Jim Kwik. Free PR box, 18 hours and Brand deal payment reels edited for @earlyest.in; stock photos from Pixabay. Sound effects from <a href="https://freesound.org" rel="noopener">Freesound</a> (CC BY): aj_heels, alexkandrell, AndreAngelo, Artninja, Coolshows101sound, Department64, designerschoice, Eelke, F.M.Audio, kwahmah_02, MattRuthSound, MeijstroAudio, Melloja, Metzik, nightcustard, original_sound, pfranzen, ross_sinc, shall555, SkyernAklea, sound.variant, subquire, SunnySideSound, Tapepusher, theplax, Vilkas_Sound, waveplaySFX, ztrees1.</p>
</section>"""

PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Saksham Pandey, video editor</title>
<meta name="description" content="Saksham Pandey edits reels, trailers and YouTube videos for creators and brands. 3+ years, six editing styles.">
<link rel="icon" href="favicon.svg?v={V}" type="image/svg+xml">
<link rel="icon" href="favicon-32.png?v={V}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v={V}">
<link rel="preload" href="fonts/BricolageGrotesque.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="site.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <a class="mark" href="#hook"><span class="logo" aria-hidden="true">S</span>Saksham Pandey</a>
  <nav aria-label="Main"><a href="#info">About</a><a href="#videos">Videos</a><a href="#end">Contact</a></nav>
</header>
<main id="main">
{BODY}
</main>
<div class="feed" id="feed" aria-hidden="true"></div>
<dialog id="player" aria-label="Video with sound">
  <form method="dialog"><button class="btn" value="close">Close</button></form>
  <video controls playsinline></video>
</dialog>
<script src="config.js?v={V}"></script>
<script src="site.js?v={V}"></script>
</body>
</html>
"""

(HERE / "index.html").write_text(PAGE, encoding="utf-8")
print("wrote index.html")
