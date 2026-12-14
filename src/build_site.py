#!/usr/bin/env python3
"""Builds the scrolling web version of the CoE-DMAI progress report (site/index.html)."""
import json, os
W = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(W)
CURVES = json.load(open(os.path.join(ROOT, 'curves.json')))
BASE = {'coe': (706, 556), 'iip': (706, 556), 'upvibes': (706, 556), 'zindagi': (678, 541), 'ladlee': (678, 541), 'south': (678, 541), 'zindagi30': (1730, 1480)}

def spark(key):
    pts = CURVES[key]; base, top = BASE[key]
    x0, x1 = pts[0][0], pts[-1][0]
    P = [((x - x0) / (x1 - x0) * 300, 60 - (base - y) / (base - top) * 56 - 2) for x, y in pts[::2]]
    line = ' '.join(f'{x:.1f},{y:.1f}' for x, y in P)
    return (f'<svg class="spark" viewBox="0 0 300 60" preserveAspectRatio="none"><polygon class="area" points="0,60 {line} 300,60"/>'
            f'<polyline class="ln" pathLength="1" points="{line}" vector-effect="non-scaling-stroke"/></svg>')

ICON = {
 'cal': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 'users': '<circle cx="9" cy="7" r="4"/><path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2M16 3.13a4 4 0 0 1 0 7.75M21 21v-2a4 4 0 0 0-3-3.85"/>',
 'hand': '<path d="M20 12l-8 8-8-8a5 5 0 0 1 8-6 5 5 0 0 1 8 6z"/>',
 'rupee': '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3a5 5 0 0 0 0-10"/>',
 'phone': '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
 'grad': '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 'bulb': '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
 'brief': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>',
 'spark': '<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/>',
 'mic': '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
 'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 'award': '<circle cx="12" cy="8" r="6"/><path d="M15.5 13.5L17 22l-5-3-5 3 1.5-8.5"/>',
 'cpu': '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4"/>',
 'school': '<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
}
def ic(n): return f'<span class="ic"><svg viewBox="0 0 24 24">{ICON[n]}</svg></span>'
def img(n, alt='', cls='', lazy=True): return f'<img src="img/{n}.jpg" alt="{alt}"{" loading=lazy" if lazy else ""} class="{cls}">'
def inr(n):
    s = str(n); h, t = s[:-3], s[-3:]
    while len(h) > 2: t = h[-2:] + ',' + t; h = h[:-2]
    return (h + ',' + t) if h else t
def num(v):
    """Counter markup: animates digits in v, keeps prefix/suffix."""
    return f'<span class="cnt" data-v="{v}">{v}</span>'
SECN = [0]
def words(t):
    return ' '.join(f'<span class="w"><span>{w}</span></span>' for w in t.split())
def sec(id_, label, title, sub, body, cls=''):
    SECN[0] += 1
    n = f'{SECN[0]:02d}'
    s = f'<p class="sub rv">{sub}</p>' if sub else ''
    a, _, b = title.partition('|')
    h = words(a) + (f' <em>{words(b)}</em>' if b else '')
    return (f'<section id="{id_}" class="band {cls}"><span class="idx" aria-hidden="true">{n}</span><div class="wrap">'
            f'<p class="lbl rv"><b>{n}</b><i></i>{label}</p><h2 class="sh" aria-label="{a.strip()} {b.strip()}">{h}</h2>{s}{body}</div></section>')

H = []
add = H.append

# ------------------------------------------------------------ HERO (full-bleed, cinematic)
slides = [('inf3_hall', 'Influencia 3.0 · 17 Nov 2026'), ('creatorx', 'Creator X launch'), ('adsprint', 'APEX Ad Sprint · 24-hour hackathon'),
          ('cm_hero', 'Creator Marathon · 692 reels'), ('aiaction', 'AI in Action · 100+ students')]
hsl = ''.join(f'<figure class="hsl{" on" if i == 0 else ""}" data-cap="{c}">{img(n, "", lazy=False)}</figure>' for i, (n, c) in enumerate(slides))
hero_stats = [('150M+', 'Combined reach'), ('₹5.18L', 'Earned through projects &amp; consultancy'), ('5,000+', 'Hours of training delivered'), ('905', 'Posts on student pages'),
              ('160', 'MoUs signed with creators'), ('11', 'Major national &amp; international projects delivered'), ('7+', 'Digital products built in-house')]
firsts = ['<b>World’s first</b> Creator Marathon: 692 reels in 120 hours', '<b>India’s first</b> Influencer Incubation Program', '<b>Only at CU:</b> India’s first university influencer certification',
          '<b>Trending</b> on Google and Meta AI, with zero paid media', '<b>Biggest</b> creator gathering in the country: 200+ creators',
          '<b>First in India:</b> a joint certification with Schbang', '<b>₹5.18L</b> earned through projects and consultancy', '<b>7+</b> digital products built in-house',
          '<b>1.5M+</b> views a month on 7 student pages', '<b>Coming soon:</b> books by the CoE']
rot = ['Real Events.', 'Real Clients.', 'Real Creators.', 'Real Students.', 'Real Impact.']
add(f'''<header class="hero" id="top">
<div class="hbg" aria-hidden="true">{hsl}<i class="shade"></i><i class="beam b1"></i><i class="beam b2"></i></div>
<div class="htop"><div class="hlogos"><img src="img/coe.png" alt="Centre of Excellence in Digital Marketing and AI"><span></span><img src="img/cu_logo_dark.png" alt="Chandigarh University"></div>
<p class="hcount"><b id="hn">01</b> / {len(slides):02d}<i><em id="hbar"></em></i><span id="hcap">{slides[0][1]}</span></p></div>
<div class="wrap hin">
<p class="prt"><span>Progress Report 2026</span><i></i><span>Roadmap 2027</span></p>
<h1><span class="h1a">India’s First</span>
<span class="h1c">Centre of Excellence in Digital&nbsp;Marketing&nbsp;&amp;&nbsp;AI</span></h1>
<p class="h1b">Built On <span class="rot" aria-hidden="true">{''.join(f'<span{" class=on" if i == 0 else ""}>{w}</span>' for i, w in enumerate(rot))}</span><span class="sr">Real events, clients, creators and students.</span></p>
<div class="hbtn"><a class="btn red" href="#gate">Open the achievements <span>↓</span></a><a class="btn ghost" href="#goals">See the 2027 roadmap <span>→</span></a></div>
<dl class="hstats">{''.join(f'<div><dd>{num(a)}</dd><dt>{b}</dt></div>' for a, b in hero_stats)}</dl>
</div>
<div class="tick" aria-label="Firsts and highlights"><div class="tk">{''.join(f'<span>{x}</span>' for x in firsts * 2)}</div></div>
<p class="khint" aria-hidden="true">Presenting? <kbd>↑</kbd><kbd>↓</kbd> sections</p>
<a class="cue" href="#gate" aria-label="Scroll to the first section"><i></i></a>
</header>''')


# ------------------------------------------------------------ PDF DECK SLIDES (after cover + gate, the site mirrors the PDF)
import re as _re
DK = '/mnt/project-files/coe-plan/progress-report/src/'
_dh = open(DK + 'deck.html').read()
_body = _dh.split('<body>', 1)[1].rsplit('</body>', 1)[0]
SLIDES = ['<section class="s' + x for x in _body.split('<section class="s')[1:]]
KEY = [('Three Parts', 'story', 'Overview', 0), ('Four Pillars', 'pillars', 'Who we are', 1), ('Community Building', 'delivered', 'Delivered', 1), ('What the CoE Has Delivered', 'timeline', 'Timeline', 1),
       ('APEX Ad Sprint', 'adsprint', 'Ad Sprint', 0), ('Globally Acclaimed', 'masterclasses', 'Masterclasses', 0), ('Influencia 2.0', 'inf2', 'Influencia 2.0', 0),
       ('Two Programmes', 'iip', 'Programmes', 1), ('World’s First Creator Marathon', 'cmtrend', 'Creator Marathon', 1), ('Five Real Brands', 'cmdays', 'Marathon days', 0),
       ('Influencia 3.0', 'events', 'Influencia 3.0', 1), ('What the Creators Said', 'voices', 'Creator voices', 0), ('Creator X:', 'creatorx', 'Creator X', 1),
       ('World Influencer Day', 'wid', 'World Influencer Day', 0), ('Real Clients', 'clients', 'Clients', 1), ('Nine Clients', 'roster', 'Client roster', 0),
       ('Seven Student Pages', 'pages', 'Student pages', 1), ('CoE × Schbang', 'schbang', 'Schbang', 1), ('IIP × Ripplr', 'ripplr', 'IIP × Ripplr', 0),
       ('Our Own AI Products', 'built', 'Products', 1), ('How Our Industry', 'office', 'Industry office', 0), ('National and International Leaders', 'board', 'Advisory Board', 1),
       ('22 Members', 'associations', 'Associations', 0), ('A Council', 'council', 'Council', 1), ('From a Signed Paper', 'mous', 'MoUs', 1), ('What Every MoU', 'activities', 'MoU activities', 0),
       ('Every Partner Matched', 'moumap', 'MoU map', 0), ('Students Go Where', 'visits', 'Visits', 0), ('Partner Problems', 'casebook', 'Casebook', 0),
       ('Every Partner, Creator', 'magazine', 'Magazine', 1), ('Students Deliver', 'people', 'People', 0), ('A Year of Firsts', 'calendar', '2027 events', 1),
       ('What Each Side', 'sides', 'What each side gets', 0), ('What We Will Deliver', 'march', 'By March', 1)]
DECK = []  # (id, label, in_nav, html)
for n, sl in enumerate(SLIDES[1:-1], start=2):
    m = _re.search(r'<h1[^>]*>(.*?)</h1>', sl, _re.S)
    t = _re.sub('<[^>]+>', '', m.group(1)).strip() if m else ''
    hit = next(((i, l, nv) for k, i, l, nv in KEY if t.startswith(k)), None)
    if hit: sid, lab, nv = hit
    elif t == 'Creator X': sid, lab, nv = 'cxlaunch', 'Creator X launch', 0
    elif not t: sid, lab, nv = 'goals', '2027', 1
    else: sid, lab, nv = f'p{n:02d}', t, 0
    sl = sl.replace('src="assets/', 'src="deck/assets/').replace('src="ph/', 'src="deck/ph/').replace('src="av/', 'src="deck/av/')
    DECK.append((sid, lab, nv, t or lab, sl))
assert len({d[0] for d in DECK}) == len(DECK), [d[0] for d in DECK]

# ------------------------------------------------------------ NAV
navs = [('gate', 'At a glance')] + [(i, l) for i, l, nv, t, h in DECK if nv]
add(f'''<nav class="nav" id="nav" aria-label="Sections menu"><div class="navin"><a href="#top" class="nl"><img src="img/coe_d.png" alt="CoE"></a>
<div class="links scroll">{''.join(f'<a href="#{a}">{b}</a>' for a, b in navs)}</div><button class="presbtn" id="presbtn" type="button" title="Full screen (F)">Present</button><img src="img/cu_real.png" alt="Chandigarh University" class="cu"></div><div class="prog" id="prog"></div></nav>''')


# ------------------------------------------------------------ GATE: doors open on scroll to reveal achievements
gt = [('inf3_hall', 'Events', 'Influencia 3.0: the biggest creator gathering in the country', [('200+', 'creators'), ('148M+', 'combined reach')], '#events'),
      ('cm_hero', 'Creator Marathon', 'The world’s first Creator Marathon: 5 brands in 5 days', [('692', 'reels in 120 hours'), ('2.14M', 'views, zero paid media')], '#cmtrend'),
      ('cm_shopsy', 'IIP', 'India’s first university-run influencer incubation program', [('500+', 'IIP registrations'), ('1st', 'CU influencer certification')], '#iip'),
      ('creatorx', 'Creator X', 'Creator X: a 12-week, credit-bearing influencer certification', [('45', 'hours of learning'), ('3', 'academic credits')], '#creatorx'),
      ('CLIENTS', 'Projects &amp; consultancy', 'Major national and international projects, from startups to Swiggy', [('11', 'major national &amp; international projects delivered'), ('₹5.18L', 'from projects &amp; consultancy')], '#clients'),
      ('p_ripplr', 'Digital products', '7+ AI-incorporated digital products, built in-house and monetisable as SaaS', [('7+', 'AI-incorporated digital products'), ('250+', 'verified creators on Ripplr')], '#built'),
      ('masterclass', 'Training', 'Globally acclaimed experts, teaching on our campus', [('5,000+', 'hours of training'), ('900+', 'students trained')], '#masterclasses'),
      ('PAGES', 'Digital reach', 'Seven student pages that put CU in every feed', [('1.5M+', 'views every month'), ('10,000+', 'followers')], '#pages'),
      ('felicitated', 'Partnerships', 'The most creator MoUs signed by any university in the world', [('160+', 'creator MoUs'), ('1st', 'joint certification with Schbang')], '#schbang'),
      ('BOARD', 'Advisory board', 'National and international leaders who set our direction', [('22', 'board members'), ('7', 'international members')], '#board')]
