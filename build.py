import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'dist'
PHONE = 'tel:+14036126766'
EMAIL = 'cleaninggurucarpetcleaning@gmail.com'
SITE_URL = 'https://cleaningguru.ca'
SOCIAL_PROFILES = {
    'Facebook': 'https://www.facebook.com/474017126010911',
    'Instagram': 'https://www.instagram.com/cleaning_guru_/',
    'TikTok': 'https://www.tiktok.com/@cleaning_guru9',
}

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
    'office': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h1m5 0h1m-7 5h1m5 0h1m-5 9v-5h4v5"/>',
    'sofa': '<path d="M5 12V8a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v4M6 16h12M4 19v2m16-2v2"/><path d="M6 15v-3a2 2 0 0 0-4 0v5a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5a2 2 0 0 0-4 0v3"/>',
    'rug': '<rect x="5" y="5" width="14" height="14" rx="1"/><path d="M7 3v2m5-2v2m5-2v2M7 19v2m5-2v2m5-2v2m-5-13 4 4-4 4-4-4z"/>',
    'arrow': '<path d="M5 12h14m-5-5 5 5-5 5"/>',
    'quote': '<path d="M5 3.5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-8l-6 4v-4H5a2 2 0 0 1-2-2v-10a2 2 0 0 1 2-2Z"/><path d="M7 8h10M7 12h6"/>',
    'instagram': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.5" r="1.1" stroke="none" fill="currentColor"/>',
    'facebook': '<path fill="currentColor" stroke="none" d="M14.1 22v-9h3l.5-3.5h-3.5V7.3c0-1 .3-1.8 1.8-1.8h1.9V2.4c-.9-.1-1.8-.2-2.7-.2-2.8 0-4.7 1.7-4.7 4.9v2.4H7.3V13h3.1v9Z"/>',
    'tiktok': '<path fill="currentColor" stroke="none" d="M14 2h3a5.1 5.1 0 0 0 4.6 4.8v3.3a8 8 0 0 1-4.6-1.6v7.3a6.4 6.4 0 1 1-6.4-6.4l.8.1v3.4a3.1 3.1 0 1 0 2.6 3V2Z"/>',
    'wand': '<path d="m13.5 15.5 5-9m-7 8.5 5.5-10.5c.6-1 1.5-1.5 2.5-1.5H22m-9.5 11.5L5 17l-2 3h13l-1-3-2.5-2.5Z"/>',
}

def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

SERVICE_ICONS = {'residential': 'house', 'commercial': 'office', 'upholstery': 'sofa', 'rugs': 'rug'}

def logo():
    return '<a class="brand" href="/" aria-label="Cleaning Guru home"><img class="brand-image" src="/assets/cleaning-guru-logo.jpg" alt="" width="100" height="100"><span>Cleaning Guru</span></a>'

def call(text='Call now', cls=''):
    return f'<a class="button {cls}" href="{PHONE}">{icon("phone")} {text}</a>'

def quote(label='Get a free quote', service='', cls='button-sky'):
    return f'<a class="button {cls}" href="/#contact" aria-haspopup="dialog" data-quote data-service="{service}">{icon("quote")} {label}</a>'

def header(page):
    links = [('Services','/services'),('Our process','/our-process'),('About','/about-us'),('FAQ','/#faq')]
    current = ' aria-current="page"'
    nav = ''.join(f'<a href="{url}"{current if url == page.rstrip("/") else ""}>{name}</a>' for name,url in links)
    return f'''<header class="site-header shell">
      {logo()}
      <button class="mobile-menu icon-button" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav">{icon("menu")}</button>
      <nav class="site-nav" id="site-nav" aria-label="Main navigation">{nav}</nav>
      {call(cls='button-leaf header-call')}
    </header>'''

def socials():
    links = ''.join(f'<a href="{url}" aria-label="Cleaning Guru on {name}" title="{name}">{icon(name.lower())}</a>' for name, url in SOCIAL_PROFILES.items())
    return f'<div class="socials">{links}</div>'

VACUUM_DRAWING = Path(__file__).with_name("footer-vacuum.svg").read_text(encoding="utf-8")

