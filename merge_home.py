"""
merge_home.py  —  Luxury Design + AWG Functionality Merge
==========================================================
Visual source : asianwokandgrill.in/home-luxury-design.html  (DO NOT MODIFY)
Output        : asianwokandgrill.in/home-redesign-preview.html

RULES
  1. luxury layout is the ONLY visual source – no old AWG sections are inserted
  2. Only fix: broken paths, wrong text, wrong meta, broken nav links
  3. Add AWG functional scripts (blocker, scrollToSection, loadHomeLiveEvents, etc.)
  4. Replace empty #order-online placeholder with minimal Zomato+Swiggy chips (Option B)
  5. Remove <div class="legacy-script-hooks"> hidden div
  6. Guard/remove legacy scripts that reference elements that no longer exist
  7. Chef Special card -> menu.html (menu.html?chef=true not yet confirmed)
  8. Output is home-redesign-preview.html, NOT home.html
"""

import re

SRC = "asianwokandgrill.in/home-luxury-design.html"
OUT = "asianwokandgrill.in/home-redesign-preview.html"

# ---------------------------------------------------------------------------
# helper: replace exactly once, warn if not found
# ---------------------------------------------------------------------------
def sub(html, old, new, label=""):
    if old not in html:
        print(f"  [WARN] String not found: {label or repr(old[:60])}")
        return html
    result = html.replace(old, new, 1)
    print(f"  [OK]   {label or repr(old[:60])}")
    return result

def sub_re(html, pattern, new, label="", flags=re.DOTALL):
    result, n = re.subn(pattern, new, html, count=1, flags=flags)
    if n == 0:
        print(f"  [WARN] Regex not matched: {label}")
    else:
        print(f"  [OK]   {label}")
    return result

# ---------------------------------------------------------------------------
with open(SRC, encoding="utf-8") as f:
    html = f.read()

print("\n== HEAD: meta / title / SEO ==")

html = sub(html,
    "<title>Namaste Chef &amp; Grill | Pan-Asian Restaurant in Nashik</title>",
    "<title>Asian Wok &amp; Grill | Pan-Asian Restaurant in Nashik | Dine-In, Takeaway &amp; Events</title>",
    "title")

html = sub(html,
    'content="Namaste Chef &amp; Grill official home page for Pan-Asian dining, reservations, and menu."',
    'content="Asian Wok &amp; Grill \u2013 Experience authentic Pan-Asian cuisine in Nashik. Dine-in, takeaway, events, and more. Explore our menu, book a table, or plan your next celebration!"',
    "meta description")

html = sub(html,
    'content="noindex, nofollow"',
    'content="index, follow"',
    "robots")

# canonical + OG url
html = sub(html,
    '<link rel="canonical" href="https://asianwokandgrill.in/index.html" />',
    '<meta name="keywords" content="Asian Wok, Grill, Nashik, Restaurant, Pan-Asian, Chinese, Thai, Sushi, Dine-In, Takeaway, Events, Food, Menu, Reservation, Franchise" />\n  <meta name="author" content="Asian Wok &amp; Grill" />\n  <link rel="canonical" href="https://asianwokandgrill.in/home.html" />',
    "canonical + add keywords/author")

html = sub(html,
    'content="https://asianwokandgrill.in/index.html"',
    'content="https://asianwokandgrill.in/home.html"',
    "og:url")

html = sub(html,
    'href="https://asianwokandgrill.in/index.html"',
    'href="https://asianwokandgrill.in/home.html"',
    "og url href")

# favicon — add type and sizes, add apple-touch-icon
html = sub(html,
    '    <link rel="icon" href="assets/images/circlelogo.png">',
    '    <link rel="icon" type="image/png" href="assets/images/circlelogo.png" sizes="32x32" />\n  <link rel="apple-touch-icon" href="assets/images/circlelogo.png" />',
    "favicon")

# side-nav.css (luxury doesn't have it)
html = sub(html,
    '<link rel="stylesheet" href="assets/css/style.css">',
    '<link rel="stylesheet" href="assets/css/style.css">\n<link rel="stylesheet" href="assets/css/side-nav.css">',
    "add side-nav.css")