gband = [('11', 'major national &amp; international projects delivered'), ('150M+', 'combined reach'), ('2.14M', 'Creator Marathon views'), ('629', '#ChandigarhUniversity mentions'), ('₹0', 'paid to 200+ creators at Influencia 3.0'), ('80+', 'MBA – AI for Business admissions')]
dl_st = [('150M+', 'combined reach'), ('11', 'national &amp; international projects'), ('160', 'creator MoUs')]
dr_st = [('₹5.18L', 'projects &amp; consultancy'), ('7+', 'digital products'), ('2.14M', 'reel views')]
dl_f = ['World’s first Creator Marathon', 'India’s first IIP']
dr_f = ['Biggest creator gathering in India', 'India’s first joint certification with Schbang']
def gvis(k):
    if k == 'COE': return '<div class="gv red"><img src="img/coe_d.png" alt="" style="position:absolute;left:50%;top:30%;width:50%;height:auto;transform:translate(-50%,-50%);filter:brightness(0) invert(1)"></div>'
    if k == 'GRAD': return '<div class="gv red"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="position:absolute;left:50%;top:30%;transform:translate(-50%,-50%)"><path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg></div>'
    if k == 'CLIENTS':
        return '<div class="gv red"><div class="glg">' + ''.join(f'<img src="img/{p}" alt="">' for p in ['millipixel.png', 'skilllab.png', 'yellowstone.png', 'b_swiggy.png']) + '</div></div>'
    if k == 'BOARD':
        return '<div class="gv red"><div class="gav">' + ''.join(f'<img src="img/{a}.jpg" alt="">' for a in ['adv_shweta', 'adv_harjeet', 'adv_harpreet', 'adv_freddy', 'adv2_sindhu', 'adv2_djpatil', 'adv2_jules', 'adv2_angelica']) + '</div></div>'
    if k == 'PAGES':
        return '<div class="gv red"><div class="gav">' + ''.join(f'<img src="img/av_{a}.png" alt="">' for a in ['coe', 'zindagi', 'ladlee', 'litti', 'iip', 'upvibes', 'south']) + '</div></div>'
    return f'<div class="gv">{img(k)}</div>'
GD = ['17 Nov 2026. 200+ creators with 148M+ combined reach took the Creators’ Sankalp, 135 signed MoUs, and Creator X was launched on stage. No influencer was paid to attend.',
      '8–12 Sep 2026. BBLUNT, Shopsy, upGrad, Aqualogica and Charmacy Milano: one brand a day, 24 hours per brief, and 2.14M views with zero paid media.',
      'Launched 20 May 2026. Students learn scripting, shooting, growth and brand deals, and IIP creators promote CU events and admissions on their own pages.',
      'Launched on stage at Influencia 3.0. 12 weeks, 45 hours and 3 credits take a learner from a first post to a paid, compliant brand partnership. First batch in January 2027.',
      '10 engagements for 9 clients, including Millipixel, SkillLab, YellowStone, Swiggy and a Dubai-based company. Each project also becomes a live classroom case.',
      'Hallmark, Ripplr, Profile Lab, Niche Finder, SEO Terminal, Xperiia Pulse and the Creator Marathon platform, all designed and built at the CoE.',
      'Masterclasses by globally acclaimed experts, plus workshops and live projects: 5,000+ hours of training for 900+ students.',
      'Seven campus pages run by the CoE team, including zindagiatcu, carry every event and campaign to 1.5M+ views a month.',
      '160+ creator MoUs signed in 2026, and a co-branded certification with Schbang arriving in 2027, a first for India.',
      '22 members from India, the USA, Europe and Africa, from companies such as Adobe, SAS, JPMorgan Chase and the Future of Privacy Forum. Quarterly meetings from March 2027.']
gtiles = ''.join(f'<a class="gt" href="{h}" style="--d:{i}">{gvis(v)}<div class="gtx"><span class="gk">{k}</span><h3>{t}</h3><div class="gn">' + ''.join(f'<div><b>{num(a)}</b><small>{b}</small></div>' for a, b in st) + f'</div><p class="gd">{GD[i]}<span>View full section →</span></p></div></a>' for i, (v, k, t, st, h) in enumerate(gt))
G18 = [('COE', '21 Feb', 'CoE Launch', [('1st', 'CoE in DM &amp; AI in India')], '#story', 'The Centre of Excellence in Digital Marketing &amp; AI opened at Chandigarh University.'),
       ('adsprint', '21–22 Feb', 'APEX Ad Sprint', [('24 hrs', 'AI marketing hackathon'), ('₹1 Cr', 'worth of certifications')], '#adsprint', 'Students ran real campaigns in an AI-powered simulation.'),
       ('masterclass', '28 Mar', 'Content Masterclass', [('80+', 'students trained')], '#masterclasses', 'A content masterclass by a globally acclaimed expert.'),
       ('aiaction', '15 Apr', 'AI in Action', [('100+', 'students trained')], '#masterclasses', 'From autonomous design to real-world deployment.'),
       ('inf2', '17 Apr', 'Influencia 2.0', [('25+', 'creators'), ('25', 'MoUs signed')], '#inf2', 'A zero-cost event honouring influencers. No influencer was paid.'),
       ('cm_shopsy', '20 May', 'IIP Launch', [('500+', 'registrations')], '#iip', 'India’s first university-run influencer incubation programme.'),
       ('GRAD', 'Jul', 'MBA – AI for Business', [('80+', 'admissions')], '#iip', 'A new MBA programme in AI for Business.'),
       ('cm1', '8–12 Sep', 'Creator Marathon', [('692', 'reels in 120 hours'), ('2.14M', 'views')], '#cmtrend', 'The world’s first Creator Marathon: 5 brands in 5 days.'),
       ('inf3_hall', '17 Nov', 'Influencia 3.0', [('200+', 'creators'), ('135', 'MoUs signed')], '#events', 'The biggest creator gathering in the country.'),
       ('creatorx', '17 Nov', 'Creator X', [('12', 'weeks'), ('3', 'academic credits')], '#creatorx', 'India’s first university influencer certification. First batch in January 2027.'),
       ('wid', '2 Dec', 'World Influencer Day', [('24', 'creators'), ('2.5M+', 'combined reach')], '#wid', 'A zero-cost event. No influencer was paid.'),
       ('PAGES', 'Nov – Dec', 'Student pages', [('1.5M+', 'views a month'), ('905', 'posts')], '#pages', 'Seven campus pages run by the CoE team.'),
       ('p_ripplr', 'Digital products', 'Monetisable SaaS products', [('7+', 'AI-incorporated digital products'), ('250+', 'creators on Ripplr')], '#built', 'Monetisable SaaS products, designed and built at the CoE.'),
       ('CLIENTS', 'Projects &amp; consultancy', 'Major projects delivered', [('11', 'national &amp; international projects'), ('₹5.18L', 'earned')], '#clients', '9 clients, from startups to Swiggy, in India and abroad.'),
       ('masterclass', 'Training', 'Expert-led training', [('5,000+', 'hours of training'), ('900+', 'students')], '#masterclasses', 'Masterclasses, workshops and live projects.'),
       ('felicitated', 'Partnerships', 'Creator network', [('160+', 'creator MoUs'), ('1st', 'joint certification with Schbang')], '#schbang', 'Signed across our flagship events.'),
       ('inf3_crowd', 'Reach', 'Combined reach', [('150M+', 'audience reached'), ('629', 'campus hashtag mentions')], '#delivered', 'Across our flagship events.'),
       ('BOARD', 'Advisory board', 'Board of Advisory', [('22', 'members'), ('7', 'international')], '#board', 'Leaders from India, the USA, Europe and Africa.')]
gtiles = ''.join(f'<a class="gt" href="{h}" style="--d:{i * .45:.2f}">{gvis(v)}<div class="gtx"><span class="gk">{k}</span><h3>{t}</h3><div class="gn">' + ''.join(f'<div><b>{num(a)}</b><small>{b}</small></div>' for a, b in st) + f'</div><p class="gd">{d}<span>View full section →</span></p></div></a>' for i, (v, k, t, st, h, d) in enumerate(G18))
dst = lambda xs: '<div class="dst">' + ''.join(f'<div><b>{num(a)}</b><small>{b}</small></div>' for a, b in xs) + '</div>'
dfs = lambda xs: '<ul class="dfs">' + ''.join(f'<li>★ {x}</li>' for x in xs) + '</ul>'

# ------------------------------------------------------------ GATE TILES v2: timeline-style blocks
TT = [('Feb – May', [
        ('21 Feb', 'CoE Launch', 'India’s first CoE in DM &amp; AI', 'COE', '#story'),
        ('21–22 Feb', 'APEX Ad Sprint', '24-hour AI hackathon', 'adsprint', '#adsprint'),
        ('28 Mar', 'Content Masterclass', '80+ students trained', 'masterclass', '#masterclasses'),
        ('15 Apr', 'AI in Action', '100+ students trained', 'aiaction', '#masterclasses'),
        ('17 Apr', 'Influencia 2.0', '25+ creators · 25 MoUs', 'inf2', '#inf2'),
        ('20 May', 'IIP Launch', '500+ registrations', 'cm_shopsy', '#iip')]),
      ('Jul – Dec', [
        ('Jul', 'MBA – AI for Business', '80+ admissions', 'GRAD', '#iip'),
        ('8–12 Sep', 'Creator Marathon', '692 reels · 2.14M views', 'cm1', '#cmtrend'),
        ('17 Nov', 'Influencia 3.0', '200+ creators · 135 MoUs', 'inf3_hall', '#events'),
        ('17 Nov', 'Creator X', 'Creator Lab + certification', 'creatorx', '#creatorx'),
        ('2 Dec', 'World Influencer Day', '2.5M+ combined reach', 'wid', '#wid'),
        ('Nov – Dec', 'Student pages', '1.5M+ views a month', 'PAGES', '#pages')]),
      ]
TS = [('cpu', '7+', 'AI-incorporated digital products', 'Monetisable SaaS products, built in-house', '#built'),
      ('globe', '11', 'major national &amp; international projects delivered', '₹5.18L earned · 9 clients', '#clients'),
      ('grad', '5,000+', 'hours of training', '900+ students trained or engaged', '#masterclasses'),
      ('hand', '160+', 'creator MoUs', 'Signed across our flagship events', '#events'),
      ('phone', '150M+', 'combined audience reach', 'Across our flagship events', '#delivered'),
      ('award', '22', 'Advisory Board members', '7 international · India, USA, Europe, Africa', '#board')]
def ttv(k):
    if k == 'COE': return '<div class="ttv red"><img class="lg" src="img/coe_d.png" alt="" style="filter:brightness(0) invert(1)"></div>'
    if k == 'GRAD': return '<div class="ttv red"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg></div>'
    if k == 'CLIENTS': return '<div class="ttv red"><div class="ttl">' + ''.join(f'<img src="img/{p}" alt="">' for p in ['millipixel.png', 'skilllab.png', 'yellowstone.png', 'b_swiggy.png']) + '</div></div>'
    if k == 'PAGES': return '<div class="ttv red"><div class="tta">' + ''.join(f'<img src="img/av_{a}.png" alt="">' for a in ['coe', 'zindagi', 'ladlee', 'litti', 'iip', 'upvibes', 'south']) + '</div></div>'
    if k == 'BOARD': return '<div class="ttv red"><div class="tta">' + ''.join(f'<img src="img/{a}.jpg" alt="">' for a in ['adv_shweta', 'adv_harjeet', 'adv_harpreet', 'adv2_sindhu', 'adv2_djpatil', 'adv2_jules', 'adv2_angelica']) + '</div></div>'
    return f'<div class="ttv">{img(k)}</div>'
_i = 0; ttrows = ''
for lab, items in TT:
    ttrows += f'<div class="ttr"><div class="ttlab"><span>{lab}</span><i></i></div><div class="ttg">'
    for d, t, sub, v, h in items:
        ttrows += f'<a class="tt" href="{h}" style="--d:{_i * .35:.2f}">{ttv(v)}<span class="ttb">{d}</span><div class="ttx"><h3>{t}</h3><p>{sub}</p></div></a>'; _i += 1
    ttrows += '</div></div>'
ttrows += '<div class="ttr tsr"><div class="ttlab"><span>Built, earned and reached</span><i></i></div><div class="ttg">'
for k, n, l, sub, h in TS:
    ttrows += f'<a class="ts" href="{h}" style="--d:{_i * .35:.2f}"><span class="tsi"><svg viewBox="0 0 24 24">{ICON[k]}</svg></span><b class="tsn">{n}</b><span class="tsl">{l}</span><span class="tss">{sub}</span></a>'; _i += 1
