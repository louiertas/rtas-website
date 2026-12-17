import re
#!/usr/bin/env python3
"""Builds rtas.ph from src/site.html.

Every route gets its own folder with an index.html that carries its own
<title>, meta description, canonical URL, Open Graph tags and structured data,
and shows the right section even before JavaScript runs.
Run from the repository root:  python3 tools/build.py
"""
import json, os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://rtas.ph'
TODAY = datetime.date.today().isoformat()
FB = 'https://www.facebook.com/profile.php?id=61588423855900'

src = open(os.path.join(ROOT, 'src', 'site.html'), encoding='utf-8').read()

# services from the S array in the page script
SVC = re.findall(r"\{id:'([a-z0-9-]+)',ic:'[^']*',t:'([^']*)',s:'([^']*)'", src)

PAGES = {
    '/': ('home', 'Small Business Accountant in Cavite and Online | RTAS',
          'BIR registration, tax filing, bookkeeping and audit for small businesses and freelancers in General Trias, Cavite, Metro Manila and Luzon. Free 30-minute consultation with a CPA.'),
    '/services/': ('services', 'Accounting, Tax and BIR Compliance Services | RTAS',
                   'BIR tax filing, bookkeeping, financial statements, audit, business registration and advisory for small businesses and corporations in Cavite, Metro Manila, Luzon and online.'),
    '/about/': ('about', 'About RTAS | Louie Martin H. Robledo, CPA, 15+ Years',
                'Founded by Louie Martin H. Robledo, CPA, with 15+ years at SGV & Co. (EY), Deloitte Qatar, Isla Lipana & Co. (PwC) and US CPA firms, across 24 industries.'),
    '/payroll-calculator/': ('payroll', 'Payroll Calculator Philippines 2026: SSS, PhilHealth, Pag-IBIG & Tax | RTAS',
                             'Free 2026 payroll and salary calculator for the Philippines. Take-home pay, SSS, PhilHealth, Pag-IBIG and BIR withholding tax, overtime, holiday pay, 13th month, minimum wage and kasambahay, plus employer cost and payslip.'),
    '/tax-calculator/': ('calculator', '8% vs Graduated Income Tax Calculator (Philippines) | RTAS',
                         'Free calculator for freelancers, professionals and sole proprietors: compare the 8% income tax option against graduated rates with OSD or itemized deductions.'),
    '/tax-calendar/': ('tax-calendar', 'BIR Tax Calendar 2027: Filing Deadlines | RTAS',
                       'BIR, SEC, LGU, SSS, PhilHealth and Pag-IBIG deadlines from December 2026 to December 2027, adjusted for weekends and holidays.'),
    '/get-a-quote/': ('quote', 'Get a Fee Quote for Accounting and Tax Services | RTAS',
                      'Upload your COR and get an estimated fee range for BIR tax filing, bookkeeping, payroll, financial statements and registration in about a minute.'),
    '/compliance-check/': ('compliance-check', 'BIR Penalty Calculator and Free Compliance Check | RTAS',
                           'Upload your COR to see your BIR filing deadlines and estimate surcharge, interest and compromise penalties for late returns, including EOPT rates for micro and small taxpayers.'),
    '/registration-guide/': ('guide-registration', 'How to Register a Small Business: DTI, LGU and BIR (2026 Guide)',
                             'Step-by-step guide for freelancers, sole proprietors and online sellers: DTI business name, barangay and mayor\'s permit, BIR ORUS registration, invoices and books. English and Taglish.'),
    '/bmbe-guide/': ('guide-bmbe', 'BMBE Registration Guide: Income Tax Exemption for Micro Businesses (2026)',
                     'What a Barangay Micro Business Enterprise is, who qualifies under the ₱3 million asset cap, how to apply online for free, the BIR update, what stays taxable, and BMBE vs the 8% option. English and Taglish.'),
    '/va-registration-guide/': ('guide-va', 'VA and Freelancer BIR Registration Guide (2026) with Free Checklist',
                                'Free step-by-step BIR registration guide for Filipino VAs and freelancers, with an interactive checklist: TIN check, ORUS email, RDO transfer, 8% or graduated, foreign-client invoices and back taxes. English and Taglish.'),
    '/free-consultation/': ('free-consultation', 'Free 30-Minute Consultation with a CPA | RTAS',
                            'Book a free 30-minute online consultation with a CPA about business registration, BIR filings, penalties, bookkeeping, and 8% or graduated tax rates.'),
    '/contact/': ('contact', 'Contact RTAS | Accountant in General Trias, Cavite',
                  'Email, call or message Robledo Tax and Accounting Services in General Trias, Cavite. Serving Cavite, Metro Manila and Luzon, and clients online nationwide.'),
    '/privacy/': ('privacy', 'Privacy Notice | RTAS', 'How Robledo Tax and Accounting Services collects, uses and protects your personal data under the Data Privacy Act of 2012.'),
    '/subscribed/': ('subscribed', "You're subscribed | RTAS", 'Thank you for subscribing to What\'s New from RTAS.'),
    '/subscribe-error/': ('subscribe-error', 'Subscription link | RTAS', 'The subscription link did not work.'),
}
for sid, t, s in SVC:
    PAGES[f'/services/{sid}/'] = ('service', f'{html.unescape(t)} | RTAS Cavite and Online', html.unescape(s) + ' Free 30-minute consultation.')