# Inject blocker CSS before </head>
BLOCKER_CSS = """<style id="mobile-half-menu-fix">
@media (max-width: 768px) {
  .site-header {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    background: #050505 !important;
    z-index: 1100 !important;
    box-shadow: 0 2px 10px rgba(0,0,0,0.4) !important;
  }
  .main-nav {
    left: auto !important;
    right: 0 !important;
    top: 0 !important;
    bottom: 0 !important;
    width: min(78vw, 340px) !important;
    height: 100vh !important;
    justify-content: flex-start !important;
    align-items: flex-start !important;
    padding: 90px 20px 20px !important;
    box-shadow: -10px 0 30px rgba(0,0,0,0.28);
    background: #0b0b0b !important;
  }
  .main-nav ul { width: 100%; }
  .main-nav a { display: block; width: 100%; }
  .hamburger { position: relative; z-index: 1200; }
}
/* BLOCKER */
#mb-overlay-blocker {
  position: fixed;
  top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(5,5,5,0.97);
  display: flex; justify-content: center; align-items: center;
  z-index: 9999;
}
#mb-overlay-blocker.hidden { display: none; }
#mb-spinner {
  width: 48px; height: 48px;
  border: 3px solid rgba(199,164,107,0.2);
  border-top: 3px solid #c7a46b;
  border-radius: 50%;
  animation: mbSpin 0.8s linear infinite;
}
@keyframes mbSpin { to { transform: rotate(360deg); } }
</style>
</head>"""

html = sub(html, "</head>", BLOCKER_CSS, "inject blocker CSS + close head")

print("\n== BODY: blocker div ==")

html = sub(html,
    '<body class="luxury-home">',
    '<body class="luxury-home">\n\n<!-- MENU BLOCKER: removed on init failure/API error/2s timeout -->\n<div id="mb-overlay-blocker"><div id="mb-spinner"></div></div>',
    "body class + blocker div")

print("\n== HERO: logo, nav ==")

html = sub(html,
    'src="assets/image/logo.png" alt="Namaste Chef logo"',
    'src="assets/images/asainlogo.webp" alt="Asian Wok and Grill"',
    "logo image path")

html = sub(html,
    'href="#home" class="logo" aria-label="Asian Wok and Grill home"',
    'href="home.html" class="logo" aria-label="Asian Wok and Grill home"',
    "logo href")

OLD_NAV = """        <nav class="main-nav" aria-label="Primary navigation">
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
        </nav>"""

NEW_NAV = """        <nav class="main-nav" aria-label="Primary navigation">
          <ul>
            <li><a href="javascript:void(0)" onclick="scrollToSection('.ss-wrapper')">ABOUT</a></li>
            <li><a href="javascript:void(0)" onclick="scrollToSection('.menu-oval-section')">MENU</a></li>
            <li><a href="events.html">LIVE EVENTS</a></li>
            <li><a href="franchises.html">FRANCHISES</a></li>
            <li><a href="reservation.html">RESERVATION</a></li>
            <li><a href="contact.html">CONTACT</a></li>
            <li><a href="#order-online" class="order-link">ORDER ONLINE</a></li>
          </ul>
        </nav>"""

html = sub(html, OLD_NAV, NEW_NAV, "nav links")

print("\n== ABOUT: image + story text ==")

html = sub(html,
    'src="assets/image/about2.jpg"',
    'src="assets/images/about.jpeg"',
    "about image path")

html = sub(html,
    "At Namaste Chef, every course is a tribute to refined flavors, timeless technique, and soulful hospitality. From flame-kissed signatures to artfully plated classics, we curate each evening with cinematic ambience and impeccable detail for guests who savor true luxury dining.",
    "At Asian Wok &amp; Grill, every dish is a tribute to authentic flavours, bold technique, and soulful hospitality. From flame-kissed wok signatures to artfully plated chef specials, we craft each experience with the finest ingredients from nine Asian countries \u2014 for guests who savour true Pan-Asian dining.",
    "about story text")

