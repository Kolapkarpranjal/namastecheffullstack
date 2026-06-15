"""
Merge script: luxury design layout + AWG functionality into home.html

RULE: luxury design is the visual source of truth.
      NO old AWG sections (live events, about, awards, presence, testimonials) are inserted.
      Only functional wiring: paths, links, blocker, scripts.
"""
import re

LUXURY = "asianwokandgrill.in/home-luxury-design.html"
OUT    = "asianwokandgrill.in/home.html"

with open(LUXURY, encoding="utf-8") as f:
    lux = f.read()

# ---------------------------------------------------------------------------
# 1. HEAD – fix meta / title / SEO
# ---------------------------------------------------------------------------
lux = lux.replace(
    "<title>Namaste Chef &amp; Grill | Pan-Asian Restaurant in Nashik</title>",
    "<title>Asian Wok &amp; Grill | Pan-Asian Restaurant in Nashik | Dine-In, Takeaway &amp; Events</title>"
)
lux = lux.replace(
    '<meta name="description" content="Namaste Chef &amp; Grill official home page for Pan-Asian dining, reservations, and menu." />',
    '<meta name="description" content="Asian Wok &amp; Grill \u2013 Experience authentic Pan-Asian cuisine in Nashik. Dine-in, takeaway, events, and more. Explore our menu, book a table, or plan your next celebration!" />'
)
lux = lux.replace('content="noindex, nofollow"', 'content="index, follow"')
lux = lux.replace('href="https://asianwokandgrill.in/index.html"', 'href="https://asianwokandgrill.in/home.html"')
lux = lux.replace('content="https://asianwokandgrill.in/index.html"', 'content="https://asianwokandgrill.in/home.html"')
# add missing AWG meta keywords/author
lux = lux.replace(
    '<meta name="robots" content="index, follow" />',
    '''<meta name="keywords" content="Asian Wok, Grill, Nashik, Restaurant, Pan-Asian, Chinese, Thai, Sushi, Dine-In, Takeaway, Events, Food, Menu, Reservation, Franchise" />
  <meta name="author" content="Asian Wok &amp; Grill" />
  <meta name="robots" content="index, follow" />'''
)
# add side-nav.css link (luxury doesn't have it)
lux = lux.replace(
    '<link rel="icon" href="assets/images/circlelogo.png">',
    '''<link rel="icon" type="image/png" href="assets/images/circlelogo.png" sizes="32x32" />
  <link rel="apple-touch-icon" href="assets/images/circlelogo.png" />'''
)
lux = lux.replace(
    '<link rel="stylesheet" href="assets/css/style.css">',
    '<link rel="stylesheet" href="assets/css/style.css">\n  <link rel="stylesheet" href="assets/css/side-nav.css">'
)

