# Kilele Coffee Roasters

A single-page shop for a Kenyan single-origin coffee roaster: catalogue with
filters and sorting, quick view, cart with a discount code and county-based
delivery fees, a three-step order form that hands the order to WhatsApp or
email, an interactive map of the coffee counties, a brew calculator and timer,
a roast finder, a Coffee Club builder, a story section, a journal, reviews,
questions and a newsletter sign-up.

Everything a visitor sees and does on this site runs in their browser. There is
**no server code and no build step**: the folder is the website.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole site: markup, styles, script, photos and fonts, in one file |
| `vercel.json` | Security headers for Vercel, including the script permission |
| `update-csp-hash.py` | Re-creates the script permission after you edit the JavaScript |
| `404.html` | The "page not found" page |
| `robots.txt`, `sitemap.xml` | Tell search engines what exists |
| `site.webmanifest` | Lets phones add the site to the home screen |
| `favicon.svg`, `favicon-16.png`, `favicon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` | Icons |
| `og-image.jpg` | The picture shown when the site is shared on WhatsApp, X, Facebook and similar |

## Put it online with GitHub and Vercel

1. Create a new repository on GitHub (for example `kilele-coffee`) and upload
   every file from this folder. Keep them in the top level of the repository,
   not inside a sub-folder.
2. On [vercel.com](https://vercel.com) choose **Add new > Project** and import
   the repository.
3. Vercel sees a plain static site, so leave **Framework Preset** as *Other*,
   and leave **Build Command** and **Output Directory** empty.
4. Choose **Deploy**. Your site is live a moment later on an address like
   `your-project.vercel.app`, with HTTPS and the security headers switched on.
5. Add your own domain under **Settings > Domains**. HTTPS is set up for you.

Any later change pushed to GitHub is deployed automatically.

To try the site on your own computer first, double-click `index.html`.
(Browsers apply the security headers only over the internet, so they are not
active when the file is opened from disk.)

## What still needs a real service

The site never pretends to take money. A visitor builds an order and it reaches
you as a message; you confirm stock and take payment yourself.

| What visitors can do | How it works now | To make it automatic |
| --- | --- | --- |
| Send an order | The order opens in WhatsApp (or their email program) as a written message with a reference number | Keep as it is, or connect a form service |
| Pay | M-Pesa to your till, pay on delivery, or a card link you send | An M-Pesa (Daraja) or card payment provider on a small server. That server must create and verify the payment; a browser alone cannot do it safely |
| Join the mailing list | Their email program opens with the request written | Set `newsletterEndpoint` (see below) to the address of a mailing service |

There is no login, and nothing tracks visitors.

## Before you go live: replace the placeholders

Open `index.html` and search for the word `PLACEHOLDER`. Each mark sits next to
something invented for this demo. The most important ones:

1. **Domain.** Replace `kilele.example` with your real web address. It appears
   in `index.html`, `robots.txt` and `sitemap.xml`.
2. **Contact details.** In the QUICK SETTINGS block near the top of
   `index.html`: the WhatsApp number, the email address and the M-Pesa till
   number. Also change the address, opening hours and telephone number in the
   footer, and the phone number written for visitors who have JavaScript
   switched off.
3. **Prices.** The price of each coffee is written on its product card in the
   shop section (`data-price`), and also in the search-engine description at
   the top of the page. Coffee Club prices are in the script
   (`CLUB_BASE`, in part 5 of the page script).
4. **Product details.** Flavour notes, roast levels, altitudes and variety
   names are examples. Change them to match the coffee you actually sell.
5. **Reviews and numbers.** The customer reviews, the "4.9 out of 5" rating,
   the number of bags roasted and the farm details are examples. Replace them
   with real ones or remove them. Do not present them as real until they are.
6. **Social links.** The Instagram, X and Facebook links in the footer point to
   the sites' home pages, not to your profiles.
7. **Legal pages.** The Privacy Policy and Terms are templates written for a
   Kenyan business (they refer to the Data Protection Act, 2019). Have them
   checked by someone qualified before you rely on them.
8. **Photos.** The photos are illustrations made for this demo. Swap in photos
   of your own farm, roastery and bags when you have them.

## QUICK SETTINGS

Near the top of `index.html`, just after `<body>`, there is a settings block
between `<script type="application/json" id="store-config">` and `</script>`.
Change only the values.

| Setting | What it changes |
| --- | --- |
| `currency` | The three-letter currency code printed before every price |
| `whatsapp` | The WhatsApp number orders are sent to, in international form (`2547...`) or local form (`07...`) |
| `email` | The address used for the email links and the newsletter fallback |
| `mpesaTill` | The M-Pesa till or buy-goods number shown at checkout |
| `freeDeliveryOver` | Orders at or above this amount are delivered free |
| `promo` | The discount code and its percentage |
| `deliveryFees` | Delivery cost per zone: A = Nairobi, B = Kiambu, Kajiado and Machakos, C = the rest of Kenya, D = the far northern and eastern counties |
| `sizes` | Bag sizes and how each is priced compared with the 250 g bag |
| `grinds` | The grind choices |
| `newsletterEndpoint` | The web address of a mailing service. Leave it empty (`""`) to keep the email fallback |

The look of the site is set at the top of the styles, under
"1. DESIGN TOKENS": colours, fonts, spacing, corner sizes and animation speeds.
Comments next to each value say what it does.

## Security notes

- The script in the page is the only script the browser is allowed to run. The
  permission is a fingerprint of that script, written in `vercel.json` under
  `Content-Security-Policy`. If you change any JavaScript in `index.html`, run
  `python update-csp-hash.py` in this folder and commit the result. Changing
  the QUICK SETTINGS block does not affect the fingerprint.
- If you set `newsletterEndpoint`, add its address to the `connect-src` part of
  the same `Content-Security-Policy` line in `vercel.json`, for example
  `connect-src 'self' https://forms.example.com`.
- Nothing in the page is a secret. Never put passwords, API keys or payment
  keys in it.
- The site stores only the cart, the chosen discount code and two display
  preferences in the visitor's browser. "Reset saved data" in the footer
  removes them.
- `500.html` is not included because a static host has no way to run your page
  for a server error.

## Page weight

The finished page is about **1384 KB** in one file: 10 photos (634 KB) and the fonts are inside it, so there are no extra requests after the page itself.
The page script is about 103 KB and the styles about 673 KB.

## Credit

This site is a design and engineering demo built to the Dw33pY Web OS standard.
The footer links to [Dw33pY](https://dw33py.netlify.app).