print("\n== MENU OVAL CARDS: images + links ==")

html = sub(html, 'src="assets/image/Chef1.webp"', 'src="assets/images/Output/one.jpg"', "menu img Chef1")
html = sub(html, 'src="assets/image/Chef2.webp"', 'src="assets/images/Output/five.jpg"', "menu img Chef2")
html = sub(html, 'src="assets/image/mock.webp"',  'src="assets/images/Output/two.jpg"',  "menu img mock")
html = sub(html, 'src="assets/image/cock.webp"',  'src="assets/images/Output/three.jpg"', "menu img cock")

# Chef Special: menu.html?chef=true -> menu.html (route not confirmed)
html = sub(html,
    'href="menu.html?chef=true" aria-label="Open chef special menu page"',
    'href="menu.html" aria-label="Open chef special menu page"',
    "chef special link -> menu.html")

# Mocktail: namastechefawg.in -> local
html = sub(html,
    'href="https://namastechefawg.in/menu#mocktail"',
    'href="menu.html#mocktail"',
    "mocktail link")

# Add id="food-menu-card" to first oval card
html = sub(html,
    '<a class="menu-oval-card menu-oval-card--food" href="menu.html" aria-label="Open food menu page">',
    '<a class="menu-oval-card menu-oval-card--food" id="food-menu-card" href="menu.html" aria-label="Open food menu page">',
    "food-menu-card id")

print("\n== EVENTS: heading + images ==")

html = sub(html,
    'Plan Your Celebrations At Namaste Chef &amp; Grill',
    'Plan Your Celebrations At Asian Wok &amp; Grill',
    "events heading")

html = sub(html, 'src="assets/image/event/event1.jpg"', 'src="assets/images/Event Folder/Output/event1.jpg"', "event1 img")
html = sub(html, 'src="assets/image/event/event2.jpg"', 'src="assets/images/Event Folder/Output/event2.jpg"', "event2 img")
html = sub(html, 'src="assets/image/event/event3.jpg"', 'src="assets/images/Event Folder/Output/event3.jpg"', "event3 img")
html = sub(html, 'src="assets/image/event/event4.jpg"', 'src="assets/images/Event Folder/Output/event4.jpg"', "event4 img")

print("\n== GALLERY: local image paths ==")

html = sub(html, 'src="assets/image/gallery.jpeg"',  'src="assets/images/Gallery Images/im2.jpg"',  "gallery1")
html = sub(html, 'src="assets/image/gallery2.jpeg"', 'src="assets/images/Gallery Images/img3.jpg"', "gallery2")
html = sub(html, 'src="assets/image/gallery3.jpeg"', 'src="assets/images/Gallery Images/img1.jpg"', "gallery3")
html = sub(html, 'src="assets/image/gallery4.jpeg"', 'src="assets/images/Gallery Images/img4.jpg"', "gallery4")

print("\n== FOOTER: image paths ==")

html = sub(html, 'src="assets/image/footer/asain1.png"',   'src="assets/images/footer/asain1.png"',   "footer img 1")
html = sub(html, 'src="assets/image/footer/namaste2.png"', 'src="assets/images/footer/namaste2.png"', "footer img 2")
html = sub(html, 'src="assets/image/footer/namaste3.png"', 'src="assets/images/footer/namaste3.png"', "footer img 3")

print("\n== ORDER ONLINE: replace empty placeholder with Option B ==")

