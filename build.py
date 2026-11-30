from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'dist'
PHONE = 'tel:+14036126766'
EMAIL = 'cleaninggurucarpetcleaning@gmail.com'

ICONS = {
    'spark': '<path d="M12 1.8c0 5.8 4.3 10.2 10.2 10.2C16.3 12 12 16.4 12 22.2 12 16.4 7.7 12 1.8 12 7.7 12 12 7.6 12 1.8Z" fill="currentColor" stroke="none"/>',
    'phone': '<path d="M7.1 3.5 4.9 4a2 2 0 0 0-1.5 2.2 16 16 0 0 0 14.4 14.4 2 2 0 0 0 2.2-1.5l.5-2.2a1.4 1.4 0 0 0-.8-1.6l-3.2-1.4a1.4 1.4 0 0 0-1.5.3L13.6 16a12 12 0 0 1-5.5-5.5l1.7-1.4a1.4 1.4 0 0 0 .3-1.5L8.7 4.3a1.4 1.4 0 0 0-1.6-.8Z"/>',
    'pin': '<path d="M19 10c0 5-7 10-7 10S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.5"/>',
    'shield': '<path d="M12 22s7-3.5 7-10V5l-7-3-7 3v7c0 6.5 7 10 7 10Z"/><path d="m9 12 2 2 4-4"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5l3 1.8"/>',
    'house': '<path d="m3 11 9-8 9 8M5.5 9v11h13V9M10 20v-5h4v5"/>',
    'drop': '<path d="M12 3C9.7 6.8 5.8 10.2 5.8 14.2a6.2 6.2 0 0 0 12.4 0C18.2 10.2 14.3 6.8 12 3Z"/><path d="M9 14.5c0 1.5.9 2.6 2.2 3.1"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'close': '<path d="m6 6 12 12M18 6 6 18"/>',
    'menu': '<path d="M4 8h16M4 16h16"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    'chevron': '<path d="m14.5 5-7 7 7 7"/>',
    'wand': '<path d="m13.5 15.5 5-9m-7 8.5 5.5-10.5c.6-1 1.5-1.5 2.5-1.5H22m-9.5 11.5L5 17l-2 3h13l-1-3-2.5-2.5Z"/>',
}

def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def logo():
    return '<a class="brand" href="/" aria-label="Cleaning Guru home"><img class="brand-image" src="/assets/cleaning-guru-logo.jpg" alt="" width="100" height="100"><span>Cleaning Guru</span></a>'

def call(text='Call now', cls=''):
    return f'<a class="button {cls}" href="{PHONE}">{icon("phone")} {text}</a>'

def quote(label='Get a free quote', service='', cls='button-sky'):
    return f'<a class="button {cls}" href="/#contact" aria-haspopup="dialog" data-quote data-service="{service}">{label}</a>'

def header(page):
    links = [('Services','/services/'),('Our process','/our-process/'),('About','/about-us/'),('FAQ','/#faq')]
    current = ' aria-current="page"'
    nav = ''.join(f'<a href="{url}"{current if url == page else ""}>{name}</a>' for name,url in links)
    return f'''<header class="site-header shell">
      {logo()}
      <button class="mobile-menu icon-button" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav">{icon("menu")}</button>
      <nav class="site-nav" id="site-nav" aria-label="Main navigation">{nav}</nav>
      {call(cls='button-leaf header-call')}
    </header>'''

def socials():
    return '''<div class="socials"><a href="https://www.facebook.com/474017126010911">Facebook</a><a href="https://www.instagram.com/cleaning_guru_/">Instagram</a><a href="https://www.tiktok.com/@cleaning_guru9">TikTok</a></div>'''