def footer():
    service_links = ''.join(
        f'<a href="{SERVICE_GUIDES[key]["route"].rstrip("/")}">{icon(SERVICE_ICONS[key])} {name}</a>'
        for key, name, *_ in SERVICES
    )
    return f'''<footer class="site-footer" id="contact">
      <div class="shell">
        <div class="footer-grid">
          <div class="footer-brand">
            {logo()}
            <p>Carpet, rug and upholstery care for Calgary homes and businesses.</p>
            {quote()}
            {socials()}
          </div>
          <nav class="footer-links" aria-label="Cleaning services">
            <h2>Services</h2>{service_links}<a href="/services">{icon("arrow")} All services &amp; pricing</a>
          </nav>
          <nav class="footer-links" aria-label="Company and contact">
            <h2>Cleaning Guru</h2><a href="/our-process">Our process</a><a href="/about-us">About us</a><a href="/#faq">FAQs</a>
            <a href="{PHONE}">{icon("phone")} (403) 612-6766</a><a href="mailto:{EMAIL}">{icon("mail")} Email us</a>
          </nav>
          <section class="footer-location" aria-labelledby="footer-location-title">
            <div class="location-details">
              <h2 id="footer-location-title">Serving Calgary</h2>
              <p>{icon("pin")} Calgary, Alberta · T3K 5Z3</p><p>{icon("clock")} Monday to Saturday</p>
              <a class="map-link" href="https://www.google.com/maps/dir/?api=1&amp;destination=51.1553984%2C-114.0534827">{icon("arrow")} Get directions</a>
            </div>
            <iframe title="Google Maps view of Cleaning Guru's published location in Calgary" src="https://www.google.com/maps/embed?pb=!1m17!1m12!1m3!1d20019.64094219518!2d-114.0534827!3d51.1553984!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m2!1m1!2zNTHCsDA5JzE5LjQiTiAxMTTCsDAzJzEyLjUiVw!5e0!3m2!1sen!2sca!4v1796032221216!5m2!1sen!2sca" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
          </section>
        </div>
        <div class="footer-art" id="vacuum">{VACUUM_DRAWING}</div>
        <div class="footer-end"><p>© 2026 Cleaning Guru Carpet &amp; Upholstery Cleaning</p><a href="/policies">Cancellation policy</a></div>
      </div>
    </footer>'''


SERVICES = [
    ('residential','Residential carpet cleaning','Room, stair and landing carpet cleaning for homes, condos and apartments.','$0.35 / sq ft','Freshly cleaned carpet in a living room'),
    ('commercial','Commercial carpet cleaning','Office carpet cleaning for workspaces, hallways and other commercial interiors.','$0.25 / sq ft','Carpeted office corridor'),
    ('upholstery','Upholstery cleaning','Couch and sectional cleaning, plus care for loveseats and dining chairs.','From $10 / dining chair','Light upholstered armchair'),
    ('rugs','Area rug cleaning','Cleaning for synthetic and natural fibres, including cowhide rugs.','$0.90 / sq ft','Carpet extraction wand in use')
]

def service_card(service):
    key, name, desc, cost, alt = service
    return f'''<article class="service-card">
      <a class="service-media" href="/services#{key}" tabindex="-1" aria-hidden="true"><img src="/assets/{key}.jpg" alt="" loading="lazy" width="800" height="520"></a>
      <div class="service-copy"><p class="rate">{icon(SERVICE_ICONS[key])} {cost}</p><h3><a href="/services#{key}">{name}</a></h3><p>{desc}</p></div>
    </article>'''