ORDER_ONLINE_NEW = """  <section id="order-online" style="padding:72px 24px 80px;background:#0b0b0b;text-align:center;">
    <p class="section-subtitle" style="margin-bottom:12px;letter-spacing:.15em;text-transform:uppercase;font-size:.8rem;color:var(--text-soft);">Order Online</p>
    <h2 style="font-family:'Cormorant Garamond',serif;font-size:clamp(2rem,5vw,3rem);font-weight:400;letter-spacing:.06em;color:#f5f2ef;margin-bottom:14px;">Delivered To Your Door</h2>
    <p style="font-family:'Poppins',sans-serif;font-size:.9rem;color:var(--text-soft);max-width:44ch;margin:0 auto 36px;line-height:1.7;">Enjoy Asian Wok &amp; Grill&rsquo;s signature flavours from the comfort of home.</p>
    <div style="display:flex;justify-content:center;gap:16px;flex-wrap:wrap;">
      <a href="https://www.zomato.com/nashik/asian-wok-and-grill-anand-wali-goan/order"
         target="_blank" rel="noopener" aria-label="Order on Zomato"
         style="display:inline-flex;align-items:center;gap:10px;padding:13px 22px;border:1px solid rgba(199,164,107,.35);border-radius:999px;background:rgba(255,255,255,.04);text-decoration:none;color:#f5f2ef;font-family:'Poppins',sans-serif;font-size:.85rem;letter-spacing:.06em;transition:border-color .25s;">
        <img src="https://cdn.simpleicons.org/zomato/e23744" alt="Zomato" style="width:22px;height:22px;">
        <span>Zomato</span>
      </a>
      <a href="https://www.swiggy.com/restaurants/nashik/asian-wok-and-grill-anand-wali-goan/dineout"
         target="_blank" rel="noopener" aria-label="Order on Swiggy"
         style="display:inline-flex;align-items:center;gap:10px;padding:13px 22px;border:1px solid rgba(199,164,107,.35);border-radius:999px;background:rgba(255,255,255,.04);text-decoration:none;color:#f5f2ef;font-family:'Poppins',sans-serif;font-size:.85rem;letter-spacing:.06em;transition:border-color .25s;">
        <img src="https://cdn.simpleicons.org/swiggy/fc8019" alt="Swiggy" style="width:22px;height:22px;">
        <span>Swiggy</span>
      </a>
    </div>
  </section>"""

html = sub(html,
    '  <section id="order-online" class="legacy-script-hooks" aria-hidden="true"></section>',
    ORDER_ONLINE_NEW,
    "order-online section")

print("\n== REMOVE legacy-script-hooks hidden div ==")

# The div starts with '  <div class="legacy-script-hooks" aria-hidden="true">'
# and ends with its closing '</div>' before the music-toggle div.
# We use regex to remove it.
html = sub_re(
    html,
    r'\n  <div class="legacy-script-hooks" aria-hidden="true">.*?</div>(?=\n\n<div class="music-toggle")',
    "",
    "remove legacy-script-hooks div")

print("\n== SCRIPTS: remove broken legacy script sections ==")

# 1. Remove .slide slider (references legacy-script-hooks .slide elements)
html = sub_re(html,
    r'\n\n  const slides = document\.querySelectorAll\("\.slide"\);.*?}, 5000\); // change every 5 seconds',
    "",
    "remove .slide slider script")

# 2. Remove galleryImage + nextImage/prevImage (imgEl null crash)
html = sub_re(html,
    r'\n\nconst images = \[.*?function prevImage\(\) \{.*?\}\n\}',
    "",
    "remove galleryImage script block")

# 3. Remove goldSlides carousel (references ss-gold-slider which is gone)
html = sub_re(html,
    r'\n\n\n\n  const goldSlides = document\.querySelectorAll\("\.ss-gold-slider img"\);.*?}, 4000\);',
    "",
    "remove goldSlides script")

# 4. Remove testi-card / dots slider (references legacy .testi-card elements)
html = sub_re(html,
    r'\n\n\n\nconst cards1 = document\.querySelectorAll\(\'\.testi-card\'\);.*?}, 5000\);',
    "",
    "remove testi-card slider script")

print("\n== SCRIPTS: add AWG functional scripts before hamburger script ==")