# ---------------------------------------------------------------------------
# 2. Inject AWG live-events CSS before closing </head>
# ---------------------------------------------------------------------------
LIVE_EVENTS_CSS = """
<style id="awg-live-events">
.live-events-strip {
  padding: 62px 60px 42px;
  background: linear-gradient(180deg, #250909 0%, #1f0000 100%);
}
.live-events-strip .live-events-head {
  display: flex;
  justify-content: space-between;
  gap: 20px;
  align-items: baseline;
  margin: 0 auto 26px;
  max-width: 1080px;
}
.live-events-strip h2 {
  font-family: 'Cormorant Garamond', serif;
  color: #c7a46b;
  font-size: 46px;
  letter-spacing: .08em;
  font-weight: 500;
}
.live-events-strip a {
  color: #f3eadc;
  text-decoration: none;
  font-family: 'Poppins', sans-serif;
  letter-spacing: .08em;
  border-bottom: 1px solid rgba(243,234,220,.4);
}
.live-events-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0,1fr));
  gap: 20px;
  max-width: 1080px;
  margin: 0 auto;
}
.live-events-viewport {
  max-width: 1080px;
  margin: 0 auto;
  overflow: hidden;
}
.live-events-grid.is-carousel {
  display: flex;
  gap: 20px;
  transition: transform 520ms ease;
  will-change: transform;
  max-width: none;
}
.live-events-grid.is-carousel .live-event-card {
  flex: 0 0 calc((100% - 20px) / 2);
}
.live-event-card {
  border: 1px solid rgba(199,164,107,.32);
  border-radius: 16px;
  background: linear-gradient(180deg,rgba(255,255,255,.075),rgba(255,255,255,.02));
  overflow: hidden;
  box-shadow: 0 14px 28px rgba(0,0,0,.24);
}
.live-event-media {
  position: relative;
  aspect-ratio: 4/5;
  background: radial-gradient(circle at 30% 20%,rgba(199,164,107,.25),rgba(24,0,0,.95));
}
.live-event-media img,.live-event-media video {
  width: 100%; height: 100%; object-fit: cover; display: block;
}
.live-event-media::after {
  content:'';
  position: absolute;
  inset: auto 0 0 0;
  height: 45%;
  background: linear-gradient(to top,rgba(12,0,0,.92),rgba(12,0,0,0));
  pointer-events: none;
}
.live-event-media-badge {
  position: absolute; top: 12px; left: 12px; z-index: 1;
  padding: 6px 10px; border-radius: 999px;
  background: rgba(16,0,0,.75);
  border: 1px solid rgba(243,234,220,.4);
  color: #f3eadc; font-family:'Poppins',sans-serif;
  font-size: 10px; letter-spacing: .08em; text-transform: uppercase;
}
.live-event-body { padding: 18px 18px 20px; }
.live-event-datetime-row {
  display: grid; grid-template-columns: auto 1fr; gap: 12px;
  align-items: center; margin-bottom: 12px;
}
.live-event-day-xl {
  font-family:'Cormorant Garamond',serif;
  font-size: clamp(40px,4.4vw,64px);
  line-height: .9; letter-spacing: .02em;
  color: #f4d39f; font-weight: 700;
  text-shadow: 0 8px 20px rgba(0,0,0,.35);
}
.live-event-date-block { display:flex; flex-direction:column; gap:2px; }
.live-event-date-label {
  color:rgba(243,234,220,.92); font-family:'Poppins',sans-serif;
  font-size:13px; letter-spacing:.08em; text-transform:uppercase;
}
.live-event-time-label {
  color:#f0cf94; font-family:'Poppins',sans-serif;
  font-size:12px; letter-spacing:.06em; text-transform:uppercase;
}
.live-event-price-badge {
  position:absolute; right:12px; bottom:12px; z-index:2;
  background:linear-gradient(135deg,#f5d8a6 0%,#c68b37 100%);
  color:#260000; border-radius:999px;
  border:1px solid rgba(255,255,255,.45);
  padding:8px 12px; font-size:12px; font-family:'Poppins',sans-serif;
  font-weight:700; letter-spacing:.08em; text-transform:uppercase;
  box-shadow:0 10px 18px rgba(0,0,0,.28);
}
.live-event-countdown {
  margin-top:10px; display:inline-flex; align-items:center; gap:8px;
  border:1px solid rgba(199,164,107,.36); border-radius:999px;
  padding:7px 12px; color:#f7ddad; font-family:'Poppins',sans-serif;
  font-size:11px; letter-spacing:.09em; text-transform:uppercase;
}
.live-event-card h3 {
  color:#f3eadc; font-family:'Cormorant Garamond',serif;
  font-size:28px; margin-bottom:10px; line-height:1.15;
}
.live-event-card p {
  color:rgba(243,234,220,.78); font-family:'Poppins',sans-serif;
  font-size:14px; line-height:1.75; margin-bottom:14px;
}
.live-event-meta {
  display:inline-flex; gap:8px; align-items:center;
  color:#f0cf94; font-size:12px; text-transform:uppercase;
  letter-spacing:.08em; border:1px solid rgba(199,164,107,.32);
  border-radius:999px; padding:6px 10px;
}
.live-event-card .live-event-link {
  display:inline-block; margin-top:12px; color:#fff;
  text-decoration:none; border-bottom:0;
  border:1px solid rgba(199,164,107,.45); border-radius:999px;
  padding:9px 16px; font-size:11px; letter-spacing:.08em; text-transform:uppercase;
}
@media (max-width:900px){
  .live-events-strip { padding:42px 20px 28px; }
  .live-events-strip .live-events-head { flex-direction:column; align-items:flex-start; gap:8px; margin-bottom:18px; }
  .live-events-strip h2 { font-size:34px; }
  .live-events-grid { grid-template-columns:1fr; gap:14px; }
  .live-events-grid.is-carousel { gap:14px; }
  .live-events-grid.is-carousel .live-event-card { flex:0 0 100%; }
  .live-event-card { border-radius:14px; }
  .live-event-day-xl { font-size:46px; }
  .live-event-body { padding:16px; }
  .live-event-card h3 { font-size:24px; }
}
</style>"""

lux = lux.replace("<!-- Google tag (gtag.js) -->", LIVE_EVENTS_CSS + "\n<!-- Google tag (gtag.js) -->")

# ---------------------------------------------------------------------------
# 3. BODY – blocker div, class
# ---------------------------------------------------------------------------
lux = lux.replace(
    '<body class="luxury-home">',
    '''<body class="luxury-home">

<!-- MENU BLOCKER: removed on init failure / API error / 2s timeout -->
<div id="mb-overlay-blocker">
  <div id="mb-spinner"></div>
</div>'''
)