def footer():
    return f'''<footer class="site-footer" id="contact">
      <div class="shell footer-inner">
        <div class="footer-lead">
          <div><p class="eyebrow">{icon("spark")} Free estimates</p><h2>Let's talk <em>cleaning.</em></h2><p>Tell us what needs a clean and we’ll help you choose the right service.</p><div class="actions">{quote()}{call("(403) 612-6766","button-light")}</div></div>
          <div class="service-area">
            <h3>{icon("pin")} Serving Calgary</h3>
            <p>Calgary, Alberta · T3K 5Z3</p>
            <p class="service-area-hours">{icon("clock")} Available Monday to Saturday</p>
            <div class="service-map">
              <iframe title="Google Maps view of Cleaning Guru's published location in Calgary" src="https://www.google.com/maps/embed?pb=!1m17!1m12!1m3!1d5004.910235548795!2d-114.0534827!3d51.1553984!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m2!1m1!2zNTHCsDA5JzE5LjQiTiAxMTTCsDAzJzEyLjUiVw!5e0!3m2!1sen!2sca!4v1796032221216!5m2!1sen!2sca" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
              <a class="map-link" href="https://www.google.com/maps/dir/?api=1&amp;destination=51.1553984%2C-114.0534827">Get directions</a>
            </div>
          </div>
        </div>
        <div class="footer-nav">
          <div>{logo()}<p>Carpet, rug and upholstery care for Calgary homes and businesses.</p></div>
          <div><h3>Explore</h3><a href="/services/">Services & pricing</a><a href="/our-process/">Our process</a><a href="/about-us/">About us</a><a href="/#faq">FAQs</a></div>
          <div><h3>Contact</h3><a href="{PHONE}">(403) 612-6766</a><a class="email-link" href="mailto:{EMAIL}">{EMAIL}</a>{socials()}</div>
        </div>
        <div class="footer-end"><p>© 2026 Cleaning Guru Carpet & Upholstery Cleaning</p><a href="/policies/">Cancellation policy</a></div>
      </div>
    </footer>'''

SERVICES = [
    ('residential','Residential carpet cleaning','For rooms, stairs and landings in houses, condos and apartments.','$0.35 / sq ft','Freshly cleaned carpet in a living room'),
    ('commercial','Commercial carpet cleaning','Portable equipment for offices and other commercial spaces.','$0.25 / sq ft','Carpeted office corridor'),
    ('upholstery','Upholstery cleaning','Care for sofas, sectionals, dining chairs and other fabric furniture.','From $10 / dining chair','Light upholstered armchair'),
    ('rugs','Area rug cleaning','Cleaning for synthetic and natural fibres, including cowhide rugs.','$0.90 / sq ft','Carpet extraction wand in use')
]

def service_card(service):
    key, name, desc, cost, alt = service
    return f'''<article class="service-card">
      <a class="service-media" href="/services/#{key}" tabindex="-1" aria-hidden="true"><img src="/assets/{key}.jpg" alt="" loading="lazy" width="800" height="520"></a>
      <div class="service-copy"><p class="rate">{cost}</p><h3><a href="/services/#{key}">{name}</a></h3><p>{desc}</p></div>
    </article>'''

FAQ = [
    ('Should I vacuum before my appointment?', 'Please vacuum carpets, rugs and upholstery before your appointment for the best results. You can also add vacuuming to your booking. If neither takes place, Cleaning Guru can’t guarantee the final result.'),
    ('Do I need to move furniture?', 'Clear loose items and the tops of any furniture that may need to move. Please move fragile or valuable items yourself. Moving heavy furniture or clearing many items may cost extra.'),
    ('Should I tell you about stains ahead of time?', 'Yes. Knowing what caused a stain helps your technician choose the right treatment. If the cause is unknown, we start with our standard stain treatment.'),
    ('Do you offer a senior discount?', 'Yes. Mention it when booking to receive 15% off services on bookings above the $100 minimum.'),
    ('Can I book a last-minute cleaning?', 'Yes, subject to availability. Last-minute bookings have a $30 additional fee.'),
    ('Do promotions apply to the minimum charge?', 'Promotions do not apply to the $100 minimum service charge.')
]

def faq():
    rows = ''.join(f'<details><summary>{q}<span>{icon("plus")}</span></summary><div class="faq-answer"><p>{a}</p></div></details>' for q,a in FAQ)
    return f'''<section class="block shell faq" id="faq" aria-labelledby="faq-title">
      <div class="faq-intro"><p class="eyebrow">Before your appointment</p><h2 id="faq-title">Good to <em>know.</em></h2><p>How to prepare, what to flag and how booking works.</p></div><div class="faq-list">{rows}</div>
    </section>'''

GALLERY = [
    (1, 'Carpet around a chair after cleaning'),
    (2, 'Cleaning Guru technician at work'),
    (4, 'Close-up of upholstery from the Cleaning Guru gallery'),
]