# All the new scripts are injected just before the hamburger <script> block
AWG_SCRIPTS = """
<script>
/* scrollToSection: smooth scroll accounting for fixed header */
function scrollToSection(selector) {
  const el = document.querySelector(selector);
  if (!el) return;
  const header = document.querySelector('.site-header');
  const headerHeight = header ? header.getBoundingClientRect().height : 0;
  const top = el.getBoundingClientRect().top + window.pageYOffset - headerHeight - 20;
  window.scrollTo({ top, behavior: 'smooth' });
}
</script>

<script>
/* Image fallback on broken src */
function setupImageFallbacks() {
  const fallback = 'assets/images/circlelogo.png';
  Array.from(document.images || []).forEach(function(img) {
    img.addEventListener('error', function() {
      const cur = (img.getAttribute('src') || '').trim();
      if (!cur || cur === fallback) return;
      img.setAttribute('src', fallback);
    }, { once: true });
  });
}

/* ---- Live Events ---- */
function escapeHtml(v) {
  return String(v || '')
    .replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')
    .replace(/"/g,'&quot;').replace(/'/g,'&#39;');
}
function sanitizeMediaUrl(v) {
  var url = String(v || '').trim();
  if (!url || /^javascript:/i.test(url)) return '';
  return url;
}
function pickEventMedia(ev) {
  var vid = sanitizeMediaUrl(ev.videoUrl || ev.video_url || '');
  var img = sanitizeMediaUrl(ev.imageUrl || ev.image_url || ev.posterUrl || ev.poster_url || '');
  if (vid) return { type: 'video', url: vid };
  if (img) return { type: 'image', url: img };
  return null;
}
function normalizeTimeLabel(raw) {
  var v = String(raw || '').trim();
  if (!v) return 'TBA';
  var full = v.length === 5 ? v + ':00' : v;
  var p = Date.parse('2000-01-01T' + full);
  if (isNaN(p)) return v;
  return new Date(p).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', hour12: true });
}
function parseEventStart(ev) {
  var d = String(ev.startDate || ev.start_date || ev.date || '').trim();
  var t = String(ev.startTime || ev.start_time || ev.time || '00:00:00').trim();
  if (!d) return null;
  var isoT = t.length === 5 ? t + ':00' : (t || '00:00:00');
  var p = new Date(d + 'T' + isoT);
  return isNaN(p.getTime()) ? null : p;
}
function formatPriceBadge(ev) {
  var t = String(ev.eventType || ev.event_type || ev.type || '').toLowerCase();
  if (t !== 'paid') return 'FREE';
  var amt = Number(ev.ticketPrice != null ? ev.ticketPrice : (ev.ticket_price || 0));
  if (!isFinite(amt)) amt = 0;
  var cur = String(ev.currency || 'INR').toUpperCase();
  return cur + ' ' + (amt > 0 ? amt.toLocaleString('en-IN', { maximumFractionDigits: 2 }) : '0');
}
function refreshHomeEventCountdowns() {
  document.querySelectorAll('[data-event-start-ms]').forEach(function(node) {
    var ms = Number(node.getAttribute('data-event-start-ms') || '0');
    if (!isFinite(ms) || ms <= 0) { node.textContent = 'Countdown unavailable'; return; }
    var diff = ms - Date.now();
    if (diff <= 0) { node.textContent = 'Event is live'; return; }
    var mins = Math.floor(diff / 60000);
    var days = Math.floor(mins / 1440);
    var hrs  = Math.floor((mins % 1440) / 60);
    var m    = mins % 60;
    node.textContent = days > 0 ? (days + 'D ' + hrs + 'H ' + m + 'M to go') : (hrs + 'H ' + m + 'M to go');
  });
}
async function loadHomeLiveEvents() {
  var section  = document.getElementById('homeLiveEvents');
  var viewport = document.getElementById('liveEventsViewport');
  var grid     = document.getElementById('liveEventsGrid');
  if (!grid || !section || !viewport) return; /* section not in luxury DOM — exit silently */
  try {
    var resp = await fetch('/?action=public_live_events', { headers: { Accept: 'application/json' }, cache: 'no-store' });
    var payload = await resp.json();
    var all = Array.isArray(payload.events) ? payload.events : [];
    var now = Date.now();
    var events = all.filter(function(ev) {
      var raw = ev && (Object.prototype.hasOwnProperty.call(ev,'isActive') ? ev.isActive : (Object.prototype.hasOwnProperty.call(ev,'is_active') ? ev.is_active : true));
      var active = typeof raw === 'boolean' ? raw : ['','1','true','yes','on'].includes(String(raw||'').trim().toLowerCase());
      if (!active) return false;
      var endD = String(ev.endDate||ev.end_date||'').trim();
      var startD = String(ev.startDate||ev.start_date||ev.date||'').trim();
      var dateStr = endD || startD;
      if (dateStr) {
        var tStr = endD ? String(ev.endTime||ev.end_time||'23:59:59').trim()||'23:59:59' : '23:59:59';
        var exp = Date.parse(dateStr + 'T' + tStr);
        if (!isNaN(exp) && exp < now) return false;
      }
      return true;
    });
    if (!events.length) { section.style.display = 'none'; return; }
    section.style.display = '';
    if (window.homeEventsCarouselTimer) { clearInterval(window.homeEventsCarouselTimer); window.homeEventsCarouselTimer = null; }
    var sorted = events.slice().sort(function(a,b){
      var ts = function(e){ var s = parseEventStart(e); if(s) return s.getTime(); var u = Date.parse(String(e.updatedAt||e.updated_at||'')); return isNaN(u)?0:u; };
      return ts(a)-ts(b);
    });
    grid.innerHTML = sorted.map(function(ev) {
      var id   = String(ev.id||'');
      var tgt  = id ? 'events.html?eventId=' + encodeURIComponent(id) : 'events.html';
      var st   = parseEventStart(ev);
      var day  = st ? String(st.getDate()).padStart(2,'0') : '--';
      var dl   = st ? st.toLocaleDateString('en-IN',{weekday:'short',month:'short',year:'numeric'}) : 'Upcoming';
      var tl   = normalizeTimeLabel(ev.startTime||ev.start_time||ev.time||'');
      var pr   = formatPriceBadge(ev);
      var cms  = st ? String(st.getTime()) : '';
      var med  = pickEventMedia(ev);
      var mup  = med
        ? (med.type==='video'
            ? '<video src="'+escapeHtml(med.url)+'" muted playsinline controls preload="metadata"></video>'
            : '<img src="'+escapeHtml(med.url)+'" alt="'+escapeHtml(ev.title||'Live Event')+'" loading="lazy">')
        : '<img src="assets/images/circlelogo.png" alt="'+escapeHtml(ev.title||'Live Event')+'" loading="lazy">';
      return '<article class="live-event-card">'
        + '<div class="live-event-media">'
        + '<span class="live-event-media-badge">'+(med&&med.type==='video'?'Live Reel':'Live Post')+'</span>'
        + '<span class="live-event-price-badge">'+escapeHtml(pr)+'</span>'
        + mup+'</div>'
        + '<div class="live-event-body">'
        + '<div class="live-event-datetime-row">'
        + '<div class="live-event-day-xl">'+escapeHtml(day)+'</div>'
        + '<div class="live-event-date-block">'
        + '<div class="live-event-date-label">Event Day</div>'
        + '<div class="live-event-time-label">'+escapeHtml(dl)+' | '+escapeHtml(tl)+'</div>'
        + '</div></div>'
        + '<h3>'+escapeHtml(ev.title||'Live Event')+'</h3>'
        + '<p>'+escapeHtml(ev.description||'Reserve your seat for this special Asian Wok & Grill experience.')+'</p>'
        + '<div class="live-event-meta">'+escapeHtml(String(ev.venue||'Asian Wok & Grill, Nashik'))+'</div>'
        + '<div class="live-event-countdown" data-event-start-ms="'+escapeHtml(cms)+'">Loading countdown...</div>'
        + '<a class="live-event-link" href="'+escapeHtml(tgt)+'">Explore Event</a>'
        + '</div></article>';
    }).join('');
    if (window.homeEventsCountdownTimer) clearInterval(window.homeEventsCountdownTimer);
    refreshHomeEventCountdowns();
    window.homeEventsCountdownTimer = setInterval(refreshHomeEventCountdowns, 30000);
    var useCarousel = sorted.length > 2;
    grid.classList.toggle('is-carousel', useCarousel);
    grid.style.transform = 'translateX(0px)';
    if (useCarousel) {
      var perView = window.matchMedia('(max-width:900px)').matches ? 1 : 2;
      var pages = Math.ceil(sorted.length / perView);
      var page = 0;
      window.homeEventsCarouselTimer = setInterval(function(){
        page = (page+1) % pages;
        grid.style.transform = 'translateX(-'+(viewport.clientWidth*page)+'px)';
      }, 3600);
    }
  } catch(_) { /* keep any fallback markup */ }
}

window.addEventListener('DOMContentLoaded', function() {
  setupImageFallbacks();
  loadHomeLiveEvents();
});
</script>

"""