ttrows += '</div></div>'

add(f"""<section class="gate" id="gate" aria-label="Achievements at a glance"><div class="gstick">
<div class="gbg" aria-hidden="true">{img("inf3_hall", "", "", False)}</div>
<div class="ginner"><p class="glbl">Centre of Excellence · February to December 2026</p><h2 class="gh">What the CoE <em>Has Delivered</em></h2>
<div class="gtiles g18">{gtiles}</div></div>
<div class="gdoor dl" aria-hidden="true"><div class="dpan"><i></i></div><span class="dshine"></span><div class="dtxt"><small>Centre of Excellence</small><b>Eight</b>{dst(dl_st)}{dfs(dl_f)}</div><span class="knob"></span></div>
<div class="gdoor dr" aria-hidden="true"><div class="dpan"><i></i></div><span class="dshine"></span><div class="dtxt"><small>Digital Marketing &amp; AI</small><b>months</b>{dst(dr_st)}{dfs(dr_f)}</div><span class="knob"></span></div>
<div class="gseal" aria-hidden="true"><div class="gsb"><img src="img/coe.png" alt=""></div><span>Scroll to open ↓</span></div>
</div></section>""")

# ------------------------------------------------------------ PARTS
parts = [('What we delivered', 'Eleven major projects delivered in eight months: flagship events, learning sessions and two new programmes.', '#delivered'),
         ('Proof of impact', 'Client work worth ₹5.18 lakh and a student-page network reaching 1.5M+ views a month.', '#clients'),
         ('What’s next in 2027', 'Schbang certifications, IIP × Ripplr, our AI products, the Board of Advisory and MoUs turned into live work.', '#goals')]
pillars = [('bulb', 'Research &amp; thought leadership', 'Original insight on digital marketing and AI.', 'RESEARCH'),
           ('brief', 'Projects &amp; consultancy', 'Real client work that doubles as live cases.', 'CLIENTS'),
           ('grad', 'Training &amp; capacity building', 'Future-ready skills for students and professionals.', 'aiaction'),
           ('spark', 'Experience &amp; innovation', 'Events and showcases where ideas come alive.', 'creatorx')]
def pvis(k):
    if k == 'RESEARCH':
        return '<div class="pv red">' + ''.join(f'<img src="img/mag{i}.jpg" alt="Influencia Digital issue {i}" class="cov c{i}">' for i in range(1, 5)) + '</div>'
    if k == 'CLIENTS':
        lg = ''.join(f'<span><img src="img/{p}" alt=""></span>' for p in ['millipixel.png', 'skilllab.png', 'yellowstone.png', 'b_swiggy.png'])
        return f'<div class="pv red cl"><div class="lg4">{lg}</div><b>₹5,18,000</b><small>9 clients · 10 engagements</small></div>'
    return f'<div class="pv">{img(k)}</div>'
GATE_END = len(H)
add(sec('pillars', 'CoE framework', 'Four pillars.|One closed loop.', 'Research shapes client work, client work becomes teaching, and teaching comes alive on stage. Then the loop starts again.',
        f'''<div class="g4 pill">{''.join(f'<article class="card rv" style="--d:{i}">{pvis(v)}<div class="pc">{ic(c)}<h3>{t}</h3><p>{d}</p></div></article>' for i, (c, t, d, v) in enumerate(pillars))}</div>
<div class="g3 parts">{''.join(f'<a class="part rv" style="--d:{i}" href="{h}"><span class="pn">Part {i+1}</span><h3>{t}</h3><p>{d}</p></a>' for i, (t, d, h) in enumerate(parts))}</div>'''))

# ------------------------------------------------------------ DELIVERED (dark)
reach = [('Influencia 3.0', 'combined reach', 148, '148M+'), ('World Influencer Day', 'combined reach', 2.5, '2.5M+'), ('Creator Marathon', 'reel views', 2.14, '2.14M'), ('Student pages', 'views a month', 1.5, '1.5M+')]
groups = [('Scale', [('11', 'major national &amp; international projects delivered'), ('900+', 'students trained or engaged'), ('5,000+', 'hours of training delivered'), ('500+', 'IIP registrations'), ('10,000+', 'followers across 7 student pages')]),
          ('Creators', [('160', 'MoUs signed with creators'), ('200+', 'creators on one stage at Influencia 3.0'), ('₹0', 'paid to creators at Influencia 3.0'), ('25+', 'creators at Influencia 2.0'), ('24', 'creators at World Influencer Day')]),
          ('Content', [('692', 'reels made in 120 hours'), ('2.14M', 'reel views, zero paid media'), ('1.5M+', 'views a month on 7 student pages'), ('905', 'posts on student pages'), ('629', '#ChandigarhUniversity mentions')]),
          ('Business', [('₹5.18L', 'earned through projects &amp; consultancy'), ('9', 'paying clients, India &amp; abroad'), ('7+', 'digital products built in-house'), ('250+', 'verified creators on Ripplr'), ('80+', 'MBA – AI for Business admissions')])]
fl = ['World’s first Creator Marathon', 'India’s first Influencer Incubation Program', 'India’s first university influencer certification', 'Biggest creator gathering in the country']
sb = ''.join(f'<div class="sbg rv" style="--d:{i}"><p class="sbk">{g}</p>' + ''.join(f'<div class="sbn"><b>{num(n)}</b><span>{l}</span></div>' for n, l in items) + '</div>' for i, (g, items) in enumerate(groups))
add(sec('delivered', 'Eight months in numbers', 'Community building.|Thought leadership. New knowledge creation.', 'From the February launch to December 2026: world firsts, India firsts and every planned project delivered.',
        f'''<div class="dgrid2"><div class="reach rv"><p class="lbl lt">Combined reach</p><div class="big">{num('150M+')}</div><p>audience reached by our flagship events</p>
{''.join(f'<div class="rrow"><div class="rt"><span>{a} · {b}</span><b>{v}</b></div><div class="bar"><i style="--w:{max(n/148*100, 3):.1f}%"></i></div></div>' for a, b, n, v in reach)}
<div class="rfl">{''.join(f'<span>★ {x}</span>' for x in fl)}</div></div>
<div class="sboard">{sb}</div></div>
<div class="strip">{''.join(f'<figure class="rv" style="--d:{i}">{img(p)}</figure>' for i, p in enumerate(['adsprint', 'cm_hero', 'paatil', 'creatorx', 'inf2']))}</div>''', 'dark'))

# ------------------------------------------------------------ TIMELINE
tl = [('21 Feb', 'CoE launch', 'India’s first CoE in DM &amp; AI', None), ('21–22 Feb', 'APEX Ad Sprint', 'India’s first 24-hour AI hackathon', 'adsprint'),
      ('28 Mar', 'Content Masterclass', 'Global expert · 80+ students', 'masterclass'), ('15 Apr', 'AI in Action', 'Global expert · 100+ students', 'aiaction'),
      ('17 Apr', 'Influencia 2.0', '25+ creators · 25 MoUs', 'inf2'), ('20 May', 'IIP launch', 'India’s first IIP · 500+ registrations', 'cm_shopsy'),
      ('Jul', 'MBA – AI for Business', '80+ admissions', 'GRAD'), ('8–12 Sep', 'Creator Marathon', 'The world’s first · 692 reels · 2.14M views', 'cm_hero'),
      ('17 Nov', 'Influencia 3.0', 'Biggest creator gathering in the country', 'inf3_hall'), ('17 Nov', 'Creator X', 'Creator Lab + certification', 'creatorx'),
      ('2 Dec', 'World Influencer Day', '2.5M+ combined reach', 'wid')]
def tthumb(p):
    if p is None: return '<div class="tth red"><img src="img/coe.png" alt="CoE logo" class="lgo"></div>'
    if p == 'GRAD': return f'<div class="tth red">{ic("grad")}</div>'
    return f'<div class="tth">{img(p)}</div>'
add(sec('timeline', 'February to December 2026', 'Eleven major projects.|All delivered.', '',
        f'<div class="tl" id="tl"><div class="tlline"><i id="tlfill"></i></div>' + ''.join(
            f'<div class="ti rv {"r" if i % 2 else "l"}"><span class="dot"></span><div class="tc">{tthumb(p)}<div><span class="td">{d}</span><h3>{t}</h3><p>{s}</p></div></div></div>' for i, (d, t, s, p) in enumerate(tl)) + '</div>'))

# ------------------------------------------------------------ EVENTS
def badge(t, lt=False): return f'<p class="first{" lt" if lt else ""}"><span>★</span>{t}</p>'
def oo(obj, out, lt=False): return f'<div class="oo{" lt" if lt else ""}"><div><small>Objective</small><p>{obj}</p></div><div><small>Outcome</small><p>{out}</p></div></div>'
def feat(label, title, sub, photo, stats, body, rev=False, cls='', bd='', id_=''):
    st = ''.join(f'<div><b>{num(a)}</b><span>{b}</span></div>' for a, b in stats)
    return f'''<div class="feat {"rev" if rev else ""} {cls}"{f' id="{id_}"' if id_ else ''}><figure class="fimg rv" data-par=".05">{img(photo, title)}</figure>
<div class="ftxt rv"><p class="lbl">{label}</p>{bd}<h3 class="h3b">{title}</h3><p class="fs">{sub}</p><div class="fst">{st}</div>{body}</div></div>'''
ul = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
ev = []
ev.append(feat('21–22 February 2026', 'APEX Ad Sprint: a 24-hour AI marketing hackathon', 'Held during AI Fest and InnovFest, on the day the CoE launched.', 'adsprint',
               [('₹1 Cr', 'worth of certifications'), ('₹3L', 'cash prizes')],
               ul(['Students built, ran and optimised real campaigns in an AI-powered simulation (SimBound).', 'Real problem statements from startups and industry partners.']) +
               oo('Let students run real ad campaigns with AI, under real time pressure, on day one of the CoE.', 'Student teams planned, launched and optimised live-style campaigns in 24 hours, judged on real results.') +
               '<p class="next"><b>Next:</b> AdSprint 2.0 returns in February 2027 on AdVerse, our own ad simulation platform.</p>', bd=badge('India’s first 24-hour agentic-AI marketing hackathon')))
sess = [('masterclass', '28 March 2026', 'Masterclass: Content Marketing', '80+', 'Ojasvi Barotia', 'BEXO Technologies, with creator Dhruv', 'Content strategy, storytelling and formats that win attention.',
         'Teach students how professional content is planned, written and shot.', 'Every student left with a content plan and formats they could post the same week.'),
        ('aiaction', '15 April 2026', 'AI in Action: Design to Deployment', '100+', 'Shayak Mazumder', 'Founder, Adya.ai', 'How AI agents are designed, built and taken to real-world deployment.',
         'Show students how AI products move from an idea to a live deployment.', 'Students mapped real AI use cases for marketing and business, guided by a founder who ships them.')]
ev.append(f'''<div class="mch rv" id="masterclasses">{badge('Two masterclasses by globally acclaimed experts')}<h3 class="h3b">Learning from the people who do it best</h3>
<div class="mcn"><div><b>{num('2')}</b><span>masterclasses</span></div><div><b>{num('180+')}</b><span>students trained</span></div><div><b>{num('2')}</b><span>industry leaders on campus</span></div></div></div>''')
ev.append('<div class="g2 sess">' + ''.join(f'<article class="card rv" style="--d:{i}"><div class="si">{img(p, t)}</div><div class="pc"><p class="lbl">{d}</p><h3>{t}</h3><p class="bign">{num(n)} <small>students trained</small></p><p class="exp"><small>Globally acclaimed expert</small><b>{w}</b><span>{w2}</span></p><p>{x}</p>{oo(o1, o2)}</div></article>' for i, (p, d, t, n, w, w2, x, o1, o2) in enumerate(sess)) + '</div>')
ev.append(feat('17 April 2026', 'Influencia 2.0: honouring influencers', 'Chief guest Mr. Anurag Dixit, Senior Editor and Anchor, News Nation. Featured: Munish Sahni, Sam Narula, Nischay Ralhan and Dr. Vegaas Singh.', 'inf2',
               [('25', 'MoUs signed with creators'), ('25+', 'creators participated')],
               ul(['Masterclass, award ceremony and panel discussion', 'MoU signing with self-built influencers', 'Influencer Arena with an AI Makeup Studio and AI Creator Zone']) +
               '<p class="zero"><b>₹0</b><span>Zero-cost event. Not a single influencer was paid to come.</span></p>' +
               oo('Bring self-built creators to campus and turn the relationship into signed partnerships.', '25 creators signed MoUs with the CoE, and the format grew into Influencia 3.0.'), rev=True, bd=badge('Zero-cost event · no influencer was paid to attend')))