def home():
    return f'''<main id="main">
      <div class="shell">
        <section class="hero" aria-labelledby="hero-title">
          <div class="hero-content">
            <p class="eyebrow hero-kicker">{icon("pin")} Carpet & upholstery cleaning in Calgary</p>
            <h1 id="hero-title"><span>A deeper clean.</span><em>A fresher space.</em></h1>
            <div class="hero-detail">
              <img class="hero-thumb" src="/assets/hero-detail.jpg" width="150" height="150" alt="" aria-hidden="true">
              <div><p>Portable hot water extraction for carpets, rugs and upholstery in Calgary homes and businesses.</p>
              <div class="actions">{quote()}{call(cls='button-outline')}</div></div>
            </div>
          </div>
          <div class="hero-photo"><img src="/assets/hero-sky.jpg" width="1672" height="941" alt="A carpet-cleaning wand on an ivory rug in a sunlit living room" fetchpriority="high"></div>
          <a class="button button-sky hero-process-link" href="/our-process/">{icon("wand")} How we clean</a>
        </section>
        <ul class="trust-strip" aria-label="Cleaning Guru at a glance">
          <li>{icon("shield")} Licensed, insured & WCB covered</li>
          <li>{icon("drop")} Portable hot water extraction</li>
          <li>{icon("house")} Residential & commercial</li>
          <li>{icon("pin")} Calgary owned since 2013</li>
        </ul>
      </div>
      <section class="block shell" id="services" aria-labelledby="service-title">
        <div class="section-head"><div><p class="eyebrow">Services & pricing</p><h2 id="service-title">What we <em>clean.</em></h2></div><a class="button button-outline" href="/services/">View all services</a></div>
        <div class="service-grid">{''.join(service_card(s) for s in SERVICES)}</div>
        <p class="fine-print">$100 minimum service charge. Find deep-clean, stair and specialty rates on the services page.</p>
      </section>
      <section class="shell process-feature" aria-labelledby="process-title">
        <div class="process-art"><img src="/assets/gallery-3.jpg" alt="Cleaning Guru technician using an extraction wand on a carpet" width="600" height="800" loading="lazy"></div>
        <div class="process-copy"><p class="eyebrow">{icon("drop")} Our process</p><h2 id="process-title">We bring the <em>equipment to you.</em></h2><p>Our portable hot water extraction system reaches spaces a truck-mounted system can’t. We assess the fabric, pre-treat areas that need extra attention and finish with a dry pass to help with drying.</p><a href="/our-process/" class="button button-light">See how we clean</a></div>
      </section>
      <section class="block shell" aria-labelledby="work-title">
        <div class="section-head"><div><p class="eyebrow">Photo gallery</p><h2 id="work-title">Our work <em>in Calgary.</em></h2></div><a class="button button-outline" href="https://ca.nextdoor.com/pages/cleaning-guru/">Read local recommendations</a></div>
        <div class="gallery">{''.join(f'<a href="/assets/gallery-{i}.jpg" data-gallery aria-haspopup="dialog" aria-label="{label}"><img src="/assets/gallery-{i}.jpg" alt="{label}" width="900" height="650" loading="lazy"><span>{icon("plus")}</span></a>' for i, label in GALLERY)}</div>
      </section>
      {faq()}
    </main>'''

def inner_intro(label,title,description):
    return f'<header class="page-intro"><p class="eyebrow">{label}</p><h1>{title}</h1><p>{description}</p></header>'

def prices(items):
    return '<dl class="prices">' + ''.join(f'<div><dt>{label}</dt><dd>{cost}</dd></div>' for label,cost in items) + '</dl>'

SERVICE_RATES = {
 'residential': ([('Rooms','$0.35 / sq ft'),('Deep clean rooms','$0.50 / sq ft'),('Stairs & landings','$3.50 / stair'),('Deep clean stairs','$5.00 / stair')], 'Deep cleaning includes soap agitation in heavily soiled areas.'),
 'commercial': ([('Rooms','$0.25 / sq ft'),('Deep clean rooms','$0.35 / sq ft'),('Stairs & landings','$3.00 / stair'),('Deep clean stairs','$3.50 / stair')], 'Deep cleaning includes soap agitation in heavily soiled areas.'),
 'upholstery': ([('Three-seat sofa','$100'),('Loveseat','$85'),('Chair','$60'),('Ottoman','From $20'),('Dining chair','From $10'),('Small sectional','$130'),('Large sectional','From $180')], 'Sectional pricing depends on size and the number of pieces. Up to two throw pillows are included with couch cleaning. Ask your technician about sectional pillows.'),
 'rugs': ([('Synthetic fibres','$0.90 / sq ft'),('Natural fibres','$1.40 / sq ft')], 'We test rugs for colourfastness. Cowhide rugs can also be cleaned.'),
}