NOINDEX = {'/subscribed/', '/subscribe-error/', '/404/'}
PAGES['/404/'] = ('notfound', 'Page not found | RTAS', 'The page you are looking for could not be found.')

ORG = {
    '@context': 'https://schema.org', '@type': 'AccountingService', '@id': SITE + '/#business',
    'name': 'Robledo Tax and Accounting Services', 'alternateName': 'RTAS', 'url': SITE + '/',
    'image': SITE + '/og-image.png', 'logo': SITE + '/apple-touch-icon.png',
    'description': 'Accounting, BIR tax filing, bookkeeping, business registration and audit for small businesses, freelancers and corporations. Free 30-minute consultation with a CPA.',
    'telephone': '+63 995 418 5506', 'email': 'louie@rtas.ph',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'General Trias', 'addressRegion': 'Cavite', 'addressCountry': 'PH'},
    'areaServed': [{'@type': 'City', 'name': 'General Trias'}, {'@type': 'AdministrativeArea', 'name': 'Cavite'},
                   {'@type': 'AdministrativeArea', 'name': 'Metro Manila'}, {'@type': 'AdministrativeArea', 'name': 'Luzon'},
                   {'@type': 'Country', 'name': 'Philippines'}],
    'founder': {'@type': 'Person', 'name': 'Louie Martin H. Robledo', 'jobTitle': 'Certified Public Accountant',
                'memberOf': {'@type': 'Organization', 'name': 'Philippine Institute of Certified Public Accountants'},
                'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Polytechnic University of the Philippines'}},
    'sameAs': [FB],
    'knowsAbout': ['BIR tax filing', 'BIR registration', 'Bookkeeping', 'Books of accounts', 'Financial statements', 'Audit',
                   'Percentage tax', 'Value-added tax', 'Withholding tax', '8% income tax option', 'EOPT Act', 'SEC compliance'],
    'makesOffer': [{'@type': 'Offer', 'name': 'Free 30-minute consultation', 'price': '0', 'priceCurrency': 'PHP'}] +
                  [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': html.unescape(t), 'url': f'{SITE}/services/{sid}/'}} for sid, t, s in SVC],
}