html = sub(html,
    '\n<script>\n  const hamburger = document.getElementById(\'hamburger\');',
    AWG_SCRIPTS + '\n<script>\n  const hamburger = document.getElementById(\'hamburger\');',
    "inject AWG scripts before hamburger block")

print("\n== SCRIPTS: add blocker-init + side-nav.js before </body> ==")

BLOCKER_INIT = """
<script src="assets/js/side-nav.js" defer></script>
<script id="menu-blocker-init">
(async function initMenuBlockerOnHome() {
  var allowBlockerInit = true;
  function removeSimpleHomeBlocker() {
    var b = document.getElementById('mb-overlay-blocker');
    if (b) b.remove();
  }
  function failOpenAndStop(reason, err) {
    allowBlockerInit = false;
    removeSimpleHomeBlocker();
    if (err) { console.warn(reason, err); } else { console.warn(reason); }
  }
  var fallbackTimer = setTimeout(function() {
    failOpenAndStop('Menu blocker timeout on home: removing overlay after 2s.');
  }, 2000);
  try {
    var settingsResp = await fetch('/?action=get_blocker_settings', {
      headers: { Accept: 'application/json' }, cache: 'no-store'
    });
    if (!settingsResp.ok) {
      failOpenAndStop('Menu blocker settings request failed. HTTP: ' + settingsResp.status);
      return;
    }
    var ct = (settingsResp.headers.get('content-type') || '').toLowerCase();
    if (ct.indexOf('application/json') === -1) {
      failOpenAndStop('Menu blocker settings response was not JSON.');
      return;
    }
    var settings;
    try { settings = await settingsResp.json(); }
    catch(je) { failOpenAndStop('Menu blocker JSON parse failed.', je); return; }
    if (!allowBlockerInit) return;
    var pages    = (settings && settings.enabledPages) ? settings.enabledPages : {};
    var bSettings = (settings && settings.settings) ? settings.settings : {};
    var enabled  = Boolean(settings && settings.ok === true && !bSettings.globalDisable && pages.home === true);
    if (!enabled) { removeSimpleHomeBlocker(); return; }
    if (!allowBlockerInit) return;
    var link = document.createElement('link');
    link.rel = 'stylesheet'; link.href = 'css/menu-blocker.css';
    document.head.appendChild(link);
    await (async function() {
      var s1 = document.createElement('script');
      s1.src = 'js/data/country-codes-all.js';
      document.body.appendChild(s1);
      await new Promise(function(r){ s1.onload = r; });
      if (!allowBlockerInit) return;
      var s2 = document.createElement('script');
      s2.src = 'js/menu-blocker.js';
      document.body.appendChild(s2);
      await new Promise(function(r){ s2.onload = r; });
    })();
    if (!allowBlockerInit) return;
    var markup = await (await fetch('menu-blocker.html', { cache: 'no-store' })).text();
    if (!allowBlockerInit) return;
    var parser = new DOMParser();
    var parsed = parser.parseFromString(markup, 'text/html');
    var overlay = parsed.querySelector('#mb-overlay');
    if (!overlay) throw new Error('menu-blocker markup missing #mb-overlay root.');
    var simple = document.getElementById('mb-overlay-blocker');
    if (simple) simple.replaceWith(overlay);
    if (typeof MenuBlocker === 'function') window.menuBlocker = new MenuBlocker();
  } catch(e) {
    failOpenAndStop('Menu blocker init skipped:', e);
  } finally {
    clearTimeout(fallbackTimer);
  }
})();
</script>
</body>"""