FAQ = [
    ('Should I vacuum before my appointment?', 'Please vacuum carpets, rugs and upholstery before your appointment for the best results. You can also add vacuuming to your booking. If neither takes place, Cleaning Guru can’t guarantee the final result.'),
    ('How much does carpet cleaning cost in Calgary?', 'Residential room carpet cleaning starts at $0.35 per sq ft, with a $100 minimum service charge. Stairs and deep cleaning are priced separately. <a class="text-link" href="/services">See the full Calgary cleaning price list</a>.'),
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
      <section class="hero" aria-labelledby="hero-title">
        <div class="hero-content shell">
          <p class="eyebrow hero-kicker">{icon("pin")} Carpet &amp; upholstery cleaning in Calgary</p>
          <h1 id="hero-title"><span>A deeper clean.</span><em>A fresher space.</em></h1>
          <p class="hero-description">Portable hot water extraction for carpets, area rugs and upholstery in Calgary homes and workplaces.</p>
          <div class="actions hero-actions">
            {quote()}
            <a class="button button-outline" href="/our-process">{icon("wand")} See how we clean</a>
          </div>
        </div>
        <div class="hero-photo"><picture>
          <source type="image/webp" srcset="/assets/hero-extraction-768.webp 768w, /assets/hero-extraction-1680.webp 1680w" sizes="(max-width: 479px) 480px, 100vw">
          <img src="/assets/hero-extraction.jpg" width="1680" height="840" alt="A technician uses a hot water extraction wand on a rug in a sunlit living room" fetchpriority="high">
        </picture></div>
      </section>
      <ul class="trust-strip shell" aria-label="Cleaning Guru at a glance">
        <li>{icon("shield")} Licensed, insured &amp; WCB covered</li>
        <li>{icon("drop")} Portable hot water extraction</li>
        <li>{icon("house")} Residential &amp; commercial</li>
        <li>{icon("pin")} Calgary owned since 2013</li>
      </ul>
      <section class="block shell" id="services" aria-labelledby="service-title">
        <div class="section-head"><div><p class="eyebrow">Services & pricing</p><h2 id="service-title">What we <em>clean.</em></h2></div><a class="button button-outline" href="/services">View all services</a></div>
        <div class="service-grid">{''.join(service_card(s) for s in SERVICES)}</div>
        <p class="fine-print">$100 minimum service charge. See <a class="text-link" href="/services">carpet and upholstery cleaning prices</a> for deep cleans, stairs and specialty services.</p>
      </section>
      <section class="shell process-feature" aria-labelledby="process-title">
        <div class="process-art"><img src="/assets/gallery-3.jpg" alt="Cleaning Guru technician using an extraction wand on a carpet" width="600" height="800" loading="lazy"></div>
        <div class="process-copy"><p class="eyebrow">{icon("drop")} Our process</p><h2 id="process-title">We bring the <em>equipment to you.</em></h2><p>Our portable hot water extraction system reaches spaces a truck-mounted system can’t. Often called steam carpet cleaning, the process includes stain pre-treatment where needed and a dry extraction pass to help with drying.</p><a href="/our-process" class="button button-light">See how we clean</a></div>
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

SERVICE_GUIDES = {
    'residential': {
        'route': '/services/residential-carpet-cleaning/',
        'title': 'Residential Carpet Cleaning Calgary',
        'description': 'Book carpet cleaning for Calgary homes, condos and apartments. Compare room, stair and deep cleaning rates and get a free quote.',
        'heading': 'Residential carpet cleaning <em>in Calgary.</em>',
        'eyebrow': 'Homes, condos & apartments',
        'intro': 'From one room to a full set of carpeted stairs, we bring portable hot water extraction to Calgary homes.',
        'section': 'Rooms, stairs & landings',
        'body': 'Our portable equipment can reach places a truck-mounted setup can’t. Tell us how many rooms, stairs and landings you’d like cleaned so we can price the work before your visit.',
        'tips': [
            ('Deep carpet cleaning', 'Deep cleaning adds agitation with cleaning solution in heavily soiled areas. Tell us about high-traffic spots or old stains when you book.'),
            ('Move-out carpet cleaning', 'If carpet cleaning is on your move-out checklist, tell us which rooms and stairs are included and when you need access to the unit.'),
            ('Prepare for your visit', 'Vacuum first and clear loose items. If you need us to vacuum or there’s heavy furniture in the way, mention it when you ask for a quote.'),
        ],
    },
    'commercial': {
        'route': '/services/commercial-carpet-cleaning/',
        'title': 'Commercial Carpet Cleaning Calgary',
        'description': 'Calgary office and commercial carpet cleaning with portable hot water extraction. See regular, deep-clean and stair rates and request a free estimate.',
        'heading': 'Commercial carpet cleaning <em>in Calgary.</em>',
        'eyebrow': 'Offices & commercial interiors',
        'intro': 'Carpet cleaning for offices, corridors and stairways in Calgary, with rates for regular and deeper cleaning.',
        'section': 'Office carpet cleaning',
        'body': 'Portable hot water extraction gives us access to spaces a truck-mounted system may not reach. Include floor numbers, access instructions and approximate carpet area when requesting a quote.',
        'tips': [
            ('High-traffic flooring', 'Flag entrances and busy corridors that may need a deep clean. Deeper cleaning includes agitation in heavily soiled areas.'),
            ('Price the full job', 'Room carpet is priced by square footage and stairs by the step. Let us know if the job includes both so we can estimate it accurately.'),
            ('Coordinate building access', 'Tell us about parking, elevators and any building access rules. Ask about contactless service if you won’t be onsite.'),
        ],
    },
    'upholstery': {
        'route': '/services/upholstery-cleaning/',
        'title': 'Upholstery & Couch Cleaning in Calgary',
        'description': 'Get a free quote for couch, sectional, loveseat and dining chair cleaning in Calgary. See Cleaning Guru’s upholstery rates by piece.',
        'heading': 'Upholstery cleaning <em>in Calgary.</em>',
        'eyebrow': 'Couches, sectionals & chairs',
        'intro': 'Have a favourite couch that needs a refresh? We clean sofas, loveseats, sectionals and fabric chairs in Calgary.',
        'section': 'Couch & sectional cleaning',
        'body': 'Upholstery is priced by piece. For larger sectionals, share the number of sections and their approximate size. Let us know about any marks you want us to look at.',
        'tips': [
            ('Sofas & loveseats', 'Cleaning a three-seat sofa includes up to two throw pillows. Ask about pillow pricing when you book a sectional.'),
            ('Chairs & ottomans', 'We also clean armchairs, dining chairs and ottomans. Count separate pieces when requesting your estimate.'),
            ('Stains & fabric care', 'If you know what caused a stain, tell your technician before treatment. Fabric protection and deodorizing are available as extras.'),
        ],
    },
    'rugs': {
        'route': '/services/area-rug-cleaning/',
        'title': 'Area Rug Cleaning in Calgary',
        'description': 'Calgary area rug cleaning for synthetic and natural fibres, including cowhide rugs. See per-square-foot rates and ask for a quote.',
        'heading': 'Area rug cleaning <em>in Calgary.</em>',
        'eyebrow': 'Synthetic & natural fibres',
        'intro': 'Cleaning for the rugs that anchor a room, from synthetic area rugs to natural fibres and cowhide.',
        'section': 'Care for your rug’s fibres',
        'body': 'How we clean a rug depends on what it’s made from. We test for colourfastness and price synthetic and natural fibres at different rates.',
        'tips': [
            ('Measure the rug', 'Share the length and width with the fibre type if you know it. A photo of the care label is helpful if you’re unsure.'),
            ('Mention spills and odours', 'Tell us about visible marks or pet odours when you book. That helps us recommend spot treatment or deodorizing where appropriate.'),
            ('Booking more than one piece?', 'Include every rug in your estimate. If you’re also looking to clean room carpets or a couch, mention them in the same quote request.'),
        ],
    },
}

def service_detail(key):
    guide = SERVICE_GUIDES[key]
    name = next(item[1] for item in SERVICES if item[0] == key)
    rates, note = SERVICE_RATES[key]
    tips = ''.join(f'<article><h3>{heading}</h3><p>{body}</p></article>' for heading, body in guide['tips'])
    return f'''<main id="main" class="shell inner-page">
      {inner_intro(guide["eyebrow"], guide["heading"], guide["intro"])}
      <article class="maid-card service-detail-card">
        <div><h2>{guide["section"]}</h2><p>{guide["body"]}</p><div class="actions">{quote(service=name)}{call(cls="button-outline")}</div></div>
        <div><h3>Cleaning rates</h3>{prices(rates)}<p class="fine-print">{note} The minimum service charge is $100.</p></div>
      </article>
      <section class="extra-services">
        <h2>Before you <em>book.</em></h2><div class="extra-grid">{tips}</div>
        <div class="actions"><a class="button button-outline" href="/services">Compare all services &amp; prices</a><a class="button button-outline" href="/our-process">See our cleaning process</a></div>
      </section>
    </main>'''

def services():
    rows = []
    for key,name,desc,starting_rate,alt in SERVICES:
        rates,note = SERVICE_RATES[key]
        rows.append(f'''<article class="pricing-card" id="{key}">
          <div class="pricing-summary">
            <div class="pricing-media"><img src="/assets/{key}.jpg" alt="{alt}" width="800" height="520" loading="lazy"></div>
            <div class="pricing-copy">
              <p class="rate">{icon(SERVICE_ICONS[key])} {starting_rate}</p>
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
                <div class="actions">
                  {quote(service=name, cls="button-outline")}
                  <a class="button button-outline" href="{SERVICE_GUIDES[key]['route'].rstrip('/')}" aria-label="{name} service details">Service details</a>
                </div>
              </div>
            </div>
          </div>
        </article>''')
    return f'''<main id="main" class="shell inner-page">
      {inner_intro("Calgary cleaning services","Services & <em>pricing.</em>","Compare rates for carpet cleaning, upholstery and area rugs. Quotes are free and there’s a $100 minimum service charge.")}
      <div class="pricing-grid">{''.join(rows)}</div>
      <section class="extra-services"><p class="eyebrow">More ways we can help</p><h2>Additional <em>services.</em></h2>
        <div class="extra-grid">
          <article><h3>Carpet stain treatment</h3><p>Standard spot treatment is included. If a stain needs extra specialist product, the price depends on how much is used.</p></article>
          <article><h3>Fabric protection & pet odours</h3><p>Ask about 3M Scotchgard or deodorizing treatments for pet odours. Pricing varies with the application.</p></article>
          <article><h3>Vacuuming</h3><p>Add vacuuming to your appointment if you need help preparing your carpets, rugs or upholstery.</p></article>
        </div>
        <article class="maid-card"><div><p class="eyebrow">Homes & workplaces</p><h3>Housekeeping & move-out cleaning</h3><p>Book regular housekeeping, a deep clean, or move-in and move-out cleaning in Calgary. We can clean kitchens, bathrooms, bedrooms and common areas, including floors, baseboards and reachable interior windows.</p>{quote(service="Professional housekeeping")}</div><div>{prices([("Standard housekeeping","$45 / hour"),("Deep cleaning","$50 / hour"),("Apartment minimum","2 hours"),("Townhome minimum","4 hours"),("1,200–1,500 sq ft home minimum","8 hours")])}<p class="fine-print">Larger homes vary. The final estimate depends on the work and time required. Let us know what you need when you book.</p></div></article>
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
      {inner_intro("Portable hot water extraction","How we <em>clean.</em>","Steam carpet cleaning is another name for hot water extraction. We use portable equipment and finish with a dry vacuum pass.")}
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

def canonical_url(route):
    return SITE_URL + (route.rstrip('/') or '/')


def structured_data(route, title, service_key):
    organization_id = canonical_url('/') + '#cleaning-guru'
    calgary = {'@type': 'City', 'name': 'Calgary'}
    if route == '/':
        graph = [
            {
                '@type': 'Organization',
                '@id': organization_id,
                'name': 'Cleaning Guru',
                'alternateName': 'Cleaning Guru Carpet Cleaning',
                'url': canonical_url('/'),
                'logo': SITE_URL + '/assets/cleaning-guru-logo-224.png',
                'telephone': PHONE.removeprefix('tel:'),
                'email': EMAIL,
                'foundingDate': '2013',
                'areaServed': calgary,
                'sameAs': list(SOCIAL_PROFILES.values()),
            },
            {
                '@type': 'WebSite',
                '@id': canonical_url('/') + '#website',
                'name': 'Cleaning Guru',
                'url': canonical_url('/'),
                'inLanguage': 'en-CA',
                'publisher': {'@id': organization_id},
            },
        ]
    else:
        trail = [('Home', '/')]
        if service_key:
            trail.append(('Services & pricing', '/services/'))
        trail.append((title, route))
        graph = [{
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': index, 'name': label, 'item': canonical_url(path)}
                for index, (label, path) in enumerate(trail, 1)
            ],
        }]
        if service_key:
            name = next(item[1] for item in SERVICES if item[0] == service_key)
            graph.append({
                '@type': 'Service',
                '@id': canonical_url(route) + '#service',
                'name': name,
                'serviceType': name,
                'url': canonical_url(route),
                'description': SERVICE_GUIDES[service_key]['description'],
                'provider': {'@id': organization_id},
                'areaServed': calgary,
            })
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('<', '\\u003c')


def page(route, title, description, content, service_key=None):
    output = ROOT / route.strip('/') / 'index.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    page_title = escape(f'{title} | Cleaning Guru')
    page_description = escape(description)
    page_url = escape(canonical_url(route))
    image_file, image_width, image_height = ('hero-extraction.jpg', 1680, 840) if route == '/' else ('hero-sky.jpg', 1672, 941)
    share_image = f'{SITE_URL}/assets/{image_file}'
    output.write_text(f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page_title}</title>
<meta name="description" content="{page_description}">
<link rel="canonical" href="{page_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Cleaning Guru">
<meta property="og:locale" content="en_CA">
<meta property="og:title" content="{page_title}">
<meta property="og:description" content="{page_description}">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="{share_image}">
<meta property="og:image:width" content="{image_width}">
<meta property="og:image:height" content="{image_height}">
<meta property="og:image:alt" content="Carpet extraction wand on a rug in a sunlit living room">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fcfdf9">
<link rel="icon" href="/assets/cleaning-guru-logo.jpg" type="image/jpeg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:ital,wght@0,400;0,500;0,600;1,400;1,600&amp;display=swap">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{structured_data(route, title, service_key)}</script>
<script defer src="/site.js"></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header(route)}
{content}
{footer()}
{dialogs()}
</body>
</html>''', encoding='utf-8')