progs = [('cm_shopsy', '20 May 2026', 'Influencer Incubation Program', '500+', 'registrations from students and faculty', ['Grows potential influencers: scripting, shooting, growth and brand deals.', 'IIP students promote CU events, admissions and campus life on Instagram and YouTube, creating content for the university every week.', 'Free Profile Lab audit scores any Instagram profile out of 100.', 'IIP talent ran two paid Swiggy campaigns.'],
          badge('India’s first Influencer Incubation Program') + badge('India’s first influencer certification by a university, only at Chandigarh University'),
          oo('Turn students into skilled, ethical creators who can earn from brand work.', '500+ registrations, a certified creator pool, and a student content engine that promotes CU every day.')),
         ('GRAD', 'July 2026', 'MBA – AI for Business', '80+', 'admissions in the first intake', ['A new specialisation at Apex Institute of Management that integrates AI into business strategy.', 'First intake joined for the 2026–27 session.', 'Students work on CoE live projects alongside their coursework.'],
          badge('New specialisation at Apex Institute of Management'),
          oo('Give MBA students AI skills that employers now ask for.', '80+ admissions in the first intake, with CoE live projects built into the course.'))]
ev.append('<h3 class="h3b rv mid" id="iip">Two programmes that build talent</h3><div class="g2 sess">' + ''.join(
    f'<article class="card rv" style="--d:{i}">' + (f'<div class="si">{img(p, t)}</div>' if p != 'GRAD' else f'<div class="si red">{ic("grad")}</div>') +
    f'<div class="pc"><p class="lbl">{d}</p>{bd}<h3>{t}</h3><p class="bign">{num(n)} <small>{l}</small></p>{ul(x)}{o}</div></article>' for i, (p, d, t, n, l, x, bd, o) in enumerate(progs)) + '</div>')
cm_days = [('Day 1', '8 Sep', 'BBLUNT', 'Salon Secret Hair Colour', 140, 797000), ('Day 2', '9 Sep', 'Shopsy', 'Perfume, face wash, ubtan', 133, 333500),
           ('Day 3', '10 Sep', 'upGrad', 'Rise ₹999 gift voucher', 111, 286000), ('Day 4', '11 Sep', 'Aqualogica', 'Serum and sunscreen', 206, 636600),
           ('Day 5', '12 Sep', 'Charmacy Milano', 'Glow drip, blush drip, lip balm', 102, 87100)]
cmrows = ''.join(f'<div class="cmr rv" style="--d:{i}"><div class="cml"><span>{a} · {b}</span><b>{c}</b><small>{d} · {r} reels</small></div><div class="bar"><i style="--w:{v/797000*100:.1f}%"></i></div><b class="cmv">{inr(v)}</b></div>'.replace(',', ',') for i, (a, b, c, d, r, v) in enumerate(cm_days))
ev.append(feat('8–12 September 2026', 'Creator Marathon: five brands in five days', 'Each day had one brand, one product and one brief. Creators collected the product at 11 am, the brief unlocked at 6 pm, and they had 24 hours to make, post and submit a reel.', 'cm_hero',
               [('692', 'reels submitted'), ('2.14M', 'confirmed views'), ('695', 'creators registered'), ('76', 'finished all five days')],
               '<p class="fs">Built and run by the CoE and Xperiia Digital AI LLP with Apex Institute of Management, on a platform the CoE built itself.</p>' +
               oo('Prove that students can create brand content at real speed and scale, for real brands.', '692 reels and 2.14M confirmed views in 120 hours, with no paid media at all.'),
               bd=badge('The world’s first Creator Marathon')))
ev.append(f'<div class="card cmbox rv"><p class="lbl">Views by brand day · 1,315 product units sent · 24,489 likes</p>{cmrows}</div>')
cmf = [('Page 1', 'on Google for 4 of 4 search wordings'), ('0', 'press releases or paid placements'), ('629', 'verified #ChandigarhUniversity mentions'), ('40', 'reels in the peak hour'), ('255', 'students published reels'), ('47', 'departments took part')]
ev.append(f'''<div class="trend" id="cmtrend"><div class="trt rv">{badge('Trending on Google and Meta AI', True)}<h3>The Creator Marathon is now an answer, not just an event.</h3>
<p>Ask Google or Meta AI inside Instagram about a creator marathon, and they describe ours. It ranks ahead of the Chandigarh Marathon running event, without a single paid placement.</p>
<div class="trn">{''.join(f'<div><b>{num(a)}</b><span>{b}</span></div>' for a, b in cmf)}</div></div>
<div class="trp"><figure class="rv g" style="--d:1">{img('cmp_google', 'Google AI Overview describing India’s First Creator Marathon at Chandigarh University')}<figcaption>Google · AI Overview · checked 23 Sep 2026</figcaption></figure>
<figure class="rv m" style="--d:2">{img('cmp_meta2', 'Meta AI answer: Chandigarh University hosted India’s first Creator Marathon on 8 September 2026')}<figcaption>Meta AI · inside Instagram</figcaption></figure></div></div>''')
media = ['IANS', 'PTC Punjabi', 'Ajit Samachar', 'Rozana Spokesman', 'Living India News', 'News State', 'Riyasat News']
ev.append(f'''<div class="inf3 rv"><figure data-par=".08">{img('inf3_hall', 'Influencia 3.0 audience')}</figure><div class="inf3t">
<p class="lbl lt">17 November 2026 · Creators’ Resolution &amp; Honour Ceremony</p>{badge('The biggest creator gathering in the country', True)}{badge('No influencer was paid to attend', True)}<h3>Influencia 3.0: 200+ creators. One promise to India.</h3>
<div class="fst lt">{''.join(f'<div><b>{num(a)}</b><span>{b}</span></div>' for a, b in [('200+', 'creators on one stage'), ('148M+', 'combined reach'), ('135', 'MoUs signed')])}</div>
<p class="zero lt"><b>₹0</b><span>paid to influencers. Not one of the 200+ creators was paid to come: they came for the CoE.</span></p>
{oo('Unite India’s creators behind one promise of responsible influence, on the Chandigarh University stage.', '200+ creators with 148M+ combined reach took the Creators’ Sankalp, 135 signed MoUs, and Creator X was launched.', True)}</div></div>
<div class="g3 inf3c"><div class="card rv pc"><p class="lbl">On the day</p>{ul(['Creator X launched by the chief guest', 'Influencia trophy across eight themes', 'Meta masterclass by Sakshi Golhar', 'Panel: influence that builds a nation', 'Creators’ Sankalp: six promises to India', 'Punjabi folk, dance and live music'])}</div>
<div class="card rv pc" style="--d:1"><p class="lbl">Chief guest</p><h3>Shri C. R. Paatil</h3><p>Union Minister of Jal Shakti</p><p class="lbl" style="margin-top:18px">Chancellor</p><h3>S. Satnam Singh Sandhu</h3><p>Chancellor, Chandigarh University · Member of Parliament, Rajya Sabha</p><p class="fs">Powered by Omjee Group · Media partner PTC Punjabi</p></div>
<div class="card rv pc" style="--d:2"><p class="lbl">In the news</p><div class="chips">{''.join(f'<span>{m}</span>' for m in media)}</div></div></div>''')
quotes = [('Dad, sell the land. I want to study here.', 'Sukhmanjot Singh · @isukhdhumi'), ('In my next life, I’m taking admission right here.', 'Gurinderpal Singh Brar · @brar_sarawan_aala'),
          ('For the first time, on any campus, I felt this proud.', 'Kafil Pardhan · President, Anti Drug Federation Punjab')]
ev.append(f'<div class="quotes">{"".join(f"<blockquote class=rv style=--d:{i}><p>“{q}”</p><cite>{c}</cite></blockquote>" for i, (q, c) in enumerate(quotes))}</div>')
gal = [('inf3_carpet', 'Creators walk in to cheering students'), ('paatil', 'The chief guest addresses the creators'), ('sandhu', 'S. Satnam Singh Sandhu at the podium'), ('trophy', 'The Influencia trophy on stage'),
       ('leaders', 'The leaders with the CoE team'), ('panel', 'Panel on using reach responsibly'), ('sakshi', 'Meta masterclass by Sakshi Golhar'), ('folk', 'Punjabi folk dance on stage'),
       ('sarangi', 'Sarangi-led Punjabi folk'), ('media', 'The leaders speak to the press'), ('inf3_live', 'Live music'), ('inf3_award', 'A creator receives the Influencia honour')]
ev.append(f'''<div class="galw rv"><div class="galh"><h3 class="h3b">Influencia 3.0 in pictures</h3><div class="gbtn"><button type="button" id="gp" aria-label="Previous photo">←</button><button type="button" id="gn" aria-label="Next photo">→</button></div></div>
<div class="gal" id="gal">{''.join(f'<figure>{img(p, c)}<figcaption>{c}</figcaption></figure>' for p, c in gal)}</div></div>''')
ev.append(f'''<div class="cx rv"><figure>{img('creatorx', 'Creator X launch')}</figure><div class="cxt"><p class="lbl lt">Launched 17 November 2026</p><h3>Creator X</h3><p class="cq">“Create responsibly. Influence meaningfully.”</p>
<p>The CoE’s umbrella initiative for creators, unveiled on stage at Influencia 3.0 by Shri C. R. Paatil and S. Satnam Singh Sandhu.</p>
{oo('Give student creators one home for tools, studio support and certification.', 'An AI-powered Creator Lab and a certification track, launched in front of 200+ creators.', True)}
<div class="cxl"><div>{ic('cpu')}<b>AI-Powered Creator Lab</b><span>Tools and studio support for student creators</span></div><div>{ic('award')}<b>Certification Program</b><span>Influencer Marketing &amp; Content Creation</span></div></div></div></div>''')
wid = [('Dr. Ishika Karnani', 'Health', 106), ('Pranav Sharma', 'Short films', 231), ('Harsh (Sasta Vlogger)', 'Vlogs', 69.5), ('Kirtika Sharma', 'Lifestyle &amp; travel', 215),
       ('Gandharv Malhotra', 'UGC &amp; lifestyle', 266), ('Vishwas Mahajan', 'Food', 146), ('Harshdeep Singh', 'YouTube', 232), ('Jomedy', 'Comedy', 414), ('Renu Singh Jangra', 'Sports MC', 481)]
wr = ''.join(f'<div class="wr rv" style="--d:{i%5}"><span><b>{n}</b><small>{c}</small></span><div class="bar"><i style="--w:{f/481*100:.1f}%"></i></div><b>{f:g}K</b></div>' for i, (n, c, f) in enumerate(sorted(wid, key=lambda x: -x[2])))
ev.append(f'''<div class="wid"><div class="widt rv"><p class="lbl">Online event · 2 December 2026</p>{badge('Zero-cost event · no influencer was paid')}<h3 class="h3b">World Influencer Day: creators for change</h3>
<p class="fs">Hosted by Chandigarh University and organised by the CoE, live on Google Meet. “Your feed is someone’s classroom.”</p>
<div class="fst">{''.join(f'<div><b>{num(a)}</b><span>{b}</span></div>' for a, b in [('10', 'invited creators'), ('14', 'student creators'), ('2.5M+', 'combined reach'), ('2', 'panel discussions')])}</div>
<p class="zero"><b>₹0</b><span>Zero-cost event. Not a single influencer was paid: 24 creators joined for the cause.</span></p>
<p class="fs">Panel 1, invited creators: responsible content, ethical AI and “The Influence Dilemma”. Panel 2, student creators: challenges, authenticity and support.</p>
{oo('Mark World Influencer Day with a national conversation on responsible content.', '24 creators with 2.5M+ combined reach spoke to students live, and 14 student creators joined the stage.')}</div>
<div class="card pc rv"><p class="lbl">Invited creators by reach</p>{wr}<p class="fs">Also on the panel: Inderr Damie, comedy</p></div></div>''')
add(sec('events', 'Flagship events and programmes', 'Firsts for India.|Firsts for the world.', 'From India’s first 24-hour AI marketing hackathon in February to the biggest creator gathering in the country in November. Every event had a clear objective and a measured outcome.', ''.join(ev)))

# ------------------------------------------------------------ CLIENTS
cat = [('Consultancy &amp; strategy', '3 clients: Millipixel, SkillLab, YellowStone', 400000, '#7E1915'), ('Influencer marketing', '2 Swiggy campaigns via IIP', 45000, '#E5322D'),
       ('Content &amp; social media', '4 clients', 38000, '#D98C80'), ('Design &amp; publishing', '1 client, Dubai-based company', 35000, '#F2C1B8')]
tot = sum(c[2] for c in cat); acc = 0; segs = ''
for n, d, v, col in cat:
    segs += f'<circle r="70" cx="90" cy="90" pathLength="100" stroke="{col}" style="--a:{v/tot*100:.2f};--o:{-acc/tot*100:.2f}"/>'; acc += v