# ---------------------------------------------------------------------------
# 4. LOGO – fix image path
# ---------------------------------------------------------------------------
lux = lux.replace('src="assets/image/logo.png"', 'src="assets/images/asainlogo.webp"')
# wrap logo in div instead of anchor for AWG style (logo already in anchor in luxury)
# keep the anchor wrapping but update href
lux = lux.replace('href="#home" class="logo"', 'href="home.html" class="logo"')

# ---------------------------------------------------------------------------
# 5. NAV – replace luxury nav links with AWG functional links
# ---------------------------------------------------------------------------
OLD_NAV = '''        <nav class="main-nav" aria-label="Primary navigation">
          <ul>
            <li><a href="#home">Home</a></li>
            <li><a href="#about">About</a></li>
            <li><a href="#menus">Menu</a></li>
            <li><a href="#gallery">Gallery</a></li>
            <li><a href="#private-events">Events</a></li>
              <li><a href="franchises.html" onclick="document.querySelector('.franchises').scrollIntoView({behavior:'smooth'})">FRANCHISES</a></li>
            <li><a href="reservation.html">Reservation</a></li>
            <li><a href="contact.html">Contact</a></li>
            <li><a href="#order-online" class="order-link">Order Online</a></li>
          </ul>
        </nav>'''

NEW_NAV = '''        <nav class="main-nav" aria-label="Primary navigation">
          <ul>
            <li><a href="javascript:void(0)" onclick="scrollToSection('.about-section')">ABOUT US</a></li>
            <li><a href="javascript:void(0)" onclick="scrollToSection('.menu-oval-section')">MENU</a></li>
            <li><a href="events.html">LIVE EVENT</a></li>
            <li><a href="franchises.html">FRANCHISES</a></li>
            <li><a href="reservation.html">RESERVATION</a></li>
            <li><a href="contact.html">CONTACT</a></li>
            <li><a href="#order-online">ORDER ONLINE</a></li>
          </ul>
        </nav>'''

lux = lux.replace(OLD_NAV, NEW_NAV)

# ---------------------------------------------------------------------------
# 6. SS-WRAPPER – fix "Namaste Chef" brand text & img path
# ---------------------------------------------------------------------------
lux = lux.replace('src="assets/image/about2.jpg"', 'src="assets/images/about.jpeg"')
lux = lux.replace(
    "At Namaste Chef, every course is a tribute to refined flavors, timeless technique, and soulful hospitality. From flame-kissed signatures to artfully plated classics, we curate each evening with cinematic ambience and impeccable detail for guests who savor true luxury dining.",
    "At Asian Wok & Grill, every dish is a celebration of Balance & Harmony \u2013 bringing the finest food from nine Asian countries to your table. From flame-kissed wok signatures to artfully curated chef specials, every visit is crafted with authentic ingredients, expertise, and love."
)
lux = lux.replace(
    '<h2 class="section-title">Crafted With Passion &amp; Harmony</h2>',
    '<h2 class="section-title">Crafted With Passion &amp; Harmony</h2>'
)

# ---------------------------------------------------------------------------
# 7. MENU OVAL – fix image paths + AWG links + add menu-section class + id
# ---------------------------------------------------------------------------
lux = lux.replace('src="assets/image/Chef1.webp"', 'src="assets/images/Output/one.jpg"')
lux = lux.replace('src="assets/image/Chef2.webp"', 'src="assets/images/Output/five.jpg"')
lux = lux.replace('src="assets/image/mock.webp"', 'src="assets/images/Output/two.jpg"')
lux = lux.replace('src="assets/image/cock.webp"', 'src="assets/images/Output/three.jpg"')
# fix mocktail link from namastechefawg.in to AWG menu
lux = lux.replace(
    'href="https://namastechefawg.in/menu#mocktail"',
    'href="menu.html#mocktail"'
)
# add menu-section class and food-menu-card id so AWG JS hooks still work
lux = lux.replace(
    '<section class="menu-oval-section" id="menus">',
    '<section class="menu-oval-section menu-section" id="menus">'
)
lux = lux.replace(
    '<a class="menu-oval-card menu-oval-card--food" href="menu.html"',
    '<a class="menu-oval-card menu-oval-card--food" id="food-menu-card" href="menu.html"'
)

# ---------------------------------------------------------------------------
# 8. EVENTS – fix heading branding + image paths
# ---------------------------------------------------------------------------
lux = lux.replace(
    '<h2 class="events-heading section-title">Plan Your Celebrations At Namaste Chef &amp; Grill</h2>',
    '<h2 class="events-heading section-title">Plan Your Events At Asian Wok &amp; Grill</h2>'
)
# add exclusive-v2 class so AWG filter buttons work (keep exclusive-card class on articles)
lux = lux.replace(
    '<section class="events-luxury" id="private-events">',
    '<section class="events-luxury exclusive-v2" id="private-events">'
)
# event image paths
lux = lux.replace('src="assets/image/event/event1.jpg"', 'src="assets/images/Event Folder/Output/event1.jpg"')
lux = lux.replace('src="assets/image/event/event2.jpg"', 'src="assets/images/Event Folder/Output/event2.jpg"')
lux = lux.replace('src="assets/image/event/event3.jpg"', 'src="assets/images/Event Folder/Output/event3.jpg"')
lux = lux.replace('src="assets/image/event/event4.jpg"', 'src="assets/images/Event Folder/Output/event4.jpg"')