def head(path, title, desc):
    url = SITE + path
    out = [f'<title>{html.escape(title)}</title>',
           f'<meta name="description" content="{html.escape(desc)}">',
           f'<link rel="canonical" href="{url}">' if path != '/404/' else '',
           '<meta name="robots" content="noindex">' if path in NOINDEX else '',
           '<meta name="theme-color" content="#272a33">',
           '<link rel="icon" type="image/png" sizes="64x64" href="/favicon.png">',
           '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
           '<meta property="og:type" content="website">',
           '<meta property="og:site_name" content="Robledo Tax and Accounting Services">',
           '<meta property="og:locale" content="en_PH">',
           f'<meta property="og:title" content="{html.escape(title)}">',
           f'<meta property="og:description" content="{html.escape(desc)}">',
           f'<meta property="og:url" content="{url}">',
           f'<meta property="og:image" content="{SITE}/og-image.png">',
           '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
           '<meta name="twitter:card" content="summary_large_image">']
    ld = [ORG]
    if path not in ('/', '/404/') and path not in NOINDEX:
        crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}]
        if path.startswith('/services/') and path != '/services/':
            crumbs.append({'@type': 'ListItem', 'position': 2, 'name': 'Services', 'item': SITE + '/services/'})
        crumbs.append({'@type': 'ListItem', 'position': len(crumbs) + 1, 'name': title.split(' | ')[0], 'item': url})
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs})
    if path in ('/registration-guide/', '/bmbe-guide/', '/va-registration-guide/'):
        ld.append({'@context': 'https://schema.org', '@type': 'Article', 'headline': {'/registration-guide/': 'How to register your business: DTI, LGU and BIR', '/bmbe-guide/': 'BMBE: what it is and how to apply'}.get(path, 'How to register with the BIR as a virtual assistant or freelancer'),
                   'inLanguage': ['en', 'fil'], 'datePublished': {'/registration-guide/': '2026-12-06', '/bmbe-guide/': '2026-12-10'}.get(path, '2026-12-17'), 'dateModified': TODAY,
                   'author': {'@type': 'Person', 'name': 'Louie Martin H. Robledo, CPA'}, 'publisher': {'@id': SITE + '/#business'},
                   'mainEntityOfPage': url, 'image': SITE + '/og-image.png'})
    if path in ('/tax-calculator/', '/payroll-calculator/', '/compliance-check/', '/get-a-quote/'):
        ld.append({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': title.split(' | ')[0], 'url': url,
                   'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any',
                   'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'PHP'}, 'provider': {'@id': SITE + '/#business'}})
    if path == '/payroll-calculator/':
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': json.loads(PAYROLL_FAQ)})
    if path == '/va-registration-guide/':
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': json.loads(VA_FAQ)})
    out += [f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld]
    return '\n'.join(o for o in out if o)

PAYROLL_FAQ = open(os.path.join(ROOT, 'tools', 'payroll-faq.json'), encoding='utf-8').read()
VA_FAQ = open(os.path.join(ROOT, 'tools', 'va-faq.json'), encoding='utf-8').read()
meta_js = json.dumps({p: {'t': v[1], 'd': v[2]} for p, v in PAGES.items()}, ensure_ascii=False)
base = src.replace('/*META*/{}', meta_js)

def build(path):
    name, title, desc = PAGES[path]
    page = base.replace('<!--HEAD-->', head(path, title, desc))
    page = re.sub(rf'<section data-page="{name}"( class="([^"]*)")?', lambda m: f'<section data-page="{name}" class="{((m.group(2) or "") + " show").strip()}"', page, count=1)
    return page

written = []
for path in PAGES:
    out = os.path.join(ROOT, '404.html') if path == '/404/' else os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(build(path))
    written.append(out)

urls = [p for p in PAGES if p not in NOINDEX]
prio = lambda p: '1.0' if p == '/' else '0.9' if p in ('/free-consultation/', '/compliance-check/', '/registration-guide/', '/bmbe-guide/', '/va-registration-guide/', '/payroll-calculator/', '/get-a-quote/') else '0.7'
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{prio(p)}</priority></url>\n' for p in urls) + '</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n')
print(f'built {len(written)} pages, sitemap with {len(urls)} URLs')