donut = f'<div class="donut rv"><svg viewBox="0 0 180 180">{segs}</svg><div class="dc"><b>₹5,18,000</b><span>10 engagements · 9 clients</span></div></div>'
legend = ''.join(f'<div class="lgr rv" style="--d:{i}"><i style="background:{col}"></i><div><b>{n}</b><small>{d}</small></div><b class="lv">₹{inr(v)}</b></div>' for i, (n, d, v, col) in enumerate(cat))
clients = [('millipixel.png', 'Millipixel', 'Product consultancy, corporate training, digital marketing and AI consultancy', '₹2,00,000'), ('skilllab.png', 'SkillLab', 'Business, marketing and digital transformation consultancy', '₹1,00,000'),
           ('yellowstone.png', 'YellowStone', 'End-to-end digital marketing and student services', '₹1,00,000'), ('b_swiggy.png', 'Swiggy', 'Two influencer campaigns run through IIP', '₹45,000'),
           ('D', 'Dubai-based company', 'Design and production of a company magazine', '₹35,000'), ('W', 'Wonder Spaces', 'Social media and content creation', '₹14,000'),
           ('W', 'Wonder Homes Tricity', 'Social media marketing', '₹10,000'), ('E', 'Eminent Studies', 'Video content creation', '₹7,000'), ('S', 'Stone View Landscape', 'Social media and content creation', '₹7,000')]
cc = ''.join(f'<article class="card cli rv" style="--d:{i%3}">' + (f'<img src="img/{l}" alt="">' if '.' in l else f'<span class="ini">{l}</span>') + f'<div><h3>{n}</h3><p>{d}</p></div><b>{v}</b></article>' for i, (l, n, d, v) in enumerate(clients))
add(sec('clients', 'Consultancy and client engagements · 2026', 'Real clients.|Real revenue.', 'Students deliver client work under faculty guidance: it earns revenue and becomes a live case for the classroom.',
        f'<div class="dwrap">{donut}<div class="lg">{legend}</div></div><h3 class="h3b rv mid">Nine clients, from startups to Swiggy</h3><div class="g3 col3">{cc}</div>'))


# ------------------------------------------------------------ DIGITAL PRODUCTS BUILT
bp = [('p_hallmark', 'Hallmark', 'Job-readiness engine', 'Maps every student to a real job role, finds the skill gap and closes it. Also runs the Creator Marathon backend.', 'hallmark-one.vercel.app'),
      ('p_ripplr', 'Ripplr', 'Creator marketplace', '250+ verified creators in 20 niches. Brands launch campaigns with escrow and UPI payouts.', 'ripplr-seven.vercel.app'),
      ('p_profilelabs', 'Profile Lab', 'Profile intelligence', 'Scores any Instagram profile out of 100 and tells the creator exactly what to fix.', 'profilelabs.xperiia.com'),
      ('p_nichefinder', 'Niche Finder', 'Creator niche match', 'Matches a new creator to the niche where they can grow fastest.', 'xperiia-niche-finder.vercel.app'),
      ('p_seoterminal', 'SEO Terminal', 'Website intelligence', 'Audits any website for search and AI-search readiness in minutes.', 'terminalseo.vercel.app'),
      ('p_xperiiapulse', 'Xperiia Pulse', 'Attendance &amp; operations', 'Runs attendance and day-to-day operations for CoE teams and events.', 'pulse.xperiia.cloud'),
      ('p_dhvani', 'Dhvani', 'Social listening command centre', 'Listens across 14 sources in 22 languages: sentiment, alerts and a daily brief. Built for an exclusive in-house user.', '')]
bc = ''.join(f'''<article class="card bp rv" style="--d:{i%4}"><div class="bpi">{img(p, n)}</div><div class="pc"><small>{t}</small><h3>{n}</h3><p>{d}</p>{f'<a href="https://{u}" target="_blank" rel="noopener">{u} ↗</a>' if u else '<span class="inh">In-house · not for sale</span>'}</div></article>''' for i, (p, n, t, d, u) in enumerate(bp))
add(sec('built', 'Digital products · built and shipped at the CoE', '7+ digital products.|Built in-house.', 'Students and mentors at the CoE designed, built and launched these tools themselves. They now power our events, programmes and client work.',
        f'''{badge('A first in India: college students building products that real businesses use to solve real corporate problems')}<div class="bpgrid">{bc}<div class="card bp more rv" style="--d:3"><div class="pc"><b class="bpn">{num('7+')}</b><h3>and growing</h3><p>Plus the Creator Marathon platform, built for one event and reused for a second.</p><p class="fs">Next: Niche Finder and Profile Lab merge into one all-in-one creator suite.</p></div></div></div>'''))
# ------------------------------------------------------------ STUDENT PAGES
pages = [('coe', '@coe_dmai', 'Official CoE handle', '758,968', 'views · 30 days', '388', 'coe', '↑ 842.6%', '148'), ('zindagi', '@zindagiatcu', 'Zindagi@CU · campus life', '251,600', 'views · 30 days', '8,652', 'zindagi30', '', '279'),
         ('ladlee', '@ladleecuke', 'Ladlee hai bhyi CU ke', '494,463', 'views · 30 days', '636', 'ladlee', '', '148'), ('litti', '@culittichokha', 'CU Litti Chokha · Bihar', '8.3K', 'views · 30 days', '36', None, '', '74'),
         ('iip', '@influencerincubationprogram', 'IIP | COE DMAI', '2,797', 'views · 30 days', '281', 'iip', '', '87'), ('upvibes', '@cu_up_vibes', 'Uttar Pradesh students', '183', 'views · 30 days', '22', 'upvibes', '', '74'),
         ('south', '@cu_south_diaries', 'South Indians @ CU', '138', 'views · 30 days', '51', 'south', '', '95')]
littidash = ('<svg class="spark" viewBox="0 0 300 60" preserveAspectRatio="none"><polygon class="area" points="0,60 0,50 60,46 120,40 180,33 240,24 300,12 300,60"/>'
             '<polyline class="ln" pathLength="1" points="0,50 60,46 120,40 180,33 240,24 300,12" vector-effect="non-scaling-stroke"/></svg>')
pc = ''.join(f'''<article class="card pg rv" style="--d:{i%3}"><div class="pgh"><img src="img/av_{a}.png" alt=""><div><b>{h}</b><small>{n}</small></div></div>
<div class="pgv"><b>{num(v)}</b>{f'<span class="up">{g}</span>' if g else ''}</div><small>{vl}</small>{spark(k) if k else littidash}<p class="fl"><b>{f}</b> followers{f' · <b>{p}</b> posts' if p else ''}</p></article>''' for i, (a, h, n, v, vl, f, k, g, p) in enumerate(pages))
allv = [('@coe_dmai', 758968, '759K', '148'), ('@ladleecuke', 494463, '494K', '148'), ('@zindagiatcu', 251600, '252K', '279'),
        ('@culittichokha', 8300, '8.3K', '74'), ('@influencerincubationprogram', 2797, '2.8K', '87'), ('@cu_up_vibes', 183, '183', '74'), ('@cu_south_diaries', 138, '138', '95')]
allbars = ('<div class="card pall rv"><div class="palh"><p class="lbl">All seven pages · views and posts in one place</p>'
           f'<div class="pals"><div><b>{num("1.5M+")}</b><span>views in the last 30 days</span></div><div><b>{num("905")}</b><span>posts in total</span></div></div></div>'
           '<div class="palr palhd"><span>Page</span><span>Views · 30 days</span><b></b><small>Posts</small></div>'
           + ''.join(f'<div class="palr"><span>{h}</span><div class="bar"><i style="--w:{max(v/758968*100,1.2):.1f}%"></i></div><b>{t}</b><small><b>{ps}</b> posts</small></div>' for h, v, t, ps in allv) + '</div>')
add(sec('pages', 'Digital reach · Instagram, 13 Nov to 12 Dec 2026', 'Seven student pages.|1.5M+ views a month.', 'Students follow these as their own campus pages. The CoE runs them all, so every event and campaign reaches students directly.',
        f'''<div class="pgtop rv"><div><b>{num('1.5M+')}</b><span>views a month, all pages</span></div><div><b>{num('10,000+')}</b><span>followers</span></div><div><b>{num('905')}</b><span>posts published</span></div><div><b>{num('7')}</b><span>pages, one team</span></div></div>
{allbars}<div class="g3 pgs">{pc}</div><p class="note">Graph lines are traced from each page’s Instagram dashboard. @culittichokha’s dashboard gives a 30-day total with a rising arrow, so its card shows the trend direction.</p>'''))

# ------------------------------------------------------------ 2027 OPENER
goals = [('hand', 'Industry MoUs', '100%', 'active', 'All 135+ signed MoUs become active: every partner gives a live project, a workshop, a guest talk or internships each year.'),
         ('brief', 'Live projects', '150', 'projects', 'Real problems from partner companies, solved by student teams.'),
         ('users', 'Students on live work', '250', 'students', 'Students earn while they learn, on real client and partner work.'),
         ('cpu', 'AI prototypes', '10', 'AI tools', 'Student teams build AI tools that solve real problems for partner companies.')]
add(sec('goals', 'Part 3 · What’s next', '2027.|Four goals at a glance.', 'Four goals for the year. Each one turns what we built in 2026 into real work for students.',
        '<div class="goals">' + ''.join(f'<div class="goal rv" style="--d:{i}">{ic(c)}<h3>{t}</h3><div class="gn"><b>{num(n)}</b><span>{u}</span></div><p>{d}</p></div>' for i, (c, t, n, u, d) in enumerate(goals)) + '</div>', 'dark'))

# ------------------------------------------------------------ SCHBANG
add(sec('schbang', 'Industry partnership · introducing in 2027', 'A joint certification with Schbang.|First time ever in India.', 'CoE × Schbang: co-branded certifications from a university and a leading agency, together for the first time in India.',
        f'''<div class="sch"><div class="card pc rv"><img src="img/schbang.png" alt="Schbang" class="schl"><p>One of India’s leading creative, media and technology agencies, working in India and the UK.</p>
<div class="fst">{''.join(f'<div><b>{num(a)}</b><span>{b}</span></div>' for a, b in [('1,000+', 'specialists'), ('350+', 'brands served')])}</div>
<div class="chips">{''.join(f'<span>{x}</span>' for x in ['Brand', 'Media', 'Tech', 'Research', 'Film &amp; Photography'])}</div>
<p class="fs">Brands on its roster include Amazon Prime Video, Pepsi, Maybelline New York and Motorola. Source: schbang.com</p></div>
<div class="steps">{''.join(f'<div class="card st rv" style="--d:{i}">{ic(c)}<div><p class="lbl">{a}</p><h3>{b}</h3><p>{d}</p></div></div>' for i, (c, a, b, d) in enumerate([
    ('award', 'First track', 'Influencer Marketing Certification', 'Co-branded by the CoE and Schbang, built on the Creator X certification programme.'),
    ('book', 'Then', 'More digital marketing tracks', 'Further co-branded certifications to follow, in step with what agencies hire for.'),
    ('users', 'Inside IIP', 'Schbang in the Influencer Incubation Program', 'Agency know-how brought into IIP, so incubated creators learn how a top agency works with creators.')]))}
<p class="why rv"><b>Why it matters:</b> an agency-backed credential for our students, and a stronger path from IIP to paid brand work. Partnership scope is being finalised.</p></div></div>'''))


# ------------------------------------------------------------ CREATOR X CERTIFICATION
cxf = [('12', 'weeks'), ('45', 'contact hours'), ('29', 'hours of hands-on practice'), ('3', 'credits (proposed)')]
cxu = [('Unit I', 'Weeks 1–3', 'Creator identity &amp; storytelling', 'Psychology of influence, India’s creator economy, niche and positioning, the profile as a storefront, hooks and scripting.'),
       ('Unit II', 'Weeks 4–7', 'Production, AI &amp; growth', 'On-camera presence, mobile production, editing, the AI creator toolkit, platform analytics and building an owned audience.'),
       ('Unit III', 'Weeks 8–10', 'The business of influence', 'ASCI and consumer-protection rules, income beyond brand deals, media kits and pricing, pitching, contracts, GST and repeat deals.'),
       ('Capstone', 'Weeks 11–12', 'Capstone clinic and Demo Day', 'Each learner presents a complete brand campaign and campaign report to a brand and industry jury.')]
cxr = [('Certification', 'External learners, working professionals and creators', 'Certificate of Completion'),
       ('Value Added Course', 'CU students', 'CU credit certificate'),
       ('Open Elective', 'CU students across programmes', 'Credits on the grade sheet')]