def services():
    rows = []
    for key,name,desc,starting_rate,alt in SERVICES:
        rates,note = SERVICE_RATES[key]
        rows.append(f'''<article class="pricing-card" id="{key}">
          <div class="pricing-summary">
            <div class="pricing-media"><img src="/assets/{key}.jpg" alt="{alt}" width="800" height="520" loading="lazy"></div>
            <div class="pricing-copy">
              <p class="rate">{starting_rate}</p>
              <h2><button class="pricing-toggle" type="button" aria-expanded="false" aria-controls="{key}-details">{name}<span class="pricing-icon">{icon("plus")}</span></button></h2>
              <p>{desc}</p>
            </div>
          </div>
          <div class="pricing-detail" id="{key}-details">
            <div class="pricing-detail-clip">
              <div class="pricing-detail-copy">
                <div class="pricing-detail-heading"><p aria-hidden="true">{name}</p><button class="icon-button pricing-close" type="button" aria-label="Close {name.lower()} pricing">{icon("close")}</button></div>
                {prices(rates)}
                <p class="fine-print">{note}</p>
                {quote(service=name, cls="button-outline")}
              </div>
            </div>
          </div>
        </article>''')
    return f'''<main id="main" class="shell inner-page">
      {inner_intro("Calgary cleaning services","Services & <em>pricing.</em>","Find the right service for your space. We offer free estimates and a $100 minimum service charge.")}
      <div class="pricing-grid">{''.join(rows)}</div>
      <section class="extra-services"><p class="eyebrow">More ways we can help</p><h2>Additional <em>services.</em></h2>
        <div class="extra-grid">
          <article><h3>Spot treatment</h3><p>Standard spot treatment is included. If a stain requires a larger amount of a specialist product, pricing depends on the amount used.</p></article>
          <article><h3>Fabric protection & deodorizing</h3><p>Ask about 3M Scotchgard and deodorizer options. Pricing varies with the application.</p></article>
          <article><h3>Vacuuming</h3><p>Add vacuuming to your appointment if you need help preparing your carpets, rugs or upholstery.</p></article>
        </div>
        <article class="maid-card"><div><p class="eyebrow">Homes & workplaces</p><h3>Professional housekeeping</h3><p>Regular, deep and move-in or move-out cleaning. We can clean kitchens, bathrooms, bedrooms and common areas, including floors, baseboards and reachable interior windows.</p>{quote(service="Professional housekeeping")}</div><div>{prices([("Standard housekeeping","$45 / hour"),("Deep cleaning","$50 / hour"),("Apartment minimum","2 hours"),("Townhome minimum","4 hours"),("1,200–1,500 sq ft home minimum","8 hours")])}<p class="fine-print">Larger homes vary. The final estimate depends on the work and time required. Let us know what you need when you book.</p></div></article>
      </section>
    </main>'''

PROCESS = [
 ('Walk through the space','We look at the carpet and upholstery with you and decide which cleaning method and products fit the job.'),
 ('Pre-treat the fabric','We apply an appropriate pre-spray and treat stubborn marks before extraction as needed.'),
 ('Extract with hot water','We use portable hot water extraction, then make a dry vacuum pass to help reduce drying time.'),
 ('Treat remaining spots','When needed, we can offer additional spot treatment. Fabric protection and deodorizers are available.'),
 ('Finish and reset','We place blocks or cards under furniture we moved. Carpet grooming is available on request.'),
 ('Review the results','We walk through the finished areas with you and answer any questions.')
]

def process():
    steps = ''.join(f'<li><div><h2>{name}</h2><p>{desc}</p></div></li>' for name,desc in PROCESS)
    return f'''<main id="main" class="shell inner-page">
      {inner_intro("Our process","How we <em>clean.</em>","From the first walkthrough to the final check, here’s what happens during a Cleaning Guru visit.")}
      <div class="process-page"><img src="/assets/hero-sky.jpg" alt="A carpet extraction wand and a rug in a living room" width="1672" height="941"><ol>{steps}</ol></div>
    </main>'''

