# Cleaning Guru redesign

The site is static and serves its layout and imagery locally. Geist loads from Google Fonts for headings and interface text. The footer uses a compact Google Maps share embed with a wider neighbourhood view centred on the same pin as the [original contact map](https://cleaningguru.ca/#59cbd3e8-a3e2-418c-a6d9-28c96592a96f). From this folder, run:

```sh
python3 -m http.server 4173 --bind 127.0.0.1 --directory dist
```

Open [the local preview](http://127.0.0.1:4173/).

Edit `build.py` for page content or shared markup and run `python3 build.py` to regenerate the HTML. Styles, interaction code and assets live in `dist`. The quote form prepares an email in the visitor’s mail app. The visitor sends the completed message from there.

Business information, gallery photos and rates come from the [Cleaning Guru website](https://cleaningguru.ca/) and its [services page](https://cleaningguru.ca/services). The process, team photo and cancellation terms come from the original [process](https://cleaningguru.ca/our-process), [about](https://cleaningguru.ca/about-us) and [policies](https://cleaningguru.ca/policies) pages.

## Search and publishing

The HTML generator emits a title, description, canonical URL and social preview for each page. It also builds the sitemap and robots file. Canonicals retain the existing paths on `https://cleaningguru.ca`. The duplicate `/cleaning-guru/` route canonicalizes to the homepage. Serve the canonical paths directly on the official host and keep this sitemap at `/sitemap.xml`. The public Vercel demo is intended for review and sends an `X-Robots-Tag: noindex` header. [Google canonical URL guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)

| Page | Calgary search intent |
| --- | --- |
| Home | Carpet cleaning, upholstery cleaning, portable hot water extraction |
| Services & pricing | Carpet cleaning prices, deep cleaning and stair rates |
| Residential carpet | Home, condo, apartment, stair and move-out carpet cleaning |
| Commercial carpet | Office and commercial carpet cleaning, high-traffic areas |
| Upholstery | Couch, sofa, sectional, loveseat and dining chair cleaning |
| Area rugs | Area rug cleaning, synthetic and natural fibres |
| Our process | Steam carpet cleaning, hot water extraction, stain pre-treatment |

Terms are prioritized by relevance to the business and the language used in Calgary search results. Search volumes and ranking changes require Google Ads or Search Console data. [Cleaning Guru service details](https://cleaningguru.ca/services) · [Google SEO guidance](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)

## Branding

The official house-and-leaf logo is the original [Cleaning Guru website asset](https://img1.wsimg.com/isteam/ip/994a1b93-a705-4603-9141-9e0bf2f03589/logo/e7787e15-0c47-4dde-9dda-143f62344913.jpg), saved locally as `dist/assets/cleaning-guru-logo.jpg`. The palette uses logo-inspired leaf green and walnut, with sky blue (`#8dcfed`) for accents.

## Hero artwork

The homepage uses an original built-in ImageGen cleaning scene. Its source for the website is `dist/assets/hero-extraction.jpg`, with two responsive WebP variants. The extraction wand stays in view in the phone and desktop crops.

> Original cinematic editorial photo for the full-width hero of Cleaning Guru, a professional carpet and upholstery cleaning business. Wide panoramic 2:1 composition. Show active professional carpet cleaning as the unmistakable subject: a recognizable triangular stainless-steel hot water extraction wand head is flush on the plush pale rug, centered horizontally and around 75% down the image, with one realistic polished tube leading diagonally toward a forest-green-sleeved technician’s hand near the lower right, and a natural hose behind. The wand and scene of freshly cleaned carpet should read immediately in a narrow centre crop. At the lower left, sunlit oat-coloured linen sofa, muted sky-blue cushion, and restrained natural wood establish a stylish, lived-in room. Refined golden morning side light, a soft atmosphere, tactile close-up carpet fibres, realistic shadows, cream, soft sky blue and leaf green. The upper 42 percent must be a quiet, uninterrupted cream wall and diffuse daylight fading to warm ivory #fcfdf9 across the entire width, intentionally clear enough for dark website type. Keep the action, strong contrast, windows, sofa, and any plant entirely below that copy-safe top region; an off-frame technician is fine. Reserve the darkest details for the bottom foreground. Clean editorial realism with atmospheric depth, in a wide composition like a film still. No skyline, street, skyline through window, text, logo, UI, mockup, tape, design border or watermark.

The original cleaning scene was created and recoloured with built-in ImageGen. It remains in use on the Our Process page as `dist/assets/hero-sky.jpg`.

> Use case: ads-marketing. Original wide full-bleed editorial hero image for Cleaning Guru, a Calgary carpet cleaning service. A bright, beautifully styled lived-in modern home, with soft warm daylight, cream linen sofa visible in the UPPER RIGHT, deep forest green touches, oak floor and a large beautiful lightly textured warm ivory rug. Show the action and physical reality of professional hot-water extraction: a recognizable wide triangular polished stainless steel carpet extraction wand head lies flush on the rug, around x=47% y=76%, its long single steel tube angles up to the right to the hands of a cropped technician in forest green workwear standing at x=73%, back or side view, with one hose attached. The scene must remain a gorgeous premium interior photo with photographic realism and no weird machine geometry. Plenty of carpet and movement of light in the lower left. Upper left quadrant is visually expendable because a separate website text panel will cover it. Place the main details across upper right and lower middle. A composed interior design campaign with authentic film grain, tactile natural materials, strong directional window daylight, dark leafy shadows and clean surfaces. Forest #2F4A3A, cream #F5EBDD, very sparse muted coral accents. Wide 2:1 or 16:9 image. Edge-to-edge photography. No text, logo, frame, watermark, graphic shapes, UI or borders.


The update used this prompt.

> Edit the supplied existing Cleaning Guru hero photograph. Make one selective color update only: change the small coral/rust throw pillow behind the worker’s hands, on the cream sofa, to natural muted sky blue (#8bc9e8 in the lit midtones). Preserve the exact original wide landscape composition, framing, worker pose, face crop, hands, wand geometry, hose, sofa, cushions other than the coral cushion, room, textiles, lighting, camera angle, shadows, contrast and grain. Keep the pillow shape, stitching and material unchanged. Preserve the original aspect ratio as closely as possible. No new objects, words, borders, logos, or graphics.

## Footer artwork

The shared footer includes the hand-drawn paths from `footer-vacuum.svg`. CSS moves the vacuum from right to left, rolls its wheel and brush, and reveals a strip of groomed carpet immediately behind the nozzle. Reduced-motion mode shows the parked illustration.