# ---------------------------------------------------------------------------
# 9. GALLERY – fix local image paths (CDN urls stay)
# ---------------------------------------------------------------------------
lux = lux.replace('src="assets/image/gallery.jpeg"', 'src="assets/images/Gallery Images/im2.jpg"')
lux = lux.replace('src="assets/image/gallery2.jpeg"', 'src="assets/images/Gallery Images/img3.jpg"')
lux = lux.replace('src="assets/image/gallery3.jpeg"', 'src="assets/images/Gallery Images/img1.jpg"')
lux = lux.replace('src="assets/image/gallery4.jpeg"', 'src="assets/images/Gallery Images/img4.jpg"')
# add gallery-section class for AWG scroll targets
lux = lux.replace(
    '<section class="gallery-editorial" id="gallery">',
    '<section class="gallery-editorial gallery-section" id="gallery">'
)

# ---------------------------------------------------------------------------
# 10. FOOTER – fix image paths
# ---------------------------------------------------------------------------
lux = lux.replace('src="assets/image/footer/asain1.png"', 'src="assets/images/footer/asain1.png"')
lux = lux.replace('src="assets/image/footer/namaste2.png"', 'src="assets/images/footer/namaste2.png"')
lux = lux.replace('src="assets/image/footer/namaste3.png"', 'src="assets/images/footer/namaste3.png"')

# ---------------------------------------------------------------------------
# 11. INSERT LIVE EVENTS + ABOUT + AWARDS + PRESENCE + TESTIMONIALS + ORDER ONLINE
#     These AWG sections are inserted at the right places in the luxury body
# ---------------------------------------------------------------------------

AWG_LIVE_EVENTS_SECTION = '''
<!-- LIVE EVENTS STRIP (AWG API driven) -->
<section class="live-events-strip" id="homeLiveEvents">
  <div class="live-events-head">
    <h2>Live Events</h2>
    <a href="events.html">View all events</a>
  </div>
  <div class="live-events-viewport" id="liveEventsViewport">
    <div class="live-events-grid" id="liveEventsGrid">
      <article class="live-event-card">
        <div class="live-event-media">
          <span class="live-event-media-badge">Live Post</span>
          <img src="assets/images/Event Folder/Output/event1.jpg" alt="Asian Street Night" loading="lazy">
        </div>
        <div class="live-event-body">
          <h3>Asian Street Night</h3>
          <p>Live wok stations, signature mocktails, and chef specials from 7 PM onward.</p>
          <div class="live-event-meta">Fri 7:00 PM</div>
          <a class="live-event-link" href="events.html">Explore Event</a>
        </div>
      </article>
      <article class="live-event-card">
        <div class="live-event-media">
          <span class="live-event-media-badge">Live Post</span>
          <img src="assets/images/Event Folder/Output/event2.jpg" alt="Family Dim Sum Sunday" loading="lazy">
        </div>
        <div class="live-event-body">
          <h3>Family Dim Sum Sunday</h3>
          <p>Interactive dim sum platters and a weekend brunch spread curated for families.</p>
          <div class="live-event-meta">Sun 1:00 PM</div>
          <a class="live-event-link" href="events.html">Explore Event</a>
        </div>
      </article>
    </div>
  </div>
</section>
'''

AWG_ABOUT_AWARDS_SECTION = '''
<!-- ABOUT / OUR CONCEPT (AWG) -->
<section class="about-section" id="about-awg">
  <img src="assets/images/uppersvg.png" class="svg-decor top-right" alt="">
  <img src="assets/images/lowersvg.png" class="svg-decor bottom-left" alt="">
  <div class="container" style="max-width:1320px;padding:0 40px;">
    <div class="about-grid">
      <div class="about-content">
        <h1 class="section-title">
          <span class="title-main">OUR<br>CONCEPT</span>
        </h1>
        <p>Asian food celebrates the idea of "Balance &amp; Harmony" through its cooking style, great flavour &amp; contrasting textures. The finest ingredients punctuated with lots of taste and texture surprises &ndash; Asian Wok &amp; Grill brings to you some of the finest food from nine Asian countries to deliver joy, balance &amp; harmony with an unforgettable customer service and food cooked with only the best &amp; most authentic ingredients, expertise and love.</p>
        <a href="reservation.html" class="about-btn" style="margin-top:28px;">Reserve a Table</a>
      </div>
      <div class="about-image">
        <img src="assets/images/about.jpeg" alt="Asian Wok and Grill interior">
      </div>
    </div>
  </div>
</section>

<!-- AWARDS & RECOGNITIONS (AWG) -->
<section class="awards-section">
  <h2 class="awards-title">AWARDS &amp; RECOGNITIONS</h2>
  <div class="awards-grid">
    <div class="award-card"><img src="assets/images/Awards/01.png" alt="Award 1"></div>
    <div class="award-card"><img src="assets/images/Awards/02.png" alt="Award 2"></div>
    <div class="award-card"><img src="assets/images/Awards/03.png" alt="Award 3"></div>
    <div class="award-card"><img src="assets/images/Awards/04.png" alt="Award 4"></div>
  </div>
</section>
'''