pages = [
    ('/', 'Carpet & Upholstery Cleaning Calgary', 'Calgary carpet, upholstery and area rug cleaning with portable hot water extraction. Serving homes and businesses since 2013. Get a free quote.', home()),
    ('/services/', 'Carpet Cleaning Prices in Calgary', 'See real rates for residential and commercial carpet cleaning, stairs, upholstery and area rugs in Calgary. Free quotes and a $100 minimum service charge.', services()),
    ('/our-process/', 'Steam Carpet Cleaning in Calgary', 'See how Cleaning Guru uses portable hot water extraction to clean Calgary carpets, from pre-treating stains to the final dry vacuum pass.', process()),
    ('/about-us/', 'About Our Calgary Carpet Cleaners', 'Meet Cleaning Guru, a Calgary-owned carpet and upholstery cleaning business serving homes and workplaces since 2013.', about()),
    ('/policies/', 'Cancellation Policy', 'Read Cleaning Guru’s cancellation and rescheduling policy for carpet, upholstery, rug and housekeeping appointments.', policies()),
]
for route, title, description, content in pages:
    page(route, title, description, content)

for key, guide in SERVICE_GUIDES.items():
    page(guide['route'], guide['title'], guide['description'], service_detail(key), service_key=key)

alias = ROOT / 'cleaning-guru/index.html'
alias.parent.mkdir(exist_ok=True)
alias.write_bytes((ROOT / 'index.html').read_bytes())

routes = [item[0] for item in pages] + [guide['route'] for guide in SERVICE_GUIDES.values()]
locations = '\n'.join(f'  <url><loc>{escape(canonical_url(route))}</loc></url>' for route in routes)
(ROOT / 'sitemap.xml').write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{locations}
</urlset>
''', encoding='utf-8')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n', encoding='utf-8')