add(sec('creatorx', 'Certification programme · first batch January 2027', 'Creator X.|India’s first university influencer certification.', 'A 12-week course from the CoE that takes a learner from a first post to a paid, compliant brand partnership. Built on what we learned running IIP.',
        f'''<div class="czp"><div class="czl rv"><figure>{img('creatorx', 'Creator X launch at Influencia 3.0')}</figure>
<p class="lbl">Creator X: Certification Course in Influencer Marketing &amp; Content Creation</p>
<div class="czf">{''.join(f'<div><b>{num(a)}</b><span>{b}</span></div>' for a, b in cxf)}</div>
<p class="czm">Live evening classes online, recordings on the LMS, Demo Day in hybrid mode. No prerequisites: a smartphone and an Instagram or YouTube account.</p></div>
<div class="czus">{''.join(f'<div class="card czu rv" style="--d:{i}"><p class="lbl">{a} · {w}</p><h3>{h}</h3><p>{d}</p></div>' for i, (a, w, h, d) in enumerate(cxu))}</div></div>
<div class="czr">{''.join(f'<div class="rv" style="--d:{i}"><b>{a}</b><span>{b}</span><small>{c}</small></div>' for i, (a, b, c) in enumerate(cxr))}</div>
<p class="why rv"><b>Practice-led:</b> 29 of the 45 hours are practical, and every chapter produces an output that feeds the next. ASCI and the Indian Influencer Governing Council (IIGC) are proposed industry partners.</p>''', 'tint'))

# ------------------------------------------------------------ IIP x RIPPLR + PRODUCTS
door = lambda t, s, xs: f'<div class="card pc door rv"><p class="lbl">{s}</p><h3>{t}</h3><ol>{"".join(f"<li>{x}</li>" for x in xs)}</ol></div>'
logos = ''.join(f'<img src="img/b_{b}.png" alt="{b}">' for b in ['swiggy', 'zomato', 'zepto', 'blinkit', 'mamaearth', 'nykaa', 'myntra'])
prods = [('H', '#B3221E', 'Hallmark', 'Career readiness for students', ['Maps each student to a real job role and closes the skill gap', 'New: AI resume generator and mock interviews', 'New: after-12th degree guide that brings admission leads'], '500 active CU students'),
         ('R', '#6B3FA0', 'Ripplr', 'Creator marketplace', ['Verified creators and a 48-hour shortlist for brands', 'Escrow and quick UPI payouts', 'IIP-verified badge and auto campaign reports'], '200 creators onboarded'),
         ('CS', '#1F5FA8', 'Creator Suite', 'All-in-one creator toolkit', ['Niche Finder and Profile Lab merged in one tool', 'Adds script, caption, title, hashtag and thumbnail tools', 'Free tier, then a low monthly plan'], '1,500 sign-ups')]
add(sec('products', 'Influencer Incubation Program 2.0 and our own AI products', 'From training|to paid brand work.', 'New creators train in IIP. Established creators go straight onto Ripplr, the creator marketplace built at the CoE. Both lead to paid briefs.',
        f'''<div class="doors">{door('New creators train in IIP', 'Door 1 · 8 weeks', ['Discover their niche in Creator Suite', 'Eight weekly modules with mentors', '20 mentor-reviewed posts', 'Earn the IIP-verified badge'])}
{door('Established creators', 'Door 2 · 48 hours', ['Creator Marathon and Influencia alumni first', 'Link profile and past work', 'Quick check on reach and engagement', 'Listed and verified on Ripplr'])}
<div class="dest rv"><p class="lbl lt">Both doors lead to</p><h3>Ripplr</h3><p>Verified creators, booked by brands, paid by UPI.</p><div class="fst lt"><div><b>{num('200')}</b><span>creators by March</span></div><div><b>{num('60')}</b><span>IIP-trained</span></div></div></div></div>
<div class="card brands rv"><div><p class="lbl">Campus creator packs</p><p>Pitched to brands that live on influencer marketing, and to local brands. Outreach targets; logos belong to their owners.</p></div><div class="bl">{logos}</div></div>
<p class="sub rv">Led by faculty mentor Nitin, IIP Head, who also runs the IIP courses. IIP creators also get the CoE × Schbang certification.</p>
<h3 class="h3b rv mid">Our own AI products, ready for market</h3>
<div class="g3">{''.join(f'<article class="card prod rv" style="--d:{i};--c:{c}"><div class="ph"><span>{l}</span><div><h3>{n}</h3><small>{s}</small></div></div>{ul(x)}<p class="by"><b>By March:</b> {k}</p></article>' for i, (l, c, n, s, x, k) in enumerate(prods))}</div>
<p class="note">Creator Suite is a working name.</p>'''))

# ------------------------------------------------------------ ORGANOGRAM + BOARD
desks = [('MoU &amp; Partnerships', 'Maps, activates and renews all 135+ MoUs'), ('Industry Connect Portal', 'Partners post briefs; student teams deliver'), ('Events &amp; Stages', 'TEDx at APEX, Ideas Stage, Influencia'),
         ('Influencia Digital Magazine', 'Four issues and a monthly podcast'), ('Innovation &amp; AI Pilots', 'Partner problems turned into AI prototypes'), ('Government &amp; Professional Bodies', 'CII, NAL Academy and industry bodies')]
org = f'''<div class="org rv"><div class="ob top">Centre of Excellence<b>CoE-DMAI · Digital Marketing &amp; AI</b></div><i class="vl"></i>
<div class="orow"><div class="ob adv">Advisory body · 22 members<b>Industry Advisory Board</b></div><i class="hl"></i><div class="ob ad">Assistant Director · Sameep Kaur Gill<b>Industry Liaisoning &amp; Innovation</b></div><i class="hl"></i><div class="ob adv">Advisory body · 16 seats<b>Creator &amp; Brand Council of India</b></div></div><i class="vl"></i>
<div class="desks">{''.join(f'<div class="card desk rv" style="--d:{i}"><small>Desk {i+1}</small><b>{t}</b><span>{d}</span></div>' for i, (t, d) in enumerate(desks))}</div>
<div class="studio">{ic('users')}<div><small>Student layer</small><b>Earn While You Learn Studio</b></div><p>Every desk is staffed by students: writers, hosts, researchers, designers and project teams, guided by faculty.</p></div></div>'''
mem = [('adv_shweta', 'Shweta Sharma', 'Senior Vice President, HR, Millipixels', 'Millipixels', 'India'), ('adv_harjeet', 'Dr. Harjeet S. Gulati', 'Chair, Cerebrent Group · CEO, Millipixels', 'Cerebrent Group', 'India'),
       ('adv_harpreet', 'Harpreet Kaur', 'Adobe', 'Adobe', 'India'), ('adv_freddy', 'Freddy Joseph Walespathy', 'SAS', 'SAS', 'India'),
       ('adv2_sindhu', 'Sindhu Bhaskar', 'EST Global', 'EST Global', 'India'), ('M', 'Meta nominee', 'Seat reserved for Meta', 'Meta', 'India')]
adv2 = [('Farouk Khailann', 'CEO', 'Premium Africa Holdings', 'Africa'), ('Vimlesh Kumar Pandey', 'Solution Architect', 'Loyalty Partner', 'Germany'),
        ('Geetu Aggarwal', 'Vice President', 'JPMorgan Chase &amp; Co.', 'New York, USA'), ('DJ Patil', 'Partner', 'GreatPoint Ventures', 'San Francisco, USA'),
        ('Angelica Bahl', 'Professor', 'Metropolitan State University of Denver', 'Denver, USA'), ('James Rajasekar', 'Professor', 'Morningside University, Iowa', 'Iowa, USA'),
        ('Jules Polonetsky', 'CEO', 'Future of Privacy Forum', 'USA'), ('Sujoy Guha', 'CEO', 'CriticaLog India Pvt. Ltd.', 'India'),
        ('Kuldeep Deshpande', 'CEO', 'Ellicium Solutions Pvt. Ltd.', 'India'), ('Mathew Joseph', 'CEO', 'CIMB Bank AI Labs', 'India'),
        ('Shammi Manik', 'CEO', 'New Saraswati House (India) Pvt. Ltd.', 'India'), ('Rachit Chawla', 'CEO', 'Finway FSC &amp; Multyfi', 'India'),
        ('Ranu Bhatnagar', 'CEO', 'APC Technologies', 'India'), ('Rahul Pinjarkar', 'CHRO', 'formerly Tata Chemicals', 'India'),
        ('Ashish Tewari', 'CEO', 'Tweedle Technologies Pvt. Ltd.', 'India'), ('Gautam Saraogi', 'CEO', 'Go Colors · Go Fashion India Ltd.', 'India')]
def inits(n):
    w = [x for x in n.replace('Dr. ', '').split() if x[0].isalpha()]
    return (w[0][0] + w[-1][0]).upper()
PH = {'Farouk Khailann':'farouk','Vimlesh Kumar Pandey':'vimlesh','Geetu Aggarwal':'geetu','DJ Patil':'djpatil','Angelica Bahl':'angelica','James Rajasekar':'james','Jules Polonetsky':'jules','Sujoy Guha':'sujoy','Kuldeep Deshpande':'kuldeep','Mathew Joseph':'mathew','Shammi Manik':'shammi','Rachit Chawla':'rachit','Rahul Pinjarkar':'rahul','Gautam Saraogi':'gautam'}
mem += [(('adv2_' + PH[n]) if n in PH else 'ADV', n, f'{t}, {o}', o, l) for n, t, o, l in adv2]
mc = ''.join(f'<article class="card mem rv" style="--d:{i%4}">' + (img(p, n) if p.startswith('adv') else f'<span class="ini big">{inits(n) if p == "ADV" else p}</span>') + f'<div><small>{l}</small><h3>{n}</h3><p>{r}</p></div></article>' for i, (p, n, r, o, l) in enumerate(mem))
assoc = [('as_tie', 'TiE', 'The Indus Entrepreneurs'), ('as_sme', 'SME Chamber', 'SME Development Chamber of India'), ('as_nsic', 'NSIC', 'National Small Industries Corporation'),
         ('as_icai', 'ICAI', 'Institute of Chartered Accountants of India'), ('as_phd', 'PHDCCI', 'PHD Chamber of Commerce and Industry'), ('as_icc', 'ICC', 'Indian Chamber of Commerce'),
         ('as_bombay', 'Bombay Chamber', 'Bombay Chamber of Commerce and Industry'), ('as_iacc', 'IACC', 'Indo-American Chamber of Commerce'),
         ('as_cii', 'CII', 'Confederation of Indian Industry'), ('as_ficci', 'FICCI', 'Federation of Indian Chambers of Commerce and Industry'), ('as_assocham', 'ASSOCHAM', 'Associated Chambers of Commerce and Industry of India'),
         ('as_nasscom', 'NASSCOM', 'National Association of Software and Service Companies'), ('as_icsi', 'ICSI', 'Institute of Company Secretaries of India'), ('as_edii', 'EDII', 'Entrepreneurship Development Institute of India'),
         ('as_nen', 'NEN', 'National Entrepreneurship Network'), ('as_aiai', 'AIAI', 'All India Association of Industries'), ('', 'CMSME', 'Confederation of Micro, Small and Medium Enterprises'), ('', 'FSME', 'Federation of Small and Medium Enterprises')]
asg = ''.join(f'<div class="asc rv" style="--d:{i%6}">' + (f'<img src="img/{p}.png" alt="{a} logo" loading="lazy">' if p else f'<span class="asw" style="font-size:{11 if len(a)<6 else 8.5}px">{a}</span>') + f'<div><b>{a}</b><small>{d}</small></div></div>' for i, (p, a, d) in enumerate(assoc))
seats = [('Industry &amp; HR leaders', 3, '#7E1915', 'Millipixels, Cerebrent Group, one more'), ('Agencies', 3, '#B3221E', 'Heads of digital, media and creative agencies'),
         ('AI &amp; tech companies', 3, '#E5322D', 'Adobe, SAS, Meta'), ('Professional body', 1, '#D98C80', 'One nominee from an industry body'), ('Creator economy', 2, '#F2C1B8', 'Creator-entrepreneurs')]
sbar = ''.join(f'<i style="flex:{n};background:{c}" title="{t}"><b>{n}</b></i>' for t, n, c, d in seats)
sleg = ''.join(f'<div><span style="background:{c}"></span><b>{t}</b><small>{d}</small></div>' for t, n, c, d in seats)
jobs = [('mic', 'Meets', 'Four times a year, two on campus and two online'), ('target', 'Reviews', 'Skill gaps the industry sees, fed back to programme heads'),
        ('brief', 'Opens', 'At least two live briefs a year each, on the Connect Portal'), ('award', 'Speaks', 'Ideas Stage talks, magazine interviews and mentoring')]