def about():
    return f'''<main id="main" class="shell inner-page">
      {inner_intro("About Cleaning Guru","Calgary owned <em>since 2013.</em>","We started Cleaning Guru after five years of residential and commercial carpet cleaning in Calgary.")}
      <section class="about-panel"><div><h2>Our <em>story.</em></h2><p>We wanted the freedom to take better care of our customers and set our own standard for the work. Today we clean carpets, area rugs and upholstery in Calgary homes and businesses.</p><p>Our portable system helps us reach places truck-mounted equipment can’t. We’re licensed, insured and WCB covered, and contactless service is available.</p>{quote()}</div><img src="/assets/team.jpg" alt="Portrait from the Cleaning Guru team’s original website" width="750" height="750"></section>
    </main>'''

def policies():
    return f'''<main id="main" class="shell inner-page">
      {inner_intro("Booking policies","Cancellation <em>policy.</em>","Please give us at least 24 hours’ notice to cancel or reschedule your cleaning.")}
      <div class="policy-card"><p>If you have an emergency or need to reschedule within 24 hours, we can accommodate a new time provided you keep the rescheduled appointment. If the notice or rescheduling terms aren’t met, Cleaning Guru may charge 50% of the quoted amount.</p>{call(cls='button-leaf')}</div>
    </main>'''

def dialogs():
    options = ''.join(f'<option>{name}</option>' for _,name,_,_,_ in SERVICES)
    return f'''<dialog class="dialog quote-dialog" id="quote-dialog" aria-labelledby="quote-title">
      <div class="dialog-top"><div><p class="eyebrow">Cleaning Guru</p><h2 id="quote-title">Get a free quote</h2></div><button type="button" class="icon-button" data-close aria-label="Close quote form">{icon("close")}</button></div>
      <p>Fill in your details to prepare an email to Cleaning Guru.</p>
      <form id="quote-form">
        <div class="form-grid"><label>Name <input name="name" autocomplete="name" required></label><label>Email <input name="email" type="email" autocomplete="email" required></label><label>Phone <input name="phone" type="tel" autocomplete="tel" required></label><label>Service <select name="service" required><option value="">Choose a service</option>{options}<option>Professional housekeeping</option><option>Something else</option></select></label></div>
        <label>Service address <input name="address" autocomplete="street-address"></label>
        <label>What needs cleaning? <textarea name="message" rows="3" required></textarea></label>
        <div class="actions"><button class="button button-leaf" type="submit">{icon("mail")} Open email draft</button>{call(cls="button-outline")}</div>
      </form>
    </dialog>
    <dialog class="dialog gallery-dialog" id="gallery-dialog" aria-label="Gallery photo">
      <button type="button" class="icon-button gallery-close" data-close aria-label="Close gallery">{icon("close")}</button>
      <img alt=""><div class="gallery-controls"><button type="button" class="icon-button" data-gallery-step="-1" aria-label="Previous photo">{icon("chevron")}</button><span aria-live="polite"></span><button type="button" class="icon-button next-photo" data-gallery-step="1" aria-label="Next photo">{icon("chevron")}</button></div>
    </dialog>'''

def page(route,title,description,content):
    output = ROOT / route.strip('/') / 'index.html'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Cleaning Guru Calgary</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#fcfdf9">
<link rel="icon" href="/assets/cleaning-guru-logo.jpg" type="image/jpeg">
<link rel="stylesheet" href="/styles.css">
<script defer src="/site.js"></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header(route)}
{content}
{footer()}
{dialogs()}
</body>
</html>''')

page('/', 'Carpet & Upholstery Cleaning', 'Portable carpet, rug and upholstery cleaning for Calgary homes and businesses. Call Cleaning Guru for a free estimate.', home())
page('/services/', 'Services & Pricing', 'Compare carpet, rug, upholstery and housekeeping services from Cleaning Guru in Calgary.', services())
page('/our-process/', 'Our Cleaning Process', 'See how Cleaning Guru uses hot water extraction to clean carpets and upholstery in Calgary.', process())
page('/about-us/', 'About Us', 'Cleaning Guru has served Calgary homes and businesses since 2013.', about())
page('/policies/', 'Cancellation Policy', 'Read Cleaning Guru’s booking and rescheduling policy.', policies())
alias = ROOT / 'cleaning-guru/index.html'
alias.parent.mkdir(exist_ok=True)
alias.write_text((ROOT / 'index.html').read_text())