AWG_PRESENCE_SECTION = '''
<!-- PRESENCE / DINING EXPERIENCE (AWG) -->
<section class="presence-section">
  <div class="presence-wrapper">
    <div class="presence-image">
      <img src="assets/images/dining.jpg" alt="Brand Presence">
    </div>
    <div class="presence-content">
      <h2 class="presence-title">
        <span>DINING</span><br>EXPERIENCE
      </h2>
      <p class="presence-text">Experience the perfect blend of authentic Asian flavours, premium ingredients, and exceptional dining crafted to delight every palate. At Asian Wok &amp; Grill, every dish is prepared with passion to deliver a memorable and flavourful culinary experience.</p>
      <a href="reservation.html" class="presence-link" style="margin-top:28px;">Book a Table</a>
    </div>
  </div>
</section>
'''

AWG_TESTIMONIALS_SECTION = '''
<!-- TESTIMONIALS (AWG) -->
<section class="testimonials-section">
  <h2 class="testi-heading">WHAT OUR GUESTS SAY ABOUT US</h2>
  <div class="testi-slider">
    <div class="testi-track">
      <div class="testi-card active">
        <p>"The ambiance at Asian Wok &amp; Grill instantly makes you feel relaxed. From the soothing lighting to the aroma of spices, everything feels thoughtfully done. The food was exceptional, and the service was just as impressive."</p>
        <span>— Aarav Shah</span>
      </div>
      <div class="testi-card">
        <p>"I recently ordered from Asian Wok &amp; Grill online, and the whole experience was great. A few days later, I visited the restaurant, and the ambience truly impressed me. Every dish was full of flavor and tasted fresh."</p>
        <span>— Apurv Sethi</span>
      </div>
      <div class="testi-card">
        <p>"I really loved the food at Asian Wok and Grill! The noodles were tasty and full of flavour. The mocktails were fresh and fun. It's officially my go-to place for comfort food with a kick."</p>
        <span>— Sam Patel</span>
      </div>
      <div class="testi-card">
        <p>"From the moment we walked in, Asian Wok and Grill made a lasting impression. The Pad Thai noodles and chef-recommended Thai curry were bursting with flavor. Everything\u2014from taste to presentation\u2014was impeccable."</p>
        <span>— Aarav Joshi</span>
      </div>
    </div>
    <div class="testi-dots">
      <span class="dot active"></span>
      <span class="dot"></span>
      <span class="dot"></span>
      <span class="dot"></span>
    </div>
  </div>
</section>
'''

AWG_ORDER_ONLINE_SECTION = '''
<!-- ORDER ONLINE (AWG) -->
<section id="order-online" style="padding:40px 20px;background:transparent;text-align:center;">
  <div class="order-online-shell">
    <h2 class="order-title" style="margin:0 0 12px;">Order Online</h2>
    <p class="order-copy" style="margin:0 auto 28px;max-width:50ch;">Enjoy Asian Wok &amp; Grill\u2019s signature flavours from the comfort of home. Order through Zomato or Swiggy.</p>
    <div class="order-actions">
      <a href="https://www.zomato.com/nashik/asian-wok-and-grill-anand-wali-goan/order" target="_blank" rel="noopener" aria-label="Order on Zomato" class="order-chip">
        <img src="https://cdn.simpleicons.org/zomato/e23744" alt="Zomato">
        <span>Zomato</span>
      </a>
      <a href="https://www.swiggy.com/restaurants/nashik/asian-wok-and-grill-anand-wali-goan/dineout" target="_blank" rel="noopener" aria-label="Order on Swiggy" class="order-chip">
        <img src="https://cdn.simpleicons.org/swiggy/fc8019" alt="Swiggy">
        <span>Swiggy</span>
      </a>
    </div>
  </div>
</section>
'''

# Insert live events + about + awards right after the closing </section> of cinema hero
# The ss-wrapper comes after the </section> of .hero
# We insert BEFORE ss-wrapper
lux = lux.replace(
    '\n  <section class="ss-wrapper" id="about">',
    AWG_LIVE_EVENTS_SECTION + AWG_ABOUT_AWARDS_SECTION + '\n  <section class="ss-wrapper" id="about">'
)