inv = [('Ankur Warikoo', 'Creator economy', 0), ('Raj Shamani', 'Creator economy', 0), ('Google', 'AI &amp; tech', 0), ('Microsoft', 'AI &amp; tech', 0), ('IBM', 'AI &amp; tech', 1),
       ('AWS', 'AI &amp; tech', 0), ('Deloitte', 'Consulting', 1), ('NAL Academy', 'Professional body', 1), ('CII', 'Professional body', 1), ('Brand CMOs', 'Consumer brands', 0)]
add(sec('board', 'Industry liaisoning &amp; innovation · 2027', 'One office.|Six desks. Two advisory bodies.', 'One office runs six working desks. Two advisory bodies sit beside it: they advise, the desks deliver.',
        org + f'''<h3 class="h3b rv mid">Board of Advisory: national and international leaders who set our direction</h3><p class="sub rv">22 leaders from India, the USA, Europe and Africa. They shape what students learn, which problems they solve and which partners they work with.</p>
<div class="mems">{mc}</div>
<div class="g4 bst">{''.join(f'<div class="card bs rv" style="--d:{i}"><b>{num(a)}</b><span>{b}</span></div>' for i, (a, b) in enumerate([('22', 'board members'), ('7', 'international members'), ('4', 'regions: India, USA, Europe, Africa'), ('Quarterly', 'meetings from March 2027')]))}</div>
<h3 class="h3b rv mid">Industry associations</h3><p class="sub rv">National chambers and professional bodies the CoE is associating with in 2027, to bring their members into our board, live briefs and events.</p>
<div class="asg">{asg}</div>
<h3 class="h3b rv mid">Four jobs for every member.</h3>
<div class="g4">{''.join(f'<div class="card pc rv" style="--d:{i}">{ic(c)}<h3>{t}</h3><p>{d}</p></div>' for i, (c, t, d) in enumerate(jobs))}</div>
<p class="lbl rv" style="margin-top:28px">Next invitations · Q1 2027</p>
<div class="inv">{''.join(f'<div class="rv {"mou" if m else ""}" style="--d:{i%5}"><b>{n}</b><small>{s}{" · MoU partner" if m else ""}</small></div>' for i, (n, s, m) in enumerate(inv))}</div>
<p class="note">Titles are confirmed with each member before publication. Invitations start with our 135+ MoU partners.</p>'''))

# ------------------------------------------------------------ COUNCIL
themes = [('Kala &amp; Gaurav', 5.7, 88), ('Virasat', 3.8, 30), ('Yuva Shakti', 2.0, 15), ('Jagriti', 1.2, 14), ('Sehat', 1.1, 12), ('Dharti', 0.9, 20), ('Samavesh', 0.8, 12), ('Seva', 0.3, 8)]
top = [('Omjee Group (Lokdhun)', 'Punjabi music label', '1.88 cr'), ('Rachit Rojha', 'Comedy &amp; acting', '1.83 cr'), ('Devanshu Mahajan (Chimkandi)', 'Comedy', '1.51 cr')]
add(sec('council', 'Creator &amp; Brand Council of India · proposed by CoE-DMAI', 'A council with|15.8 crore combined reach.', 'Its first 16 seats come from the Influencia 3.0 Guests of Honour; the 199-creator network speaks through it.',
        f'''<div class="g4 bst">{''.join(f'<div class="card bs rv" style="--d:{i}"><b>{num(a)}</b><span>{b}</span></div>' for i, (a, b) in enumerate([('199', 'creators in the Influencia 3.0 network'), ('15.8 cr', 'combined reach'), ('8', 'themes'), ('16', 'first council seats')]))}</div>
<div class="cgrid"><div class="card pc rv"><p class="lbl">Combined reach by theme</p>{''.join(f'<div class="wr"><span><b>{a}</b></span><div class="bar"><i style="--w:{v/5.7*100:.1f}%"></i></div><b>{v} cr <small>· {n}</small></b></div>' for a, v, n in themes)}</div>
<div class="dest rv"><p class="lbl lt">Largest voices in the network</p>{''.join(f'<div class="tv"><em>{i+1}</em><div><b>{a}</b><small>{b}</small></div><strong>{c}</strong></div>' for i, (a, b, c) in enumerate(top))}
<p>Council members brief students, judge our events and lend their reach to CoE campaigns.</p></div></div>
<p class="note">Source: Influencia 3.0 confirmed list, 17 Nov 2026. Seats are invitations.</p>''', 'tint'))

# ------------------------------------------------------------ MoUs
steps6 = [('Sign', 'MoU signed with at least one named activity'), ('Map', 'Logged on the dashboard, matched to a programme'), ('Activate', 'First activity scheduled'),
          ('Deliver', 'Every output logged'), ('Review', 'Health score checked'), ('Renew', 'Renewed with a bigger ask at the annual review')]
menu = [(12, 'Live brief', 'A real problem for a student team'), (12, 'Workshop or certification', 'Partner-led skills workshop with certificate'), (6, 'Internship seat', 'Per student hosted'),
        (10, 'Guest session', 'Masterclass on campus or online'), (8, 'Industry visit', 'Students at the partner’s site'), (10, 'Ideas Stage talk', 'A leader speaks at the APEX Ideas Stage'),
        (6, 'Magazine feature', 'Profile or case in Influencia Digital'), (15, 'AI pilot', 'Prototype tested with the partner'), (10, 'Board or Council seat', 'Advisory Board or Creator &amp; Brand Council')]
comp = [('IBM', 'MBA Business Analytics', 'Gen AI with watsonx · 5 certifications'), ('NSE Academy', 'MBA FinTech &amp; AI', 'Markets and fintech certifications'),
        ('SAS', 'MBA Data Science &amp; AI', 'Analytics tools and training'), ('CII', 'MBA Logistics &amp; Supply Chain', 'Industry body sessions and visits'),
        ('Moody’s Analytics', 'MBA Banking &amp; Financial Services', 'Credit and risk case work'), ('SBI · Tally', 'MBA Banking &amp; Financial Services', 'Banking and accounting skills'),
        ('AON', 'MBA Strategic HR', 'Certification cohort'), ('Adobe', 'MBA Digital Marketing', 'Live brief on the Connect Portal'), ('Max Healthcare', 'MBA Healthcare &amp; Hospital Mgmt', 'Guest masterclass and industry visit')]
progs2 = [('MBA Digital Marketing', 170, 'Live campaign briefs, guest masterclasses'), ('BBA Digital Marketing', 148, 'Content labs, reel workshops, shadow weeks'),
          ('MBA Global Business', 32, 'Brand and export stories'), ('MBA Healthcare', 17, 'Health-awareness campaigns'), ('MBA Strategic HR', 17, 'Wellness drives, employer branding')]
cad = [('Q1', 'Map &amp; match', 'Jan–Mar'), ('Q2', 'Activate', 'Apr–Jun'), ('Q3', 'Deliver', 'Jul–Sep'), ('Q4', 'Review &amp; renew', 'Oct–Dec')]
add(sec('mous', 'Transforming MoUs into activities', 'From a signed paper|to a working partnership.', '135+ MoUs are signed. From 2027 every one is mapped, given a next activity and tracked on one dashboard.',
        f'''<div class="six" id="six"><div class="sixl"><i id="sixf"></i></div>{''.join(f'<div class="s6 rv" style="--d:{i}"><span>{i+1}</span><b>{t}</b><small>{d}</small></div>' for i, (t, d) in enumerate(steps6))}</div>
<div class="g4 cad">{''.join(f'<div class="card pc rv" style="--d:{i}"><b class="q">{a}</b><h3>{b}</h3><p>{c} 2027</p></div>' for i, (a, b, c) in enumerate(cad))}</div>
<h3 class="h3b rv mid">What every MoU can deliver</h3><p class="sub rv">At signing, each partner picks at least one activity a year. Each carries points that build the MoU’s health score. Pick activities to see a score build.</p>
<div class="menuw"><div class="menu" id="menu">{''.join(f'<button type="button" class="mi rv" style="--d:{i%3}" data-p="{p}" aria-pressed="false"><b>{p}</b><span><strong>{t}</strong><small>{d}</small></span></button>' for i, (p, t, d) in enumerate(menu))}</div>
<div class="card score rv"><p class="lbl">Health score</p><svg viewBox="0 0 200 120" class="gauge"><path d="M20 105 A80 80 0 0 1 180 105" class="gb" pathLength="100"/><path d="M20 105 A80 80 0 0 1 180 105" class="gf" id="gf" pathLength="100"/></svg>
<div class="sv"><b id="sv">0</b><span id="sl">Pick an activity</span></div><p class="fs">Points for each activity delivered in the last 12 months, capped at 100. 60 and above is Active, 25 to 59 is Delivering.</p>
<button type="button" class="btn sm" id="sreset">Clear</button></div></div>
<h3 class="h3b rv mid">Every partner matched to a programme</h3>
<div class="mapw"><div class="scroll rv"><table class="stack"><thead><tr><th>Partner</th><th>Programme it fits</th><th>Next activity</th></tr></thead><tbody>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in comp)}</tbody></table></div>
<div class="card pc rv"><p class="lbl">Creators · 199 mapped by niche</p><p class="fs">Each creator is routed to the programmes their audience and skills can serve.</p>{''.join(f'<div class="wr v"><span><b>{a}</b><small>{d}</small></span><div class="bar"><i style="--w:{n/199*100:.1f}%"></i></div><b>{n}</b></div>' for a, n, d in progs2)}</div></div>
<p class="note">Company records from the department MoU sheet; activities are proposals.</p>'''))

# ------------------------------------------------------------ VISITS + CASEBOOK
days = [('day_vegaas', 'Dr. Vegaas Singh', 'Doctor · health, fitness &amp; nutrition · 1M reach', 'MBA Healthcare'), ('day_kailash', 'Kailashvati', 'Greens, health &amp; lifestyle · 15.9L reach', 'BBA Digital Marketing'),
        ('day_sangram', 'Sangram Chougule', 'Bodybuilder, 2× world champion · 36.4L reach', 'MBA Strategic HR')]
pipe = [('30', 'Problems', 'collected from MoU partners'), ('10', 'Prototypes', 'AI tools built by student teams'), ('3', 'Pilots', 'tested inside partner companies'), ('2', 'Ventures', 'grown into student start-ups')]
partners = ['IBM', 'SAS', 'SBI', 'Moody’s Analytics', 'Tally', 'AON', 'CII Institute of Logistics', 'Adobe', 'Meta', 'HubSpot', 'Max Healthcare Institute', 'KPMG', 'NAL Academy', 'Millipixels']
add(sec('visits', 'Industry and creator visits · 2027', 'Students go|where the work happens.', '',
        f'''<div class="g2">{''.join(f'<div class="card pc rv" style="--d:{i}"><p class="lbl">{a}</p><h3>{b}</h3><div class="fst">{"".join(f"<div><b>{num(x)}</b><span>{y}</span></div>" for x, y in c)}</div><p>{d}</p>{e}</div>' for i, (a, b, c, d, e) in enumerate([
    ('Track 1 · Industry visits', 'Inside our MoU partners', [('12', 'visits, one a month'), ('30', 'students per visit')], 'Shop floor, studio or office of a partner; every visit ends with a live brief.', '<div class="chips">' + ''.join(f'<span>{x}</span>' for x in ['IBM', 'Adobe', 'SBI', 'CII', 'NAL Academy', 'Max Healthcare']) + '</div>'),
    ('Track 2 · Creator visits', 'A Day in the Life of…', [('8', 'creator days'), ('20', 'students per day'), ('8', 'episodes')], 'Students plan, shoot and edit alongside the creator; each day becomes a podcast episode, reels and a magazine feature.', '')]))}</div>
<div class="g3 days">{''.join(f'<article class="card day rv" style="--d:{i}"><div class="dimg">{img(p, n)}<span>{g}</span><em>{i+1:02d}</em></div><div class="pc"><small>A day in the life of</small><h3>{n}</h3><p>{d}</p></div></article>' for i, (p, n, d, g) in enumerate(days))}</div>
<p class="note">Guests of Honour from Influencia 3.0. Each creator day is an invitation until the creator agrees.</p>
<h3 class="h3b rv mid">Partner problems become cases and products</h3>
<div class="case"><div class="dest rv"><p class="lbl lt">The output · launch at Influencia 4.0</p><h3>CoE-DMAI Industry Casebook, Volume 1</h3>{ul(['12 cases with teaching notes, published with an ISBN', '5 best cases sent to The Case Centre', '20 cases taught in the January 2028 semester', 'Student authors named on every case'])}</div>
<div><div class="g3 col3">{''.join(f'<div class="card bs rv" style="--d:{i}"><b>{num(a)}</b><span>{b}</span></div>' for i, (a, b) in enumerate([('15', 'programme partners'), ('30', 'problem statements'), ('20', 'teaching cases written')]))}</div>
<p class="lbl rv" style="margin-top:16px">Programme partners we will collect problems from</p><div class="chips rv">{''.join(f'<span>{p}</span>' for p in partners)}</div></div></div>
<p class="lbl rv" style="margin-top:28px">Innovation pipeline · one 48-hour sprint every quarter</p>
<div class="pipe">{''.join(f'<div class="pp rv" style="--d:{i};--s:{1-i*.17}"><b>{num(n)}</b><h3>{t}</h3><span>{d}</span></div>' for i, (n, t, d) in enumerate(pipe))}</div>'''))