html = sub(html, "</body>", BLOCKER_INIT, "inject blocker-init + side-nav.js before </body>")

# ---------------------------------------------------------------------------
# write output
# ---------------------------------------------------------------------------
with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)

# quick sanity checks
CHECKS = [
    ("luxury cinema hero",        "cinema-hero-new"),
    ("blocker div",               "mb-overlay-blocker"),
    ("blocker CSS",               "mobile-half-menu-fix"),
    ("AWG title",                 "Asian Wok &amp; Grill | Pan-Asian Restaurant"),
    ("index follow",              "index, follow"),
    ("AWG logo",                  "asainlogo.webp"),
    ("AWG nav about",             "scrollToSection('.ss-wrapper')"),
    ("AWG nav menu",              "scrollToSection('.menu-oval-section')"),
    ("about image fixed",         "assets/images/about.jpeg"),
    ("AWG story text",            "Asian Wok &amp; Grill, every dish"),
    ("menu img one.jpg",          "Output/one.jpg"),
    ("menu img five.jpg",         "Output/five.jpg"),
    ("menu img two.jpg",          "Output/two.jpg"),
    ("menu img three.jpg",        "Output/three.jpg"),
    ("mocktail link fixed",       "menu.html#mocktail"),
    ("chef special -> menu.html", "menu-oval-card--chef\" href=\"menu.html\""),
    ("food-menu-card id",         "id=\"food-menu-card\""),
    ("events heading AWG",        "Asian Wok &amp; Grill"),
    ("event img 1 fixed",         "Event Folder/Output/event1.jpg"),
    ("gallery img fixed",         "Gallery Images/im2.jpg"),
    ("footer img 1 fixed",        "assets/images/footer/asain1.png"),
    ("order online chips",        "Delivered To Your Door"),
    ("zomato chip",               "zomato.com/nashik/asian-wok"),
    ("swiggy chip",               "swiggy.com/restaurants/nashik"),
    ("no legacy-script-hooks",    "legacy-script-hooks"),
    ("no Namaste Chef text",      "Namaste Chef"),
    ("side-nav.css",              "side-nav.css"),
    ("side-nav.js",               "side-nav.js"),
    ("chat widget",               "cc4fff60-d1e1-46f2-a1ef-dfcf677237d7"),
    ("GA4",                       "G-YTP5QMQJ9K"),
    ("blocker-init script",       "menu-blocker-init"),
    ("scrollToSection fn",        "function scrollToSection"),
    ("loadHomeLiveEvents fn",     "function loadHomeLiveEvents"),
    ("no cinema hero lost",       "cinema-card-new--center"),
    ("no old hero-slider",        "class=\"hero-slider\""),
    ("no old about-section",      "class=\"about-section\""),
    ("no old menu-section",       "class=\"menu-section\""),
    ("no old exclusive-v2",       "class=\"exclusive-v2\""),
    ("no old presence-section",   "class=\"presence-section\""),
]

print("\n== SANITY CHECKS ==")
passed = 0
warned = 0
for label, token in CHECKS:
    # For "no X" checks, we WANT the token to be absent
    if label.startswith("no "):
        if token not in html:
            print(f"  [OK]   {label}")
            passed += 1
        else:
            print(f"  [WARN] {label}: '{token}' STILL PRESENT")
            warned += 1
    else:
        if token in html:
            print(f"  [OK]   {label}")
            passed += 1
        else:
            print(f"  [WARN] {label}: '{token}' NOT FOUND")
            warned += 1

print(f"\n== DONE ==  {passed} passed  /  {warned} warnings")
print(f"Output: {OUT}")