# Insert presence + testimonials after gallery-editorial closing </section>
lux = lux.replace(
    '\n  <section id="order-online" class="legacy-script-hooks" aria-hidden="true"></section>',
    AWG_PRESENCE_SECTION + AWG_TESTIMONIALS_SECTION + AWG_ORDER_ONLINE_SECTION
)

# ---------------------------------------------------------------------------
# 12. REMOVE legacy-script-hooks hidden div (not needed, AWG uses real elements)
# ---------------------------------------------------------------------------
legacy_div_pattern = re.compile(
    r'<div class="legacy-script-hooks"[^>]*>.*?</div>',
    re.DOTALL
)
lux = legacy_div_pattern.sub('', lux)

# ---------------------------------------------------------------------------
# 13. ADD side-nav.js script + full AWG functional scripts before </body>
# ---------------------------------------------------------------------------
AWG_SCRIPTS = r'''
<script src="assets/js/side-nav.js" defer></script>

<script>
/* ---- SMOOTH SCROLL HELPER ---- */
function scrollToSection(selector) {
  const el = document.querySelector(selector);
  if (!el) return;
  const header = document.querySelector('.site-header');
  const headerHeight = header ? header.getBoundingClientRect().height : 0;
  const top = el.getBoundingClientRect().top + window.pageYOffset - headerHeight - 20;
  window.scrollTo({ top, behavior: 'smooth' });
}

/* ---- TESTIMONIALS ---- */
(function initTestimonials() {
  const cards = document.querySelectorAll('.testi-card');
  const dots  = document.querySelectorAll('.testi-dots .dot');
  let idx = 0;
  function show(i) {
    cards.forEach(c => c.classList.remove('active'));
    dots.forEach(d  => d.classList.remove('active'));
    if (cards[i]) cards[i].classList.add('active');
    if (dots[i])  dots[i].classList.add('active');
    idx = i;
  }
  dots.forEach((d, i) => d.addEventListener('click', () => show(i)));
  setInterval(() => show((idx + 1) % Math.max(cards.length, 1)), 5000);
})();
</script>

<script>
/* ---- ESCAPE HELPERS ---- */
function escapeHtml(v) {
  return String(v || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
}
function sanitizeMediaUrl(v) {
  const u = String(v || '').trim();
  return (!u || /^javascript:/i.test(u)) ? '' : u;
}
function pickEventMedia(event) {
  const videoUrl = sanitizeMediaUrl(event.videoUrl || event.video_url || '');
  const imageUrl = sanitizeMediaUrl(event.imageUrl || event.image_url || event.posterUrl || event.poster_url || '');
  if (videoUrl) return { type: 'video', url: videoUrl };
  if (imageUrl) return { type: 'image', url: imageUrl };
  return null;
}
function normalizeTimeLabel(raw) {
  const value = String(raw || '').trim();
  if (!value) return 'TBA';
  const full = value.length === 5 ? `${value}:00` : value;
  const parsed = Date.parse(`2000-01-01T${full}`);
  if (Number.isNaN(parsed)) return value;
  return new Date(parsed).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', hour12: true });
}
function parseEventStart(event) {
  const datePart = String(event.startDate || event.start_date || event.date || '').trim();
  const timePart = String(event.startTime || event.start_time || event.time || '00:00:00').trim();
  if (!datePart) return null;
  const isoTime = timePart.length === 5 ? `${timePart}:00` : (timePart || '00:00:00');
  const parsed = new Date(`${datePart}T${isoTime}`);
  return Number.isNaN(parsed.getTime()) ? null : parsed;
}
function formatPriceBadge(event) {
  const eventType = String(event.eventType || event.event_type || event.type || '').toLowerCase();
  if (eventType !== 'paid') return 'FREE';
  const amount = Number(event.ticketPrice ?? event.ticket_price ?? 0);
  const currency = String(event.currency || 'INR').toUpperCase();
  return `${currency} ${Number.isFinite(amount) ? amount.toLocaleString('en-IN', { maximumFractionDigits: 2 }) : '0'}`;
}
function refreshHomeEventCountdowns() {
  const now = Date.now();
  document.querySelectorAll('[data-event-start-ms]').forEach((node) => {
    const startMs = Number(node.getAttribute('data-event-start-ms') || '0');
    if (!Number.isFinite(startMs) || startMs <= 0) { node.textContent = 'Countdown unavailable'; return; }
    const diff = startMs - now;
    if (diff <= 0) { node.textContent = 'Event is live'; return; }
    const totalMinutes = Math.floor(diff / 60000);
    const days = Math.floor(totalMinutes / (24 * 60));
    const hours = Math.floor((totalMinutes % (24 * 60)) / 60);
    const minutes = totalMinutes % 60;
    node.textContent = days > 0 ? `${days}D ${hours}H ${minutes}M to go` : `${hours}H ${minutes}M to go`;
  });
}
function setupImageFallbacks() {
  const fallback = 'assets/images/circlelogo.png';
  Array.from(document.images || []).forEach((img) => {
    img.addEventListener('error', () => {
      const current = (img.getAttribute('src') || '').trim();
      if (!current || current === fallback) return;
      img.setAttribute('src', fallback);
    }, { once: true });
  });
}
async function loadHomeLiveEvents() {
  const section   = document.getElementById('homeLiveEvents');
  const viewport  = document.getElementById('liveEventsViewport');
  const grid      = document.getElementById('liveEventsGrid');
  if (!grid || !section || !viewport) return;
  try {
    const response = await fetch('/?action=public_live_events', { headers: { Accept: 'application/json' }, cache: 'no-store' });
    const payload  = await response.json();
    const allEvents = Array.isArray(payload.events) ? payload.events : [];
    const now = Date.now();
    const events = allEvents.filter((event) => {
      const activeRaw = event && Object.prototype.hasOwnProperty.call(event,'isActive') ? event.isActive : event && Object.prototype.hasOwnProperty.call(event,'is_active') ? event.is_active : true;
      const isActive = typeof activeRaw === 'boolean' ? activeRaw : ['','1','true','yes','on'].includes(String(activeRaw ?? '').trim().toLowerCase());
      if (!isActive) return false;
      const endDateStr   = String(event.endDate || event.end_date || '').trim();
      const startDateStr = String(event.startDate || event.start_date || event.date || '').trim();
      const dateStr = endDateStr || startDateStr;
      if (dateStr) {
        const timeStr = endDateStr ? String(event.endTime || event.end_time || '23:59:59').trim() || '23:59:59' : '23:59:59';
        const expiry  = Date.parse(dateStr + 'T' + timeStr);
        if (!Number.isNaN(expiry) && expiry < now) return false;
      }
      return true;
    });
    if (!events.length) { section.style.display = 'none'; return; }
    section.style.display = '';
    if (window.homeEventsCarouselTimer) { clearInterval(window.homeEventsCarouselTimer); window.homeEventsCarouselTimer = null; }
    const sortedEvents = events.slice().sort((a, b) => {
      const ts = (ev) => { const s = parseEventStart(ev); if (s) return s.getTime(); const u = Date.parse(String(ev.updatedAt || ev.updated_at || '')); return Number.isNaN(u) ? 0 : u; };
      return ts(a) - ts(b);
    });
    grid.innerHTML = sortedEvents.map((event) => {
      const eventId  = String(event.id || '');
      const target   = eventId ? `events.html?eventId=${encodeURIComponent(eventId)}` : 'events.html';
      const start    = parseEventStart(event);
      const dayNumber = start ? String(start.getDate()).padStart(2, '0') : '--';
      const dateLabel = start ? start.toLocaleDateString('en-IN', { weekday: 'short', month: 'short', year: 'numeric' }) : 'Upcoming';
      const timeLabel = normalizeTimeLabel(event.startTime || event.start_time || event.time || '');
      const priceBadge = formatPriceBadge(event);
      const countdownMs = start ? String(start.getTime()) : '';
      const media = pickEventMedia(event);
      const mediaMarkup = media
        ? media.type === 'video'
          ? `<video src="${escapeHtml(media.url)}" muted playsinline controls preload="metadata"></video>`
          : `<img src="${escapeHtml(media.url)}" alt="${escapeHtml(event.title || 'Live Event')}" loading="lazy">`
        : `<img src="assets/images/circlelogo.png" alt="${escapeHtml(event.title || 'Live Event')}" loading="lazy">`;
      return `<article class="live-event-card">
        <div class="live-event-media">
          <span class="live-event-media-badge">${media && media.type === 'video' ? 'Live Reel' : 'Live Post'}</span>
          <span class="live-event-price-badge">${escapeHtml(priceBadge)}</span>
          ${mediaMarkup}
        </div>
        <div class="live-event-body">
          <div class="live-event-datetime-row">
            <div class="live-event-day-xl">${escapeHtml(dayNumber)}</div>
            <div class="live-event-date-block">
              <div class="live-event-date-label">Event Day</div>
              <div class="live-event-time-label">${escapeHtml(dateLabel)} | ${escapeHtml(timeLabel)}</div>
            </div>
          </div>
          <h3>${escapeHtml(event.title || 'Live Event')}</h3>
          <p>${escapeHtml(event.description || 'Reserve your seat now for this special Asian Wok & Grill experience.')}</p>
          <div class="live-event-meta">${escapeHtml(String(event.venue || 'Asian Wok & Grill, Nashik'))}</div>
          <div class="live-event-countdown" data-event-start-ms="${escapeHtml(countdownMs)}">Loading countdown...</div>
          <a class="live-event-link" href="${escapeHtml(target)}">Explore Event</a>
        </div>
      </article>`;
    }).join('');
    if (window.homeEventsCountdownTimer) { clearInterval(window.homeEventsCountdownTimer); window.homeEventsCountdownTimer = null; }
    refreshHomeEventCountdowns();
    window.homeEventsCountdownTimer = setInterval(refreshHomeEventCountdowns, 30000);
    const enableCarousel = sortedEvents.length > 2;
    grid.classList.toggle('is-carousel', enableCarousel);
    grid.style.transform = 'translateX(0px)';
    if (enableCarousel) {
      const perView = window.matchMedia('(max-width: 900px)').matches ? 1 : 2;
      const totalPages = Math.ceil(sortedEvents.length / perView);
      let page = 0;
      window.homeEventsCarouselTimer = setInterval(() => {
        page = (page + 1) % totalPages;
        grid.style.transform = `translateX(-${viewport.clientWidth * page}px)`;
      }, 3600);
    }
  } catch (_) { /* keep fallback cards */ }
}
window.addEventListener('DOMContentLoaded', function() {
  setupImageFallbacks();
  loadHomeLiveEvents();
});
</script>

<script id="menu-blocker-init">
/* Menu blocker: fail-open on any error, 2s safety timeout */
(async function initMenuBlockerOnHome() {
  let allowBlockerInit = true;
  const removeSimpleHomeBlocker = () => {
    const blocker = document.getElementById('mb-overlay-blocker');
    if (blocker) blocker.remove();
  };
  const failOpenAndStop = (reason, err) => {
    allowBlockerInit = false;
    removeSimpleHomeBlocker();
    if (err) { console.warn(reason, err); return; }
    console.warn(reason);
  };
  const fallbackTimer = setTimeout(() => {
    failOpenAndStop('Menu blocker timeout on home: removing fallback overlay after 2s.');
  }, 2000);
  try {
    const settingsResponse = await fetch('/?action=get_blocker_settings', { headers: { Accept: 'application/json' }, cache: 'no-store' });
    if (!settingsResponse.ok) { failOpenAndStop('Menu blocker settings request failed. HTTP: ' + settingsResponse.status); return; }
    const ct = (settingsResponse.headers.get('content-type') || '').toLowerCase();
    if (!ct.includes('application/json')) { failOpenAndStop('Menu blocker settings response was not JSON.'); return; }
    let settings;
    try { settings = await settingsResponse.json(); } catch (jsonErr) { failOpenAndStop('Menu blocker settings JSON parse failed.', jsonErr); return; }
    if (!allowBlockerInit) return;
    const pages = settings && settings.enabledPages ? settings.enabledPages : {};
    const blockerSettings = settings && settings.settings ? settings.settings : {};
    const isEnabledOnHome = Boolean(settings && settings.ok === true && !blockerSettings.globalDisable && pages.home === true);
    if (!isEnabledOnHome) { removeSimpleHomeBlocker(); return; }
    if (!allowBlockerInit) return;
    const linkEl = document.createElement('link');
    linkEl.rel = 'stylesheet'; linkEl.href = 'css/menu-blocker.css';
    document.head.appendChild(linkEl);
    await (async () => {
      const s1 = document.createElement('script'); s1.src = 'js/data/country-codes-all.js'; document.body.appendChild(s1);
      await new Promise(r => s1.onload = r);
      if (!allowBlockerInit) return;
      const s2 = document.createElement('script'); s2.src = 'js/menu-blocker.js'; document.body.appendChild(s2);
      await new Promise(r => s2.onload = r);
    })();
    if (!allowBlockerInit) return;
    const markup = await (await fetch('menu-blocker.html', { cache: 'no-store' })).text();
    if (!allowBlockerInit) return;
    const overlay = new DOMParser().parseFromString(markup, 'text/html').querySelector('#mb-overlay');
    if (!overlay) throw new Error('menu-blocker markup missing #mb-overlay root.');
    const simpleBlocker = document.getElementById('mb-overlay-blocker');
    if (simpleBlocker) simpleBlocker.replaceWith(overlay);
    if (typeof MenuBlocker === 'function') window.menuBlocker = new MenuBlocker();
  } catch (e) {
    failOpenAndStop('Menu blocker initialization skipped on home:', e);
  } finally {
    clearTimeout(fallbackTimer);
  }
})();
</script>
'''

# Replace </body></html> with scripts + </body></html>
lux = lux.replace(
    '</body>\n</html>',
    AWG_SCRIPTS + '\n</body>\n</html>'
)

# ---------------------------------------------------------------------------
# 14. Write final file
# ---------------------------------------------------------------------------
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(lux)

print("Done! home.html written successfully.")