# ------------------------------------------------------------ MAGAZINE
issues = [('mag1', 'Mar 2027', 'The Alphas'), ('mag2', 'Jun 2027', 'Ideas Stage'), ('mag3', 'Sep 2027', 'Brands Built'), ('mag4', 'Dec 2027', 'Year of AI')]
secs = [('Cover Story', 'One leader, one long conversation'), ('Creator Files', 'Ten creators from the network'), ('Brand Desk', 'Two CXO interviews'),
        ('AI Lab', 'Our own prototypes and pilots'), ('Campus Creators', 'Student work and briefs'), ('Data Room', 'Numbers from our events')]
books = ''.join(f'<div class="bk rv" style="--d:{i};--h:{h}px;--c:{c}"><span>CoE · DM&amp;AI</span><b>Coming soon</b></div>' for i, (h, c) in enumerate([(230, '#7E1915'), (250, '#E5322D'), (215, '#17171A'), (240, '#B3221E')]))
add(sec('magazine', 'Publications · Influencia Digital and upcoming books', 'Every partner, creator and student,|in print.', '',
        f'''<div class="covers">{''.join(f'<figure class="cv rv" style="--d:{i}">{img(p, t)}<figcaption><b>{t}</b><span>{m}</span></figcaption></figure>' for i, (p, m, t) in enumerate(issues))}</div>
<div class="g4 bst">{''.join(f'<div class="card bs rv" style="--d:{i}"><b>{num(a)}</b><span>{b}</span></div>' for i, (a, b) in enumerate([('4', 'issues: Mar, Jun, Sep, Dec'), ('40', 'creators featured'), ('8', 'CXO interviews'), ('12', 'podcast episodes, one a month')]))}</div>
<div class="g2 magb"><div class="card pc rv"><p class="lbl">Six sections in every issue</p>{''.join(f'<div class="secr"><b>{a}</b><span>{b}</span></div>' for a, b in secs)}</div>
<div class="card pc rv"><p class="lbl">Recorded once. Published four times.</p><div class="flow">{''.join(f'<span>{x}</span>' for x in ['Invite', 'Record', 'Go live', 'Publish', 'Cut'])}</div>
<p>Long read in the issue, a video podcast, Instagram and LinkedIn Lives hosted by students, then reels and carousels across the month.</p>
<p class="fs">Publisher and owner: <b>Sameep Kaur Gill</b> · made at CoE-DMAI · student editors from the Earn While You Learn Studio. Cover lines are working titles.</p></div></div>
<div class="books"><div class="bks">{books}</div><div class="bkt rv"><p class="first lt"><span>★</span>Upcoming</p><h3>Books by the CoE, to be launched soon</h3><p>The CoE is publishing its own books, drawn from eight months of real events, client work and creator programmes. Titles and launch dates will be announced soon.</p></div></div>''', 'dark'))

# ------------------------------------------------------------ PEOPLE
pods = [('Web &amp; SEO', 6), ('Content &amp; Social', 8), ('Design &amp; Video', 7), ('Product', 8), ('Sales &amp; Clients', 8), ('Events &amp; Schools', 8)]
add(sec('people', 'People and structure · from January 2027', 'Students deliver.|Faculty guide.', 'The CoE runs like a real agency: every project is delivered by students, supervised by faculty mentors.',
        f'''<div class="peo"><div><div class="g2">{''.join(f'<div class="card bs rv" style="--d:{i}"><b>{num(a)}</b><span>{b}</span></div>' for i, (a, b) in enumerate([('45', 'students on live projects: 15 MBA + 30 BBA'), ('3', 'faculty mentors guiding the pods')]))}</div>
<p class="lbl rv" style="margin-top:18px">Six delivery pods</p><div class="pods">{''.join(f'<div class="rv" style="--d:{i%3}"><span>{a}</span><b>{b}</b></div>' for i, (a, b) in enumerate(pods))}</div></div>
<div class="peor"><div class="card pc rv"><p class="lbl">Career ladder</p><div class="ladder">{''.join(f'<span class="{"on" if i==3 else ""}">{x}</span>' for i, x in enumerate(['Associate', 'Senior Associate', 'Pod Lead', 'Project Manager']))}</div><p>Three student project managers (1 MBA, 2 BBA) keep every workstream on time.</p></div>
<div class="card st rv">{ic('award')}<div><h3>Internship certificates, earned not given</h3><p>Issued by Xperiia after 8+ weeks, 120+ hours and two shipped deliverables, with mentor sign-off.</p></div></div>
<div class="card st rv">{ic('school')}<div><h3>School outreach for admissions</h3><p>Free “AI and the Creator Economy” workshops in 12 schools, reaching about 1,500 Class 11–12 students.</p></div></div></div></div>'''))


# ------------------------------------------------------------ CALENDAR
qs = [('Q1', 'January – March', [
        ('5 Jan', 'Apexathon 2027 · “Unboxing”', 'Theme, problem statements and prizes revealed; national registrations open on Unstop', 1),
        ('12 Jan · National Youth Day', 'IIP new cohort launch', 'Creator screening, induction and a mentor for every creator', 0),
        ('27 Jan', 'Creator X · first batch', 'The 12-week influencer certification opens to CU students and external learners', 1),
        ('Jan–Mar', 'Influencia Juniors', 'A reel league for Class 11–12 students from 12 schools, finale on campus', 1),
        ('13 Feb · World Radio Day', 'CoE Podcast launch', 'Live episode with a creator and an industry leader, then a monthly series', 1),
        ('16–18 Feb', 'Apexathon 2027', 'National Data Science and AI hackathon: 50 teams on campus, with AIM and UIC', 1),
        ('Feb', 'AdSprint 2.0', 'National · real brand briefs on AdVerse, our own ad simulator', 1),
        ('8 Mar · Women’s Day', 'Women Creators Meet', 'Women creators on personal branding, online safety and monetisation', 1),
        ('15 Mar · Consumer Rights Day', 'Responsible Influencing Workshop', 'Disclosure norms, consumer protection and ethical use of AI content', 1),
        ('Mar', 'Brand Brawl', '10 Tricity businesses rebuilt in 48 hours, re-measured at day 30', 1),
        ('26 Mar', 'Creator Marathon 2027', 'Live brand briefs, AI tools and an industry jury', 0)]),
      ('Q2', 'April – June', [
        ('9 Apr', 'IIP Demo Day', 'Creators present their growth and brand work to brands and agencies', 0),
        ('Apr', 'TEDx edition at APEX', 'Planned with the TEDxChandigarhUniversity licence team', 1),
        ('Quarterly', 'APEX Ideas Stage', 'Short talks by industry leaders, creators and students', 0)]),
      ('Q3', 'July – September', [
        ('Jul–Sep', 'Creator X · batch 2', 'Second batch of the influencer certification', 1),
        ('Quarterly', 'APEX Ideas Stage', 'Speakers from the Board, Council and students', 0)]),
      ('Q4', 'October – December', [
        ('Nov', 'Influencia 4.0', '“Alphas: Leading the Future”, built on the Influencia 3.0 network', 0),
        ('Nov', 'Casebook Vol. 1 launch', 'Industry casebook unveiled on the Influencia stage', 1)])]
add(sec('calendar', 'All events · 2027', 'Every event of 2027.|One calendar.', 'Eleven events in the first quarter alone, from Apexathon to Creator Marathon 2027. Red marks what is new in 2027.',
        '<div class="cal2">' + ''.join(f'<div class="qrow"><div class="qh rv"><b>{q}</b><span>{r} · {len(e)} events</span></div><div class="qev">' + ''.join(f'<div class="ev rv {"new" if n else ""}" style="--d:{j%4}"><small>{m}</small><b>{t}</b><span>{d}</span></div>' for j, (m, t, d, n) in enumerate(e)) + '</div></div>' for q, r, e in qs) + '</div>'
        '<p class="note">Plus Influencia Digital, a quarterly creator-economy magazine: March, June, September, December. Dates are proposed and subject to university approval.</p>'))

# ------------------------------------------------------------ SIDES + MARCH
sides = [('grad', 'Students', [('250', 'on paid or credit live work'), ('150', 'live industry projects for their portfolios'), ('20', 'published case studies with their names as co-authors')]),
         ('spark', 'The CoE', [('135+', 'MoU partners delivering, each one scored'), ('12 + 16', 'Advisory Board and Council seats'), ('4 · 12', 'magazine issues · podcast episodes')]),
         ('school', 'Chandigarh University', [('135+', 'MoUs with measured output, ready as accreditation evidence'), ('2', 'national stages: TEDx at APEX and Influencia 4.0'), ('199', 'creators in the university’s creator network')])]
add(sec('sides', '2027 · what this adds up to', 'What each side|gets.', '',
        '<div class="g3">' + ''.join(f'<div class="card pc side rv" style="--d:{k}"><div class="sh">{ic(i)}<h3>{t}</h3></div>' + ''.join(f'<div class="si2"><b>{num(n)}</b><span>{l}</span></div>' for n, l in items) + '</div>' for k, (i, t, items) in enumerate(sides)) + '</div>'
        '<p class="note">2027 figures are targets, reviewed at each quarterly Advisory Board meeting.</p>', 'tint'))
tg = [('₹10L', 'projected business in 90 days, building to ₹2.5L recurring a month'), ('45', 'MBA and BBA students shipping live projects'), ('200', 'creators on Ripplr, 60 of them IIP-trained'),
      ('1,500', 'Class 11–12 students reached in 12 schools'), ('3', 'new signature events in 2027'), ('1,500', 'organic website visits a month across CoE, Xperiia and Hallmark')]
steps = [('January', 'Set up', 'Students back 5 Jan · pods formed · first scorecard'), ('February', 'Launch', 'New CoE website · AdSprint 2.0 · first retainers'), ('March', 'Scale', 'Brand Brawl · 200 creators · 90-day review')]
add(sec('march', 'First 90 days · by 31 March 2027', 'What we will deliver|by March.', '',
        '<div class="g3 col3">' + ''.join(f'<div class="card bs rv" style="--d:{i%3}"><b>{num(n)}</b><span>{l}</span></div>' for i, (n, l) in enumerate(tg)) + '</div>'
        '<div class="g3 msteps">' + ''.join(f'<div class="rv" style="--d:{i}"><b>{a} · {b}</b><span>{c}</span></div>' for i, (a, b, c) in enumerate(steps)) + '</div><p class="note">Targets are projections, reviewed every month.</p>'))


# ------------------------------------------------------------ SECTION DOTS (fixed, right side)
H[:] = H[:GATE_END]
for sid, lab, nv, t, sl in DECK:
    add(f'<section class="band pdf" id="{sid}" aria-label="{t}"><div class="pdfs"><template shadowrootmode="open"><link rel="stylesheet" href="deck/deck2.css"><style>:host{{display:block;width:960px;height:476px;overflow:hidden;font-family:Inter,sans-serif;color:#17171A;font-size:11px;line-height:1.45;text-align:left}} .s{{margin-top:-64px}} .hd{{visibility:hidden}}</style>{sl}</template></div></section>')
dotl = [('top', 'Cover'), ('gate', 'What the CoE has delivered')] + [(i, t) for i, l, nv, t, h in DECK] + [('end', 'Thank you')]
add('<nav class="dots" aria-label="Sections">' + ''.join(f'<a href="#{a}" aria-label="{b}"><span>{b}</span></a>' for a, b in dotl) + '</nav>')
add('''<footer class="foot" id="end"><div class="wrap"><img src="img/coe.png" alt="Centre of Excellence logo"><h2>Thank you</h2><p>Centre of Excellence in Digital Marketing &amp; AI · Chandigarh University</p><a href="https://coe.xperiia.com">coe.xperiia.com</a></div></footer>''')

css = open(os.path.join(W, 'site.css')).read()
js = open(os.path.join(W, 'site.js')).read()
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CoE-DMAI progress and 2027 roadmap</title>
<meta name="claude:search" content="A scrolling, animated web presentation of a university Centre of Excellence in Digital Marketing and AI: eight months of events, programmes, client work and student-page reach, then a 2027 roadmap with an advisory board, MoU plan, magazine and events calendar. Red, maroon and off-white with photo bands, counters and animated charts. Also a progress report, annual review or scrollytelling deck.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{"".join(H)}<script>{{{js}}}</script></body></html>'''
open(os.path.join(W, 'index.html'), 'w').write(html)
print('ok', len(html))
