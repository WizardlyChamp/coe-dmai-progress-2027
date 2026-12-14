#!/usr/bin/env python3
"""Builds the refined CoE DM&AI progress deck (HTML -> PDF via headless Chrome)."""
import subprocess, os
W = os.path.dirname(os.path.abspath(__file__))

IC = {
 'cal': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M9 16l2 2 4-4"/>',
 'users': '<circle cx="9" cy="7" r="4"/><path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2M16 3.13a4 4 0 0 1 0 7.75M21 21v-2a4 4 0 0 0-3-3.85"/>',
 'hand': '<path d="M11 17l2 2a1 1 0 1 0 3-3"/><path d="M14 14l2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="M21 3l1 11h-2M3 3L2 14l6.5 6.5a1 1 0 1 0 3-3M3 4h8"/>',
 'eye': '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
 'rupee': '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3a5 5 0 0 0 0-10"/>',
 'grad': '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 'check': '<circle cx="12" cy="12" r="10"/><path d="M8 12l3 3 5-6"/>',
 'spark': '<path d="M12 3l1.9 5.8L20 11l-6.1 2.2L12 19l-1.9-5.8L4 11l6.1-2.2z"/>',
 'phone': '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
 'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 'bulb': '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
 'brief': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>',
 'mic': '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/>',
 'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 'award': '<circle cx="12" cy="8" r="6"/><path d="M15.5 13.5L17 22l-5-3-5 3 1.5-8.5"/>',
 'cpu': '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4"/>',
 'school': '<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(n, size=None):
    st = f' style="width:{size}px;height:{size}px"' if size else ''
    return f'<div class="ic"{st}><svg viewBox="0 0 24 24">{IC[n]}</svg></div>'
def svg(n, w=14, color='var(--red)'):
    return f'<svg viewBox="0 0 24 24" style="width:{w}px;height:{w}px;stroke:{color};fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none">{IC[n]}</svg>'

import json
CURVES = json.load(open(os.path.join(W, 'curves.json')))
BASE = {'coe': (706, 556), 'iip': (706, 556), 'upvibes': (706, 556), 'zindagi': (678, 541), 'ladlee': (678, 541), 'south': (678, 541), 'zindagi30': (1730, 1480)}
def spark(key, w, h, color='#B3221E', uid=''):
    pts = CURVES[key]; base, top = BASE[key]
    x0, x1 = pts[0][0], pts[-1][0]
    P = [((x - x0) / (x1 - x0) * w, h - (base - y) / (base - top) * (h - 4) - 2) for x, y in pts[::2]]
    line = ' '.join(f'{x:.1f},{y:.1f}' for x, y in P)
    area = f'0,{h} ' + line + f' {w},{h}'
    gid = f'g{key}{uid}'
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{color}" stop-opacity=".28"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient></defs>'
            f'<polygon points="{area}" fill="url(#{gid})"/><polyline points="{line}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linejoin="round"/></svg>')

PAGES = []
def slide(body, cls='', foot='', header=True):
    n = len(PAGES) + 1
    hd = ('<div class="hd"><img class="l" src="assets/coe_d.png"><img class="r" src="assets/cu_real.png"></div>' if header else '')
    ft = f'<div class="ft"><span>{foot}</span><span>Centre of Excellence in Digital Marketing &amp; AI · Chandigarh University &nbsp;<b>{n:02d}</b></span></div>' if n > 1 else ''
    PAGES.append(f'<section class="s {cls}">{hd}{body}{ft}</section>')

def head(k, t, sub=''):
    return f'<div class="k">{k}</div><h1>{t}</h1>' + (f'<div class="sub">{sub}</div>' if sub else '')
def photo(src, w, h, cap='', style=''):
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div style="width:{w}px;{style}"><div class="photo" style="width:{w}px;height:{h}px"><img src="ph/{src}.jpg"></div>{c}</div>'
def stat(n, l, size=26, w=None, cls='card tc', pad='12px 14px'):
    ww = f'width:{w}px;' if w else 'flex:1;'
    return f'<div class="{cls}" style="{ww}padding:{pad}"><div class="num" style="font-size:{size}px">{n}</div><div class="lab">{l}</div></div>'

# ---------------------------------------------------------------- 01 COVER
slide(f'''
<div style="position:absolute;left:64px;top:118px;width:440px">
  <div class="k">Progress Report · February – December 2026</div>
  <div class="F" style="font-weight:600;font-size:44px;line-height:1.05;letter-spacing:-.015em;margin-top:14px">Centre of Excellence in Digital Marketing&nbsp;&amp;&nbsp;AI</div>
  <div class="F" style="font-weight:600;font-size:17px;color:var(--red);margin-top:14px">India’s First Centre of Excellence in Digital Marketing &amp; AI</div>
  <div style="width:56px;height:3px;background:var(--red2);margin:22px 0 18px"></div>
  <div style="font-size:12.5px;color:var(--mute);line-height:1.55">Eight months of events, programmes, client work and digital reach, and the roadmap that takes the CoE into 2027.</div>
  <div style="margin-top:26px;font-size:9.5px;letter-spacing:.14em;font-weight:600;color:var(--ink)">CHANDIGARH UNIVERSITY · APEX INSTITUTE OF MANAGEMENT</div>
</div>
<div style="position:absolute;left:540px;top:96px;width:356px;display:grid;grid-template-columns:1fr 1fr;gap:8px">
  <div class="photo" style="height:150px;grid-column:span 2"><img src="ph/inf3_hall.jpg" style="object-position:center 60%"></div>
  <div class="photo" style="height:118px"><img src="ph/creatorx.jpg"></div>
  <div class="photo" style="height:118px"><img src="ph/cm_shopsy.jpg"></div>
  <div class="photo" style="height:118px"><img src="ph/sandhu.jpg"></div>
  <div class="photo" style="height:118px"><img src="ph/aiaction.jpg"></div>
</div>
''')

# ---------------------------------------------------------------- 02 STORY
parts = [
 ('01', 'What we delivered', 'Eleven projects in eight months: flagship events, learning sessions and two new programmes.', 'Pages 03 – 15'),
 ('02', 'Proof of impact', 'Client engagements worth ₹5.18 lakh and a student-page network reaching 1.5M+ views a month.', 'Pages 16 – 19'),
 ('03', 'What’s next in 2027', 'Schbang certifications, IIP × Ripplr, our AI products, the Board of Advisory, MoUs turned into live work and a year of events.', 'Pages 20 – 37'),
]
cards = ''.join(f'''<div class="card tc" style="flex:1;padding:22px 20px 18px;height:270px;display:flex;flex-direction:column">
  <div class="num" style="font-size:52px">{a}</div>
  <div class="F" style="font-weight:600;font-size:19px;margin-top:16px">{b}</div>
  <div style="font-size:12.5px;color:var(--mute);margin-top:10px;line-height:1.5">{c}</div>
  <div style="margin-top:auto" class="tag">{d}</div></div>''' for a, b, c, d in parts)
slide(f'''<div class="bd">{head('This report', 'Three Parts. One Story.', 'What the CoE has delivered since February, the proof that it is working, and what comes next.')}
<div class="row" style="margin-top:28px;gap:16px">{cards}</div></div>''', foot='Overview')

# ---------------------------------------------------------------- 03 FRAMEWORK
pillars = [
 ('bulb', 'Research & Thought Leadership', 'Original insight on digital marketing and AI.', 'RESEARCH'),
 ('brief', 'Projects & Consultancy', 'Real client work that doubles as live cases.', 'CLIENTS'),
 ('grad', 'Training & Capacity Building', 'Future-ready skills for students and professionals.', 'aiaction'),
 ('spark', 'Experience & Innovation', 'Events and showcases where ideas come alive.', 'creatorx'),
]
covers = ''.join(f'<img src="ph/mag{i}.jpg" style="position:absolute;top:{14+abs(i-2.5)*6:.0f}px;left:{14+(i-1)*44}px;height:118px;border-radius:4px;box-shadow:0 4px 10px rgba(0,0,0,.35);transform:rotate({(i-2.5)*5:.0f}deg)">' for i in (1, 2, 3, 4))
clogo = ''.join(f'<div style="background:#fff;border-radius:6px;height:42px;display:flex;align-items:center;justify-content:center;padding:6px"><img src="{p}" style="max-height:28px;max-width:90%;object-fit:contain"></div>' for p in ['assets/millipixel.png', 'assets/skilllab.png', 'assets/yellowstone.png', 'assets/brands/swiggy.png'])
PILLAR_VIS = {
 'RESEARCH': f'<div style="position:absolute;inset:0;background:var(--maroon)">{covers}<div style="position:absolute;left:10px;bottom:6px;font-size:8px;color:#F6B8AE;font-weight:700;letter-spacing:.1em">INFLUENCIA DIGITAL · CASEBOOK</div></div>',
 'CLIENTS': f'<div style="position:absolute;inset:0;background:var(--maroon);padding:12px 12px 0"><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">{clogo}</div><div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:9px;color:#fff"><span class="F" style="font-weight:700;font-size:20px">₹5,18,000</span><span style="font-size:8.5px;opacity:.8">9 clients · 10 engagements</span></div></div>',
}
pc = ''
for i, (icn, t, d, ph) in enumerate(pillars):
    arrow = f'<div style="position:absolute;right:-17px;top:83px;width:22px;height:22px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center;z-index:2">{svg("arrow", 12, "#fff")}</div>' if i < 3 else ''
    pc += f"""<div class="card" style="flex:1;height:306px">
    <div style="height:152px;border-radius:8px 8px 0 0;overflow:hidden;position:relative">{PILLAR_VIS.get(ph, f'<img src="ph/{ph}.jpg" style="width:100%;height:100%;object-fit:cover">')}<div style="position:absolute;left:12px;bottom:-1px;transform:translateY(50%)"></div></div>
    <div style="height:3px;background:var(--red)"></div>
    <div style="padding:14px 15px">{ic(icn, 32)}
    <div class="tag" style="margin-top:10px;color:#9a9aa0">Pillar 0{i+1}</div>
    <div class="F" style="font-weight:600;font-size:15px;margin-top:3px;line-height:1.2">{t}</div>
    <div style="font-size:10.5px;color:var(--mute);margin-top:6px">{d}</div></div>{arrow}</div>"""
slide(f"""<div class="bd">{head('CoE framework', 'Four Pillars. One Closed Loop.', 'Research shapes client work, client work becomes teaching, and teaching comes alive on stage. Then the loop starts again.')}
<div class="row" style="margin-top:18px;gap:12px">{pc}</div>
</div>""", foot='Who we are')

# ---------------------------------------------------------------- 04 NUMBERS (dark)
EVENT_VIEWS = '150M+'
EVENT_BREAK = [('Influencia 3.0 · combined reach', '148M+'), ('World Influencer Day · combined reach', '2.5M+'), ('Creator Marathon · reel views', '2.14M')]
nums = [
 ('cal', '11', 'major national &amp; international projects delivered'),
 ('users', '900+', 'students trained or engaged'),
 ('hand', '160', 'MoUs signed with creators'),
 ('rupee', '₹5.18L', 'client work from 9 clients'),
 ('phone', '1.5M+', 'monthly views on our student pages'),
 ('grad', '80+', 'MBA – AI for Business admissions'),
]
tiles = ''.join(f"""<div class="dk" style="padding:11px 13px">
 <div style="display:flex;align-items:center;gap:9px">{ic(i, 26)}<div class="F" style="font-weight:600;font-size:25px;line-height:1">{n}</div></div>
 <div style="font-size:10px;color:rgba(255,255,255,.85);margin-top:7px;line-height:1.35">{l}</div></div>""" for i, n, l in nums)
brk = ''.join(f'<div style="display:flex;justify-content:space-between;font-size:10.5px;padding:5px 0;border-top:1px solid rgba(255,255,255,.18)"><span>{a}</span><b>{b}</b></div>' for a, b in EVENT_BREAK)
strip = ''.join(f'<div class="photo" style="flex:1;height:92px;border:2px solid rgba(255,255,255,.2)"><img src="ph/{p}.jpg"></div>' for p in ['adsprint', 'cm1', 'paatil', 'creatorx', 'inf2'])
slide(f"""<div class="bd">{head('Eight months in numbers · 2026', 'Community Building. Thought Leadership. New Knowledge Creation.', 'From the February launch to December 2026, every planned project was delivered.').replace('<h1>', '<h1 style="font-size:25px">')}
<div class="row" style="margin-top:14px;gap:12px">
 <div style="width:250px;background:#fff;color:var(--ink);border-radius:8px;padding:14px 16px;border-top:4px solid var(--red2)">
  <div class="tag">Combined event reach</div>
  <div class="F" style="font-weight:700;font-size:44px;line-height:1;color:var(--red);margin-top:6px">{EVENT_VIEWS}</div>
  <div style="font-size:10px;color:var(--mute);margin-top:4px;margin-bottom:6px">audience reached by our flagship events</div>
  <div style="color:var(--ink)">{brk.replace('rgba(255,255,255,.18)', 'var(--line)')}</div>
 </div>
 <div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:10px">{tiles}</div>
</div>
<div class="row" style="margin-top:12px;gap:8px">{strip}</div>
</div>""", cls='dark', foot='Part 01 · What we delivered')

# ---------------------------------------------------------------- 06 AD SPRINT
slide(f'''<div class="bd">{head('Event highlight · 21–22 February 2026', 'APEX Ad Sprint: 24-Hour AI Marketing Hackathon')}
<div class="row" style="margin-top:18px;gap:22px">{photo('adsprint', 470, 330)}
<div style="flex:1">
 <div class="row">{stat('₹1 Cr', 'worth of certifications', 24)}{stat('₹3L', 'cash prizes', 24)}</div>
 <ul class="b" style="margin-top:18px">
  <li>Billed as India’s first 24-hour agentic-AI-driven digital marketing hackathon.</li>
  <li>Students built, ran and optimised real campaigns in an AI-powered simulation (SimBound).</li>
  <li>Real problem statements from startups and industry partners.</li>
  <li>Held during AI Fest and InnovFest, starting on the day the CoE was launched.</li></ul>
 <div class="card" style="padding:12px 14px;margin-top:12px;border-left:3px solid var(--red2)"><div class="tag">Next</div><div style="font-size:10.5px;margin-top:3px">AdSprint 2.0 returns in February 2027 on <b>AdVerse</b>, our own ad simulation platform.</div></div>
</div></div></div>''', foot='Part 01 · Flagship events')

# ---------------------------------------------------------------- 07 LEARNING SESSIONS
def sess(img, date, title, n, l, who, role, pts):
    li = ''.join(f'<li>{p}</li>' for p in pts)
    return f'''<div class="card" style="flex:1;overflow:hidden">
    <div style="height:170px"><img src="ph/{img}.jpg" style="width:100%;height:100%;object-fit:cover"></div>
    <div style="padding:14px 16px">
      <div style="display:flex;justify-content:space-between;align-items:center"><span class="tag">{date}</span><span class="num" style="font-size:20px">{n} <span style="font-family:Inter;font-size:10px;color:var(--mute);font-weight:500">{l}</span></span></div>
      <div class="F" style="font-weight:600;font-size:16px;margin-top:4px">{title}</div>
      <div style="font-size:10px;margin-top:4px"><b>{who}</b> <span style="color:var(--mute)">· {role}</span></div>
      <ul class="b" style="margin-top:8px">{li}</ul></div></div>'''
slide(f'''<div class="bd">{head('Learning sessions · March and April 2026', 'Globally Acclaimed Experts in the Classroom')}
<div class="row" style="margin-top:16px;gap:16px">
{sess('masterclass', '28 March 2026', 'Masterclass: Content Marketing', '80+', 'trained', 'Ojasvi Barotia (BEXO Technologies) and creator Dhruv', 'speakers', ['Content strategy, storytelling and formats.', 'Open to all CU students; speakers felicitated by the CoE.'])}
{sess('aiaction', '15 April 2026', 'AI in Action: Design to Deployment', '100+', 'trained', 'Shayak Mazumder', 'Founder, Adya.ai', ['How AI agents are built and taken to real-world deployment.', 'Open to all CU students.'])}
</div></div>''', foot='Part 01 · Learning sessions')

# ---------------------------------------------------------------- 08 INFLUENCIA 2.0
slide(f'''<div class="bd">{head('Event highlight · 17 April 2026 · zero-cost event, no influencer was paid', 'Influencia 2.0: Honouring Influencers')}
<div class="row" style="margin-top:18px;gap:22px">{photo('inf2', 470, 330)}
<div style="flex:1">
 <div class="row">{stat('25', 'MoUs signed with creators', 26)}{stat('25+', 'creators participated', 26)}</div>
 <div class="tag" style="margin-top:16px">Chief guest</div><div style="font-size:10.5px;margin-top:2px">Mr. Anurag Dixit, Senior Editor &amp; Anchor, News Nation</div>
 <div class="tag" style="margin-top:12px">Featured personalities</div><div style="font-size:10.5px;margin-top:2px">Munish Sahni · Sam Narula · Nischay Ralhan · Dr. Vegaas Singh</div>
 <div class="tag" style="margin-top:12px">On the day</div>
 <ul class="b" style="margin-top:4px"><li>Masterclass, award ceremony and panel discussion</li><li>MoU signing with self-built influencers</li><li>Influencer Arena with an AI Makeup Studio and AI Creator Zone</li></ul>
</div></div></div>''', foot='Part 01 · Flagship events')

# ---------------------------------------------------------------- 09 PROGRAMMES
def prog(date, title, n, l, pts, tagline):
    li = ''.join(f'<li>{p}</li>' for p in pts)
    return f'''<div class="card tc" style="flex:1;padding:18px 20px;height:330px;display:flex;flex-direction:column">
    <span class="pill" style="align-self:flex-start">{date}</span>
    <div class="F" style="font-weight:600;font-size:20px;margin-top:10px">{title}</div>
    <div style="font-size:10.5px;color:var(--mute);margin-top:4px">{tagline}</div>
    <div style="background:var(--tint);border-radius:8px;padding:12px 14px;margin:14px 0;display:flex;align-items:baseline;gap:8px"><span class="num" style="font-size:30px">{n}</span><span style="font-size:10.5px;color:var(--ink)">{l}</span></div>
    <ul class="b">{li}</ul></div>'''
slide(f'''<div class="bd">{head('Programmes launched · May and July 2026', 'Two Programmes That Build Talent')}
<div class="row" style="margin-top:18px;gap:14px">
<div style="width:200px;display:flex;flex-direction:column;gap:8px">{photo('cm_upgrad', 200, 160, 'IIP creators on stage')}{photo('cm_shopsy', 200, 140, 'IIP creators at a brand day')}</div>
{prog('20 May 2026 · India’s first', 'Influencer Incubation Program', '500+', 'registrations from students and faculty', ['Grows potential influencers: scripting, shooting, growth and brand deals.', 'Free Profile Lab audit scores any Instagram profile out of 100.', 'IIP talent ran two paid Swiggy campaigns.'], 'IIP · the CoE’s creator incubator')}
{prog('July 2026', 'MBA – AI for Business', '80+', 'admissions in the first intake', ['An MBA specialisation that integrates AI into business strategy.', 'First intake joined for the 2026–27 session.', 'Students work on CoE live projects alongside their coursework.'], 'A new specialisation at Apex Institute of Management')}
</div></div>''', foot='Part 01 · Programmes')

# ---------------------------------------------------------------- 10 CREATOR MARATHON
slide(f'''<div class="bd">{head('Event highlight · 8–12 September 2026 · trending on Google and Meta AI', 'World’s First Creator Marathon: Five Brands in Five Days')}
<div class="row" style="margin-top:16px;gap:22px">
<div style="flex:1">
 <div style="font-size:11.5px;line-height:1.55">Each day had one brand, one product and one brief. Creators collected the product, got the brief, and had <b>24 hours</b> to make, post and submit a reel.</div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px">
  {stat('692', 'reels submitted', 24)}{stat('2.14M', 'confirmed views', 24)}{stat('695', 'creators registered', 24)}
  {stat('1,315', 'product units sent by brands', 24)}{stat('24,489', 'likes, plus 5,778 comments', 24)}{stat('76', 'creators finished all five days', 24)}
 </div>
 <div style="font-size:9.5px;color:var(--mute);margin-top:12px">Built and run by the CoE and Xperiia Digital AI LLP with Apex Institute of Management, on a platform the CoE built itself.</div>
</div>
<div style="width:330px;display:flex;flex-direction:column;gap:10px">{photo('cm1', 330, 158)}{photo('cm2', 330, 158)}</div>
</div></div>''', foot='Part 01 · Flagship events')

# ---------------------------------------------------------------- 11 CM DAY BY DAY
rows = [('Day 1', '8 Sep', 'BBLUNT', 'Salon Secret Hair Colour', '140', '7,97,000'),
        ('Day 2', '9 Sep', 'Shopsy', 'Perfume, face wash, ubtan', '133', '3,33,500'),
        ('Day 3', '10 Sep', 'upGrad Rise', '₹999 gift voucher', '111', '2,86,000'),
        ('Day 4', '11 Sep', 'Aqualogica', 'Serum and sunscreen', '206', '6,36,600'),
        ('Day 5', '12 Sep', 'Charmacy Milano', 'Glow drip, blush drip, lip balm', '102', '87,100')]
tr = ''.join(f'<tr><td>{a}</td><td>{b}</td><td><b>{c}</b></td><td>{d}</td><td class="r">{e}</td><td class="r">{f}</td></tr>' for a, b, c, d, e, f in rows)
slide(f'''<div class="bd">{head('Creator Marathon · How it worked', 'Five Real Brands. Real Results.')}
<div class="row" style="margin-top:14px;gap:18px">
<div style="flex:1"><div class="card" style="overflow:hidden"><table class="tbl"><tr><th>Day</th><th>Date</th><th>Brand</th><th>Product</th><th class="r">Reels</th><th class="r">Views</th></tr>{tr}
<tr class="tot"><td>Total</td><td></td><td>5 brands</td><td>1,315 product units sent</td><td class="r">692</td><td class="r">21,40,200</td></tr></table></div>
<div class="row" style="margin-top:12px;gap:8px">
 <div class="card" style="flex:1;padding:9px 11px"><div class="num" style="font-size:16px">11:00 am</div><div class="lab">product collected</div></div>
 <div class="card" style="flex:1;padding:9px 11px"><div class="num" style="font-size:16px">6:00 pm</div><div class="lab">brief unlocked</div></div>
 <div class="card" style="flex:1;padding:9px 11px"><div class="num" style="font-size:16px">24 hrs</div><div class="lab">to make and post</div></div>
 <div class="card" style="flex:1;padding:9px 11px"><div class="num" style="font-size:16px">8 tags</div><div class="lab">in every reel</div></div></div>
</div>
<div style="width:250px;display:flex;flex-direction:column;gap:8px">{photo('cm_shopsy', 250, 104, 'Creators at the Shopsy day backdrop')}{photo('cm_upgrad', 250, 104, 'Faculty and guests on the upGrad Rise day')}</div>
</div></div>''', foot='Part 01 · Flagship events · coe.xperiia.com/creator-marathon.php')

# ---------------------------------------------------------------- 12 INFLUENCIA 3.0
slide(f'''<div class="bd">{head('Event highlight · 17 November 2026 · biggest creator gathering in the country · no influencer was paid', 'Influencia 3.0: 200+ Creators. One Promise to India.', 'Creators’ Resolution &amp; Honour Ceremony · Powered by Omjee Group · Media partner PTC Punjabi')}
<div class="row" style="margin-top:12px;gap:16px">
<div style="width:470px">
 <div class="photo" style="height:228px"><img src="ph/inf3_hall.jpg" style="object-position:center 55%"></div>
 <div class="row" style="margin-top:10px;gap:8px">{stat('200+', 'creators on one stage', 26, pad='10px 12px')}{stat('148M+', 'combined reach', 26, pad='10px 12px')}{stat('135', 'MoUs signed', 26, pad='10px 12px')}</div>
</div>
<div class="card" style="flex:1;background:var(--maroon);color:#fff;padding:14px 16px">
 <div class="tag" style="color:#F6B8AE">On the day</div>
 <ul class="b" style="margin-top:5px">{''.join(f'<li style="color:#fff;margin-bottom:4px">{x}</li>' for x in ['Creator X launched by the chief guest', 'Influencia trophy across eight themes', 'Meta masterclass by Sakshi Golhar', 'Panel: influence that builds a nation', 'Creators’ Sankalp: six promises to India', 'Punjabi folk, dance and live music'])}</ul>
 <div class="tag" style="color:#F6B8AE;margin-top:8px">Chief guest</div><div style="font-size:10.5px;margin-top:2px">Shri C. R. Paatil, Union Minister of Jal Shakti</div>
 <div class="tag" style="color:#F6B8AE;margin-top:8px">Chancellor</div><div style="font-size:10.5px;margin-top:2px">S. Satnam Singh Sandhu, Chancellor, Chandigarh University · Member of Parliament, Rajya Sabha</div>
 <div class="tag" style="color:#F6B8AE;margin-top:8px">In the news</div><div style="font-size:9.5px;margin-top:2px;opacity:.9">IANS · PTC Punjabi · Ajit Samachar · Rozana Spokesman · Living India News · News State · Riyasat News</div>
</div></div></div>''', foot='Part 01 · Flagship events · xperiia.com/influencia3.0')

# ---------------------------------------------------------------- 13 INFLUENCIA 3.0 PICTURES
quotes = [('“Dad, sell the land. I want to study here.”', 'Sukhmanjot Singh', '@isukhdhumi'),
          ('“In my next life, I’m taking admission right here.”', 'Gurinderpal Singh Brar', '@brar_sarawan_aala'),
          ('“For the first time, on any campus, I felt this proud.”', 'Kafil Pardhan', 'President, Anti Drug Federation Punjab')]
qq = ''.join(f'<div class="card" style="flex:1;padding:12px 14px;border-left:4px solid var(--red2)"><div class="F" style="font-weight:600;font-size:13.5px;line-height:1.3">{q}</div><div style="font-size:9.5px;margin-top:6px"><b>{n}</b> <span style="color:var(--mute)">· {h}</span></div></div>' for q, n, h in quotes)
pics = [('inf3_carpet', 'The red carpet'), ('paatil', 'Shri C. R. Paatil addresses the creators'), ('inf3_award', 'The Influencia trophy'), ('panel', 'Panel on using reach responsibly')]
g = photo('inf3_carpet', 200, 196, 'Creators walk in to cheering students') + '<div style="flex:1;display:grid;grid-template-columns:304px 304px;gap:8px 12px">' + ''.join(photo(s_, 304, 84, c) for s_, c in [('paatil', 'The chief guest addresses the creators'), ('inf3_award', 'The Influencia trophy on stage'), ('leaders', 'The leaders with the CoE team'), ('media', 'The leaders speak to the press')]) + '</div>'
slide(f'''<div class="bd">{head('Influencia 3.0 · In pictures and in their words', 'What the Creators Said')}
<div class="row" style="margin-top:12px;gap:10px">{qq}</div>
<div class="row" style="margin-top:12px;gap:12px">{g}</div></div>''', foot='Part 01 · Flagship events · Creator reels on xperiia.com/influencia3.0')

# ---------------------------------------------------------------- 14 CREATOR X
slide(f'''<div class="bd" style="top:84px">
<div class="row" style="gap:26px;align-items:flex-start">
<div style="flex:1;padding-top:4px">
 <div class="k">Launched 17 November 2026</div><h1>Creator X</h1>
 <div class="F" style="font-weight:600;font-size:15px;margin-top:8px;line-height:1.3">“Create responsibly.<br>Influence meaningfully.”</div>
 <div style="font-size:11px;margin-top:10px;opacity:.9">The CoE’s umbrella initiative for creators, with two launches:</div>
 <div class="card" style="padding:9px 14px;margin-top:10px;display:flex;gap:12px;align-items:center;color:var(--ink)">{ic('cpu', 32)}<div><div class="F" style="font-weight:600;font-size:13.5px">AI-Powered Creator Lab</div><div class="lab">Tools and studio support for student creators</div></div></div>
 <div class="card" style="padding:12px 14px;margin-top:8px;color:var(--ink)"><div style="display:flex;gap:12px;align-items:center">{ic('award', 32)}<div><div class="F" style="font-weight:600;font-size:13.5px">Certification Programme</div><div class="lab" style="margin-top:1px">India’s first university influencer certification</div></div></div>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:9px">{''.join(f'<div style="background:var(--tint);border-radius:6px;padding:6px 8px"><div class="num" style="font-size:17px">{n}</div><div class="lab" style="font-size:8.5px;margin-top:2px">{l}</div></div>' for n, l in [('12', 'weeks'), ('45', 'contact hours'), ('29', 'hours hands-on'), ('3', 'credits, proposed')])}</div>
 <div style="font-size:9.5px;color:var(--mute);margin-top:7px"><b style="color:var(--red)">First batch January 2027</b> · Certificate of Completion or Value Added Course</div></div>
 <div style="font-size:10px;margin-top:12px;opacity:.85">Unveiled on stage at Influencia 3.0 by Shri C. R. Paatil, Union Minister of Jal Shakti, and S. Satnam Singh Sandhu, Chancellor of Chandigarh University.</div>
</div>
<div class="photo" style="width:420px;height:400px;margin-top:4px;border:3px solid rgba(255,255,255,.25)"><img src="ph/creatorx.jpg"></div>
</div></div>''', cls='dark', foot='Part 01 · Flagship events')


# ---------------------------------------------------------------- 14b CREATOR X CERTIFICATION
cxf = [('12', 'weeks'), ('45', 'contact hours'), ('29', 'hours of hands-on practice'), ('3', 'credits (proposed)')]
cxu = [('Unit I · Weeks 1–3', 'Creator identity &amp; storytelling', 'Psychology of influence, India’s creator economy, niche and positioning, the profile as a storefront, hooks and scripting.'),
       ('Unit II · Weeks 4–7', 'Production, AI &amp; growth', 'On-camera presence, mobile production, editing, the AI creator toolkit, platform analytics and building an owned audience.'),
       ('Unit III · Weeks 8–10', 'The business of influence', 'ASCI and consumer-protection rules, income beyond brand deals, media kits and pricing, pitching, contracts, GST and repeat deals.'),
       ('Capstone · Weeks 11–12', 'Capstone clinic and Demo Day', 'Each learner presents a complete brand campaign and campaign report to a brand and industry jury.')]
cxr = [('Certification', 'External learners, working professionals and creators', 'Certificate of Completion'),
       ('Value Added Course', 'CU students', 'CU credit certificate')]
cf = ''.join(f'<div class="card tc" style="padding:6px 10px"><div class="num" style="font-size:20px">{a}</div><div class="lab" style="font-size:9px">{b}</div></div>' for a, b in cxf)
cu = ''.join(f'<div class="card" style="padding:9px 12px;border-left:3px solid var(--red)"><div class="tag" style="font-size:8px">{a}</div><div class="F" style="font-weight:600;font-size:13px;margin-top:2px">{b}</div><div class="lab" style="font-size:9px;margin-top:2px">{c}</div></div>' for a, b, c in cxu)
cr = ''.join(f'<div style="flex:1;border-top:2px solid var(--red);padding-top:6px"><div class="F" style="font-weight:600;font-size:12.5px">{a}</div><div class="lab" style="font-size:9px;margin-top:1px">{b}</div><div style="font-size:9px;font-weight:600;color:var(--red);margin-top:2px">{c}</div></div>' for a, b, c in cxr)
slide(f'''<div class="bd">{head('Certification programme · first batch January 2027', 'Creator X: India’s First University Influencer Certification', 'A 12-week course from the CoE that takes a learner from a first post to a paid, compliant brand partnership. Built on what we learned running IIP.')}
<div class="row" style="margin-top:10px;gap:14px;align-items:flex-start">
 <div style="width:290px;flex:none">
  <div class="photo" style="width:290px;height:104px"><img src="ph/creatorx.jpg"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:7px">{cf}</div>
  <div style="font-size:8.5px;color:var(--mute);margin-top:6px;line-height:1.35">Live evening classes online, recordings on the LMS, Demo Day in hybrid mode. No prerequisites: a smartphone and an Instagram or YouTube account.</div>
 </div>
 <div style="flex:1"><div style="display:grid;grid-template-columns:1fr 1fr;gap:7px">{cu}</div>
 <div class="tag" style="margin-top:10px">Two ways to take it</div><div class="row" style="margin-top:5px;gap:12px">{cr}</div></div>
</div>
</div>''', foot='Part 01 · Flagship events · 29 of 45 hours are practical · ASCI and IIGC are proposed industry partners')

# ---------------------------------------------------------------- 15 WORLD INFLUENCER DAY
cr = [('Dr. Ishika Karnani', 'Health', '106K'), ('Pranav Sharma', 'Short films', '231K'), ('Harsh (Sasta Vlogger)', 'Vlogs', '69.5K'), ('Kirtika Sharma', 'Lifestyle & travel', '215K'), ('Gandharv Malhotra', 'UGC & lifestyle', '266K'),
      ('Vishwas Mahajan', 'Food', '146K'), ('Inderr Damie', 'Comedy', 'Shareable reels'), ('Harshdeep Singh', 'YouTube', '232K'), ('Jomedy', 'Comedy', '414K'), ('Renu Singh Jangra', 'Sports MC', '481K')]
cc = ''.join(f'<div class="card" style="padding:8px 10px;border-top:2px solid var(--red)"><div class="tag" style="font-size:7.5px">{n}</div><div style="font-size:10px;font-weight:600;margin-top:2px;line-height:1.2;height:24px">{a}</div><div class="num" style="font-size:14px;margin-top:4px">{f}</div></div>' for a, n, f in cr)
slide(f'''<div class="bd">{head('Online event · 2 December 2026 · zero-cost event, no influencer was paid', 'World Influencer Day: Creators for Change', 'Hosted by Chandigarh University and organised by the CoE, live on Google Meet. “Your feed is someone’s classroom.”')}
<div class="row" style="margin-top:14px;gap:10px">{stat('10', 'invited creators', 24)}{stat('14', 'student creators', 24)}{stat('2.5M+', 'combined reach', 24)}{stat('2', 'panel discussions', 24)}</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:12px">{cc}</div>
<div class="row" style="margin-top:10px;gap:10px;font-size:10px">
<div style="flex:1"><b class="hl">Panel 1 · Invited creators:</b> responsible content, ethical AI and “The Influence Dilemma”.</div>
<div style="flex:1"><b class="hl">Panel 2 · Student creators:</b> Q&amp;A on challenges, authenticity and support.</div></div>
</div>''', foot='Part 01 · Flagship events · xperiia.com/2nddec')

# ---------------------------------------------------------------- 16 CONSULTANCY OVERVIEW
segs = [('Consultancy & strategy', '3 clients: Millipixel, SkillLab, YellowStone', 400000, '#B3221E'),
        ('Influencer marketing', '2 Swiggy campaigns via IIP', 45000, '#E07A2E'),
        ('Content & social media', '4 clients', 38000, '#3B6FB6'),
        ('Design & publishing', '1 client, Dubai-based company', 35000, '#7A4FB0')]
tot = sum(s[2] for s in segs)
import math
arcs = ''; a0 = -math.pi / 2
for _, _, v, col in segs:
    a1 = a0 + 2 * math.pi * v / tot
    large = 1 if a1 - a0 > math.pi else 0
    R = 92; r = 70
    p = lambda a, rr: (100 + rr * math.cos(a), 100 + rr * math.sin(a))
    x0, y0 = p(a0, R); x1, y1 = p(a1, R); x2, y2 = p(a1, r); x3, y3 = p(a0, r)
    arcs += f'<path d="M{x0:.2f},{y0:.2f} A{R},{R} 0 {large} 1 {x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} A{r},{r} 0 {large} 0 {x3:.2f},{y3:.2f} Z" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    a0 = a1
legend = ''.join(f'''<div class="card" style="padding:11px 14px;border-left:4px solid {col};display:flex;justify-content:space-between;align-items:center">
<div><div class="F" style="font-weight:600;font-size:13px">{a}</div><div class="lab" style="margin-top:2px">{b}</div></div>
<div style="text-align:right"><div class="num" style="font-size:19px;color:{col}">₹{v:,}</div><div class="lab" style="margin-top:2px">{round(v*100/tot)}% of total</div></div></div>'''.replace('₹400,000', '₹4,00,000') for a, b, v, col in segs)
slide(f'''<div class="bd">{head('Consultancy &amp; client engagements · 2026', 'Real Clients. Real Revenue.', 'Students deliver client work under faculty guidance: it earns revenue and becomes a live case for the classroom.')}
<div class="row" style="margin-top:16px;gap:30px;align-items:center">
<div style="width:250px;position:relative"><svg viewBox="0 0 200 200" width="260" height="260">{arcs}</svg>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="num" style="font-size:25px">₹5,18,000</div><div class="lab" style="font-size:9.5px">total engagement value</div><div class="lab" style="color:var(--red);font-weight:600;font-size:9px">10 engagements · 9 clients</div></div></div>
<div style="flex:1;display:flex;flex-direction:column;gap:9px">{legend}</div>
</div></div>''', foot='Part 02 · Proof of impact')

# ---------------------------------------------------------------- 17 CLIENT ROSTER
def client(logo, name, work, val, col='var(--red)'):
    lg = f'<img src="{logo}" style="width:30px;height:30px;object-fit:contain;border-radius:6px">' if logo else f'<div style="width:30px;height:30px;border-radius:6px;background:var(--tint);color:var(--red);font-family:Familjen;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:13px">{name[0]}</div>'
    return f'''<div class="card" style="padding:12px 14px;border-top:3px solid {col};display:flex;flex-direction:column;height:104px">
    <div style="display:flex;gap:9px;align-items:center">{lg}<div class="F" style="font-weight:600;font-size:13px;line-height:1.15">{name}</div></div>
    <div class="lab" style="margin-top:7px">{work}</div><div class="num" style="font-size:17px;margin-top:auto;color:{col}">{val}</div></div>'''
cl = [client('assets/millipixel.png', 'Millipixel', 'Product consultancy, corporate training, digital marketing and AI', '₹2,00,000'),
      client('assets/skilllab.png', 'SkillLab', 'Business, marketing and digital transformation consultancy', '₹1,00,000'),
      client('assets/yellowstone.png', 'YellowStone', 'End-to-end digital marketing and student services', '₹1,00,000'),
      client('assets/brands/swiggy.png', 'Swiggy', 'Two influencer campaigns run through IIP', '₹45,000', '#E07A2E'),
      client('', 'Dubai-based company', 'Design and production of a company magazine', '₹35,000', '#7A4FB0'),
      client('', 'Wonder Homes Tricity', 'Social media marketing', '₹10,000', '#3B6FB6'),
      client('', 'Wonder Spaces', 'Social media and content creation', '₹14,000', '#3B6FB6'),
      client('', 'Eminent Studies', 'Video content creation', '₹7,000', '#3B6FB6'),
      client('', 'Stone View Landscape', 'Social media and content creation', '₹7,000', '#3B6FB6')]
slide(f'''<div class="bd">{head('Our clients · 2026', 'Nine Clients. From Startups to Swiggy.')}
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:16px">{''.join(cl)}</div></div>''', foot='Part 02 · Proof of impact')

# ---------------------------------------------------------------- 18 STUDENT PAGES NETWORK
def pcard(av, handle, name, views, vl, foll, key, badge='', big=False):
    ch = spark(key, 176, 40) if key else '<div style="height:40px;display:flex;align-items:center;gap:6px;font-size:9.5px;color:var(--mute)">' + svg('arrow', 14) + 'Views rising (professional dashboard)</div>'
    return f"""<div class="card" style="padding:10px 12px 9px;border-top:3px solid var(--red)">
    <div style="display:flex;gap:8px;align-items:center"><img src="av/{av}.png" style="width:34px;height:34px;border-radius:50%;border:1px solid var(--line)">
    <div style="min-width:0"><div style="font-weight:700;font-size:10.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">@{handle}</div><div style="font-size:8.5px;color:var(--mute);white-space:nowrap">{name}</div></div></div>
    <div style="display:flex;align-items:baseline;justify-content:space-between;margin-top:7px"><span class="num" style="font-size:20px">{views}</span>{badge}</div>
    <div style="font-size:8.5px;color:var(--mute)">{vl}</div>
    <div style="margin-top:5px">{ch}</div>
    <div style="font-size:9.5px;margin-top:4px"><b>{foll}</b> <span style="color:var(--mute)">followers</span></div></div>"""
G = lambda t: f'<span class="pill g">{t}</span>'
cards = [
 pcard('coe', 'coe_dmai', 'Official CoE handle', '758,968', 'views · 30 days', '388', 'coe', G('↑ 842.6%')),
 pcard('zindagi', 'zindagiatcu', 'Zindagi@CU · campus life', '251,600', 'views · 30 days', '8,652', 'zindagi30', ''),
 pcard('ladlee', 'ladleecuke', 'Ladlee hai bhyi CU ke', '494,463', 'views · 30 days', '636', 'ladlee'),
 pcard('litti', 'culittichokha', 'CU Litti Chokha · Bihar', '8.3K', 'views · 30 days', '36', None),
 pcard('iip', 'influencerincubationprogram', 'IIP | COE DMAI', '2,797', 'views · 30 days', '281', 'iip'),
 pcard('upvibes', 'cu_up_vibes', 'Uttar Pradesh students', '183', 'views · 30 days', '22', 'upvibes'),
 pcard('south', 'cu_south_diaries', 'South Indians @ CU', '138', 'views · 30 days', '51', 'south'),
]
tot = f"""<div class="dark" style="border-radius:8px;padding:12px 14px;display:flex;flex-direction:column;justify-content:space-between">
 <div class="tag" style="color:#F6B8AE">The network</div>
 <div><div class="F" style="font-weight:600;font-size:28px;line-height:1">1.5M+</div><div style="font-size:9px;opacity:.85">views in 30 days</div></div>
 <div><div class="F" style="font-weight:600;font-size:28px;line-height:1">10,000+</div><div style="font-size:9px;opacity:.85">followers</div></div>
 <div><div class="F" style="font-weight:600;font-size:28px;line-height:1">905</div><div style="font-size:9px;opacity:.85">posts · 7 pages, one team</div></div></div>"""
slide(f"""<div class="bd">{head('Digital reach · Instagram, 13 Nov – 12 Dec 2026', 'Seven Student Pages. 1.5M+ Views a Month.', 'Students follow these as their own campus pages. The CoE runs them all, so every event and campaign reaches students directly.')}
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px">{tot}{''.join(cards)}</div>
</div>""", foot='Part 02 · Proof of impact · Source: Instagram dashboards')

# ---------------------------------------------------------------- 18b STUDENT PAGES SUMMARY
spg = [('coe', '@coe_dmai', 'Official CoE handle', 758968, '758,968', '388', '148'),
       ('ladlee', '@ladleecuke', 'Ladlee hai bhyi CU ke', 494463, '494,463', '636', '148'),
       ('zindagi', '@zindagiatcu', 'Zindagi@CU · campus life', 251600, '251,600', '8,652', '279'),
       ('litti', '@culittichokha', 'CU Litti Chokha · Bihar', 8300, '8.3K', '36', '74'),
       ('iip', '@influencerincubationprogram', 'IIP | COE DMAI', 2797, '2,797', '281', '87'),
       ('upvibes', '@cu_up_vibes', 'Uttar Pradesh students', 183, '183', '22', '74'),
       ('south', '@cu_south_diaries', 'South Indians @ CU', 138, '138', '51', '95')]
sst = ''.join(f'<div class="card tc" style="flex:1;padding:8px 14px"><div class="num" style="font-size:22px">{n}</div><div class="lab">{l}</div></div>' for n, l in [('1.5M+', 'views in the last 30 days'), ('10,000+', 'followers across all pages'), ('905', 'posts published'), ('7', 'pages, one CoE team')])
srows = ''.join(f"""<div style="display:grid;grid-template-columns:230px 1fr 80px 70px 60px;gap:12px;align-items:center;padding:3px 12px;background:#fff;border-radius:6px">
 <div style="display:flex;align-items:center;gap:8px;min-width:0"><img src="av/{a}.png" style="width:22px;height:22px;border-radius:50%;object-fit:cover;flex:none"><div style="min-width:0"><div style="font-weight:600;font-size:10.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{h}</div><div style="font-size:8.5px;color:var(--mute)">{n}</div></div></div>
 <div style="height:8px;background:var(--tint);border-radius:4px;overflow:hidden"><div style="height:100%;width:{max(v/758968*100,1.5):.1f}%;background:var(--red2);border-radius:4px"></div></div>
 <div class="F" style="font-weight:600;font-size:13px;text-align:right">{vt}</div>
 <div style="font-size:11px;text-align:right"><b>{f}</b></div>
 <div style="font-size:11px;text-align:right"><b>{p}</b></div></div>""" for a, h, n, v, vt, f, p in spg)
shd = '<div style="display:grid;grid-template-columns:230px 1fr 80px 70px 60px;gap:12px;padding:0 12px;font-size:8.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)"><div>Page</div><div>Views · 30 days</div><div></div><div style="text-align:right">Followers</div><div style="text-align:right">Posts</div></div>'
slide(f"""<div class="bd">{head('Digital reach · summary · 13 Nov – 12 Dec 2026', 'All Seven Pages: Views, Followers and Posts')}
<div class="row" style="margin-top:12px;gap:10px">{sst}</div>
<div style="display:flex;flex-direction:column;gap:4px;margin-top:10px">{shd}{srows}</div>
</div>""", foot='Part 02 · Proof of impact · Source: Instagram dashboards')

# ---------------------------------------------------------------- 19 2027 OPENER (dark)
goals = [('hand', 'Industry MoUs', '', '100%', 'active', 'All 135+ signed MoUs become active: every partner gives a live project, a workshop, a guest talk or internships each year.'),
         ('brief', 'Live projects', '', '150', 'projects', 'Real problems from partner companies, solved by student teams.'),
         ('users', 'Students on live work', '', '250', 'students', 'Students earn while they learn, on real client and partner work.'),
         ('cpu', 'AI prototypes', '', '10', 'AI tools', 'Student teams build AI tools that solve real problems for partner companies.')]
rows = ''.join(f'''<div class="dk" style="display:flex;align-items:center;gap:16px;padding:11px 18px;border-top-width:0;border-left:4px solid #F6B8AE">
 {ic(i, 34)}
 <div style="width:190px"><div class="F" style="font-weight:600;font-size:16px">{t}</div></div>
 <div style="width:130px;text-align:center"><div style="font-size:8.5px;letter-spacing:.12em;color:#F6B8AE;font-weight:700">2027 TARGET</div><div class="F" style="font-weight:700;font-size:30px;line-height:1.05">{n} <span style="font-size:13px;font-weight:600">{u}</span></div></div>
 <div style="flex:1;font-size:11px;opacity:.9;line-height:1.4">{d}</div></div>''' for i, t, now, n, u, d in goals)
slide(f'''<div class="bd" style="top:88px">
<div class="k">Part 03 · What’s next</div>
<div class="F" style="font-weight:600;font-size:34px;line-height:1.08;margin-top:6px">2027 Goals at a Glance</div>
<div class="sub" style="font-size:12px;margin-top:6px">Four goals for the year. Each one turns what we built in 2026 into real work for students.</div>
<div style="display:flex;flex-direction:column;gap:9px;margin-top:16px">{rows}</div></div>''', cls='dark', foot='Part 03 · What’s next in 2027 · Source: 2027 Industry Liaisoning &amp; Innovation roadmap')

# ---------------------------------------------------------------- 20 SCHBANG
slide(f'''<div class="bd">{head('Industry partnership · Introducing in 2027', 'CoE × Schbang: Co-Branded Certifications')}
<div class="row" style="margin-top:16px;gap:16px">
<div class="card" style="width:300px;padding:18px 20px;display:flex;flex-direction:column">
 <img src="assets/schbang.png" style="height:34px;align-self:flex-start">
 <div style="font-size:10.5px;color:var(--mute);margin-top:10px">One of India’s leading creative, media and technology agencies, working in India and the UK.</div>
 <div class="row" style="gap:8px;margin-top:14px">
  <div style="flex:1;background:var(--tint);border-radius:8px;padding:10px"><div class="num" style="font-size:22px">1,000+</div><div class="lab">specialists</div></div>
  <div style="flex:1;background:var(--tint);border-radius:8px;padding:10px"><div class="num" style="font-size:22px">350+</div><div class="lab">brands served</div></div></div>
 <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:12px">{''.join(f'<span class="chip" style="padding:3px 9px;font-size:9px">{x}</span>' for x in ['Brand', 'Media', 'Tech', 'Research', 'Film &amp; Photography'])}</div>
 <div style="font-size:9.5px;color:var(--mute);margin-top:12px;line-height:1.5">Brands on its roster include Amazon Prime Video, Pepsi, Maybelline New York and Motorola.</div>
 <div style="font-size:8.5px;color:#9a9aa0;margin-top:auto">Source: schbang.com</div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:10px">
 <div class="card tc" style="padding:14px 16px;display:flex;gap:14px;align-items:flex-start">{ic('award', 34)}<div><div class="tag">First track</div><div class="F" style="font-weight:600;font-size:15px;margin-top:2px">Influencer Marketing Certification</div><div class="lab">Co-branded by the CoE and Schbang, built on the Creator X certification programme.</div></div></div>
 <div class="card tc" style="padding:14px 16px;display:flex;gap:14px;align-items:flex-start">{ic('book', 34)}<div><div class="tag">Then</div><div class="F" style="font-weight:600;font-size:15px;margin-top:2px">More digital marketing tracks</div><div class="lab">Further co-branded certifications to follow, in step with what agencies hire for.</div></div></div>
 <div class="card tc" style="padding:14px 16px;display:flex;gap:14px;align-items:flex-start">{ic('users', 34)}<div><div class="tag">Inside IIP</div><div class="F" style="font-weight:600;font-size:15px;margin-top:2px">Schbang in the Influencer Incubation Program</div><div class="lab">Agency know-how brought into IIP, so incubated creators learn how a top agency works with creators.</div></div></div>
 <div style="font-size:10.5px;padding:2px 2px"><b class="hl">Why it matters:</b> an agency-backed credential for our students, and a stronger path from IIP to paid brand work.</div>
</div></div></div>''', foot='Part 03 · What’s next in 2027 · Partnership scope being finalised')

# ---------------------------------------------------------------- 21 IIP x RIPPLR
logos = ''.join(f'<img src="assets/brands/{b}.png" style="height:28px;width:28px;object-fit:contain;border-radius:6px;background:#fff">' for b in ['swiggy', 'zomato', 'zepto', 'blinkit', 'mamaearth', 'nykaa', 'myntra'])
def door(t, sub, steps):
    st = ''.join(f'<div style="display:flex;gap:8px;align-items:center;margin-top:7px"><div style="width:18px;height:18px;border-radius:50%;background:var(--red);color:#fff;font-size:9px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none">{i+1}</div><div style="font-size:10.5px">{s}</div></div>' for i, s in enumerate(steps))
    return f'<div class="card tc" style="flex:1;padding:14px 16px"><div class="tag">{sub}</div><div class="F" style="font-weight:600;font-size:15px;margin-top:2px">{t}</div>{st}</div>'
slide(f'''<div class="bd">{head('Influencer Incubation Program 2.0', 'IIP × Ripplr: From Training to Paid Brand Work', 'New creators train in IIP. Established creators go straight onto Ripplr, the creator marketplace built at the CoE. Both lead to paid briefs.')}
<div class="row" style="margin-top:14px;gap:12px;align-items:stretch">
 {door('New creators train in IIP', 'Door 01 · 8 weeks', ['Discover their niche in Creator Suite', 'Eight weekly modules with mentors', '20 mentor-reviewed posts', 'Earn the IIP-verified badge'])}
 {door('Established creators', 'Door 02 · 48 hours', ['Creator Marathon and Influencia alumni first', 'Link profile and past work', 'Quick check on reach and engagement', 'Listed and verified on Ripplr'])}
 <div class="dark" style="width:230px;border-radius:8px;padding:14px 16px">
  <div class="tag" style="color:#F6B8AE">Both doors lead to</div>
  <div class="F" style="font-weight:600;font-size:22px;margin-top:4px">Ripplr</div>
  <div style="font-size:10px;opacity:.85;margin-top:4px">Verified creators, booked by brands, paid by UPI.</div>
  <div class="row" style="gap:8px;margin-top:12px"><div><div class="F" style="font-weight:600;font-size:24px">200</div><div style="font-size:9px;opacity:.8">creators by March</div></div><div><div class="F" style="font-weight:600;font-size:24px">60</div><div style="font-size:9px;opacity:.8">IIP-trained</div></div></div>
 </div>
</div>
<div class="card" style="margin-top:12px;padding:12px 16px;display:flex;align-items:center;gap:14px">
 <div style="width:210px"><div class="tag">Campus creator packs</div><div style="font-size:10px;color:var(--mute);margin-top:2px">Pitched to brands that live on influencer marketing, and to local brands</div></div>
 <div style="display:flex;gap:10px">{logos}</div><div style="font-size:8.5px;color:#9a9aa0;margin-left:auto;width:110px">Outreach targets. Logos belong to their owners.</div>
</div>
<div class="row" style="margin-top:10px;gap:10px">
 <div class="card" style="flex:1;padding:10px 14px;display:flex;gap:10px;align-items:center">{ic('award', 28)}<div style="font-size:10.5px"><b>CoE × Schbang certification</b> <span style="color:var(--mute)">for IIP creators, starting with influencer marketing</span></div></div>
 <div class="card" style="flex:1;padding:10px 14px;display:flex;gap:10px;align-items:center">{ic('hand', 28)}<div style="font-size:10.5px"><b>Led by faculty mentor Nitin</b> <span style="color:var(--mute)">IIP Head, who also runs the IIP courses</span></div></div>
</div></div>''', foot='Part 03 · What’s next in 2027')

# ---------------------------------------------------------------- 22 PRODUCTS
def prod(letter, col, name, line, pts, k):
    li = ''.join(f'<li>{p}</li>' for p in pts)
    return f'''<div class="card" style="flex:1;padding:16px 16px;border-top:3px solid {col};display:flex;flex-direction:column">
    <div style="display:flex;gap:10px;align-items:center"><div style="width:34px;height:34px;border-radius:8px;background:{col};color:#fff;font-family:Familjen;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center">{letter}</div>
    <div><div class="F" style="font-weight:600;font-size:16px">{name}</div><div class="lab" style="margin-top:0">{line}</div></div></div>
    <ul class="b" style="margin-top:12px">{li}</ul>
    <div style="margin-top:auto;background:var(--tint);border-radius:6px;padding:8px 10px;font-size:10px"><b class="hl">By March:</b> {k}</div></div>'''
slide(f'''<div class="bd">{head('Built at the CoE · 2027', 'Our Own AI Products, Ready for Market', 'Built by students under faculty review. Each one is a live project, a teaching tool and a new source of income.')}
<div class="row" style="margin-top:16px;gap:12px;height:290px">
{prod('H', '#B3221E', 'Hallmark', 'Career readiness for students', ['Maps each student to a real job role and closes the skill gap', 'New: AI resume generator and mock interviews', 'New: after-12th degree guide that brings admission leads'], '500 active CU students')}
{prod('R', '#6B3FA0', 'Ripplr', 'Creator marketplace', ['Verified creators and a 48-hour shortlist for brands', 'Escrow and quick UPI payouts', 'IIP-verified badge and auto campaign reports'], '200 creators onboarded')}
{prod('CS', '#1F5FA8', 'Creator Suite', 'All-in-one creator toolkit', ['Niche Finder and Profile Lab merged in one tool', 'Adds script, caption, title, hashtag and thumbnail tools', 'Free tier, then a low monthly plan'], '1,500 sign-ups')}
</div></div>''', foot='Part 03 · What’s next in 2027 · Creator Suite is a working name')

# ---------------------------------------------------------------- ORGANOGRAM
def obox(t, sub, kind='desk', w=None, extra=''):
    st = {'top': 'background:var(--maroon);color:#fff;border:0',
          'ad': 'background:var(--red);color:#fff;border:0',
          'adv': 'background:#fff;border:1.5px dashed var(--red)',
          'desk': 'background:#fff;border:1px solid var(--line);border-top:3px solid var(--red)'}[kind]
    ww = f'width:{w}px;' if w else 'flex:1;'
    sc = 'rgba(255,255,255,.75)' if kind in ('top', 'ad') else 'var(--red)'
    return f'<div style="{ww}{st};border-radius:8px;padding:9px 12px;position:relative{extra}"><div style="font-size:8px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{sc}">{sub}</div><div class="F" style="font-weight:600;font-size:13px;line-height:1.2;margin-top:2px">{t}</div></div>'
desks = [('MoU &amp; Partnerships', 'Maps, activates and renews all 135+ MoUs'), ('Industry Connect Portal', 'Partners post briefs; student teams deliver'),
         ('Events &amp; Stages', 'TEDx at APEX, Ideas Stage, Influencia'), ('Influencia Digital Magazine', 'Four issues and a monthly podcast'),
         ('Innovation &amp; AI Pilots', 'Partner problems turned into AI prototypes'), ('Government &amp; Professional Bodies', 'CII, NAL Academy and industry bodies')]
dk = ''.join(f'''<div style="flex:1;position:relative"><div style="position:absolute;left:50%;top:-14px;height:14px;border-left:1.5px solid #C9C2B8"></div>
<div class="card tc" style="padding:9px 10px;height:92px"><div style="font-size:8px;font-weight:700;letter-spacing:.12em;color:var(--red)">DESK {i+1}</div>
<div class="F" style="font-weight:600;font-size:12px;line-height:1.2;margin-top:3px">{t}</div><div class="lab" style="font-size:9px">{d}</div></div></div>''' for i, (t, d) in enumerate(desks))
slide(f'''<div class="bd">{head('Industry liaisoning &amp; innovation · 2027', 'How Our Industry Work Is Organised', 'One office runs six working desks. Two advisory bodies sit beside it: they advise, the desks deliver.')}
<div style="display:flex;justify-content:center;margin-top:12px">{obox('CoE-DMAI · Digital Marketing &amp; AI', 'Centre of Excellence', 'top', 300, ';text-align:center')}</div>
<div style="height:12px;width:0;border-left:1.5px solid #C9C2B8;margin:0 auto"></div>
<div style="display:flex;align-items:center;gap:0">
 {obox('Industry Advisory Board', 'Advisory body · 22 members', 'adv', 230)}
 <div style="flex:1;border-top:1.5px dashed var(--red)"></div>
 {obox('Industry Liaisoning &amp; Innovation', 'Assistant Director · Sameep Kaur Gill', 'ad', 260, ';text-align:center')}
 <div style="flex:1;border-top:1.5px dashed var(--red)"></div>
 {obox('Creator &amp; Brand Council of India', 'Advisory body · 16 seats', 'adv', 230)}
</div>
<div style="height:12px;width:0;border-left:1.5px solid #C9C2B8;margin:0 auto"></div>
<div style="margin:0 68px;border-top:1.5px solid #C9C2B8"></div>
<div class="row" style="gap:8px;margin-top:14px">{dk}</div>
<div class="dark" style="margin-top:10px;border-radius:8px;padding:9px 16px;display:flex;align-items:center;gap:14px">
 {ic('users', 28)}<div><div style="font-size:8px;font-weight:700;letter-spacing:.12em;color:#F6B8AE">STUDENT LAYER</div><div class="F" style="font-weight:600;font-size:13.5px">Earn While You Learn Studio</div></div>
 <div style="font-size:10px;opacity:.85;margin-left:auto;max-width:430px">Every desk is staffed by students: writers, hosts, researchers, designers and project teams, guided by faculty.</div></div>
</div>''', foot='Part 03 · What’s next in 2027 · Industry Liaisoning &amp; Innovation roadmap')

# ---------------------------------------------------------------- BOARD OF ADVISORY: MEMBERS (22)
BM = [('adv_shweta', 'Shweta Sharma', 'Senior Vice President, HR, Millipixels', 'India'), ('adv_harjeet', 'Dr. Harjeet S. Gulati', 'Chair, Cerebrent Group · CEO, Millipixels', 'India'),
      ('adv_harpreet', 'Harpreet Kaur', 'Adobe', 'India'), ('adv_freddy', 'Freddy Joseph Walespathy', 'SAS', 'India'),
      ('adv2_sindhu', 'Sindhu Bhaskar', 'EST Global', 'India'), (None, 'Meta nominee', 'Seat reserved for Meta', 'India'),
      ('adv2_farouk', 'Farouk Khailann', 'CEO, Premium Africa Holdings', 'Africa'), ('adv2_vimlesh', 'Vimlesh Kumar Pandey', 'Solution Architect, Loyalty Partner', 'Germany'),
      ('adv2_geetu', 'Geetu Aggarwal', 'Vice President, JPMorgan Chase &amp; Co.', 'New York, USA'), ('adv2_djpatil', 'DJ Patil', 'Partner, GreatPoint Ventures', 'San Francisco, USA'),
      ('adv2_angelica', 'Angelica Bahl', 'Professor, Metropolitan State University of Denver', 'Denver, USA'), ('adv2_james', 'James Rajasekar', 'Professor, Morningside University, Iowa', 'Iowa, USA'),
      ('adv2_jules', 'Jules Polonetsky', 'CEO, Future of Privacy Forum', 'USA'), ('adv2_sujoy', 'Sujoy Guha', 'CEO, CriticaLog India Pvt. Ltd.', 'India'),
      ('adv2_kuldeep', 'Kuldeep Deshpande', 'CEO, Ellicium Solutions Pvt. Ltd.', 'India'), ('adv2_mathew', 'Mathew Joseph', 'CEO, CIMB Bank AI Labs', 'India'),
      ('adv2_shammi', 'Shammi Manik', 'CEO, New Saraswati House (India) Pvt. Ltd.', 'India'), ('adv2_rachit', 'Rachit Chawla', 'CEO, Finway FSC &amp; Multyfi', 'India'),
      (None, 'Ranu Bhatnagar', 'CEO, APC Technologies', 'India'), ('adv2_rahul', 'Rahul Pinjarkar', 'CHRO, formerly Tata Chemicals', 'India'),
      (None, 'Ashish Tewari', 'CEO, Tweedle Technologies Pvt. Ltd.', 'India'), ('adv2_gautam', 'Gautam Saraogi', 'CEO, Go Colors · Go Fashion India Ltd.', 'India')]
def inits(n): return 'M' if n.startswith('Meta') else ''.join(w[0] for w in n.replace('Dr. ', '').split()[:2])
def member(img, name, role, loc):
    pic = (f'<div class="photo" style="width:32px;height:38px;flex:none;border-radius:6px"><img src="ph/{img}.jpg"></div>' if img else
           f'<div style="width:32px;height:38px;flex:none;border-radius:6px;background:var(--tint);display:flex;align-items:center;justify-content:center" class="F"><span style="font-weight:700;font-size:14px;color:var(--red)">{inits(name)}</span></div>')
    return f'''<div class="card" style="padding:5px 7px;display:flex;gap:8px;align-items:center;height:46px">{pic}
<div style="min-width:0"><div style="font-size:7px;font-weight:700;letter-spacing:.1em;color:var(--red);text-transform:uppercase">{loc}</div>
<div class="F" style="font-weight:600;font-size:11.5px;line-height:1.1;margin-top:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{name}</div><div class="lab" style="font-size:8px;margin-top:1px;line-height:1.2;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden">{role}</div></div></div>'''
slide(f'''<div class="bd">{head('Board of Advisory · CoE-DMAI', 'National and International Leaders Who Set Our Direction', '22 leaders from India, the USA, Europe and Africa who shape what students learn and who they work with.')}
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;margin-top:8px">{''.join(member(*m) for m in BM)}</div>
</div>''', foot='Part 03 · What’s next in 2027 · Board of Advisory · 22 members')

# ---------------------------------------------------------------- BOARD OF ADVISORY: ASSOCIATIONS & ROLE
AS = [('tie', 'TiE', 'The Indus Entrepreneurs'), ('sme', 'SME Chamber', 'SME Development Chamber of India'), ('nsic', 'NSIC', 'National Small Industries Corporation'),
      ('icai', 'ICAI', 'Institute of Chartered Accountants of India'), ('phd', 'PHDCCI', 'PHD Chamber of Commerce and Industry'), ('icc', 'ICC', 'Indian Chamber of Commerce'),
      ('bombay', 'Bombay Chamber', 'Bombay Chamber of Commerce and Industry'), ('iacc', 'IACC', 'Indo-American Chamber of Commerce'), ('cii', 'CII', 'Confederation of Indian Industry'),
      ('ficci', 'FICCI', 'Federation of Indian Chambers of Commerce and Industry'), ('assocham', 'ASSOCHAM', 'Associated Chambers of Commerce and Industry of India'),
      ('nasscom', 'NASSCOM', 'National Association of Software and Service Companies'), ('icsi', 'ICSI', 'Institute of Company Secretaries of India'),
      ('edii', 'EDII', 'Entrepreneurship Development Institute of India'), ('nen', 'NEN', 'National Entrepreneurship Network'), ('aiai', 'AIAI', 'All India Association of Industries'),
      (None, 'CMSME', 'Confederation of Micro, Small and Medium Enterprises'), (None, 'FSME', 'Federation of Small and Medium Enterprises')]
ag = ''.join((f'<div style="background:#fff;border:1px solid var(--line);border-radius:7px;padding:5px 7px;display:flex;gap:7px;align-items:center;height:38px">'
              + (f'<img src="assets/assoc/as_{k}.png" style="width:26px;height:26px;object-fit:contain;flex:none">' if k else f'<div class="F" style="width:26px;height:26px;flex:none;border-radius:5px;background:var(--maroon);color:#fff;font-size:6.5px;font-weight:700;display:flex;align-items:center;justify-content:center">{a}</div>')
              + f'<div style="min-width:0"><div style="font-size:9.5px;font-weight:700;line-height:1.1">{a}</div><div style="font-size:7px;color:var(--mute);line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{d}</div></div></div>') for k, a, d in AS)
jobs = [('mic', 'Meets', 'Four times a year, two on campus and two online'), ('target', 'Reviews', 'Skill gaps the industry sees, fed back to programme heads'),
        ('brief', 'Opens', 'At least two live briefs a year each, on the Connect Portal'), ('award', 'Speaks', 'Ideas Stage talks, magazine interviews and mentoring')]
jb = ''.join(f'<div class="card tc" style="flex:1;padding:8px 10px;display:flex;gap:8px">{ic(i, 24)}<div><div class="F" style="font-weight:600;font-size:12.5px">{t}</div><div class="lab" style="font-size:8.5px">{d}</div></div></div>' for i, t, d in jobs)
slide(f'''<div class="bd">{head('Board of Advisory · how it works', '22 Members. 18 Associations. Four Jobs.', 'National chambers and professional bodies the CoE is associating with in 2027, to bring their members into our board, live briefs and events.')}
<div class="row" style="margin-top:10px;gap:8px">{stat('22', 'board members', 22, pad='7px 12px')}{stat('7', 'international members', 22, pad='7px 12px')}{stat('4', 'regions: India, USA, Europe, Africa', 22, pad='7px 12px')}{stat('Quarterly', 'meetings from March 2027', 22, pad='7px 12px')}</div>
<div class="tag" style="margin-top:10px">Industry associations</div>
<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px;margin-top:5px">{ag}</div>
<div class="row" style="margin-top:10px;gap:8px">{jb}</div>
</div>''', foot='Part 03 · What’s next in 2027 · Associations listed are bodies the CoE is associating with in 2027')

# ---------------------------------------------------------------- CREATOR & BRAND COUNCIL
themes = [('Kala &amp; Gaurav', 'Arts &amp; pride', 5.7, 88), ('Virasat', 'Heritage &amp; music', 3.8, 30), ('Yuva Shakti', 'Youth', 2.0, 15), ('Jagriti', 'Awareness', 1.2, 14),
          ('Sehat', 'Health &amp; fitness', 1.1, 12), ('Dharti', 'Farming &amp; land', 0.9, 20), ('Samavesh', 'Inclusion', 0.8, 12), ('Seva', 'Social service', 0.3, 8)]
tb = ''.join(f'''<div style="display:flex;align-items:center;gap:8px;margin-top:7px"><div style="width:100px;font-size:10.5px;font-weight:600">{a}</div>
<div style="flex:1;background:#F0ECE6;border-radius:4px;height:14px"><div style="width:{v/5.7*100:.0f}%;background:var(--red);height:14px;border-radius:4px"></div></div>
<div style="width:92px;font-size:10px"><b>{v} cr</b> <span style="color:var(--mute)">· {n} creators</span></div></div>''' for a, b, v, n in themes)
top = [('Omjee Group (Lokdhun)', 'Punjabi music label', '1.88 cr'), ('Rachit Rojha', 'Comedy &amp; acting', '1.83 cr'), ('Devanshu Mahajan (Chimkandi)', 'Comedy', '1.51 cr')]
tp = ''.join(f'<div style="display:flex;gap:10px;align-items:center;padding:8px 0;border-top:1px solid rgba(255,255,255,.15)"><div class="F" style="font-weight:700;font-size:18px;color:#F6B8AE;width:22px">{i+1}</div><div style="flex:1"><div style="font-size:11px;font-weight:600">{a}</div><div style="font-size:9px;opacity:.75">{b}</div></div><div class="F" style="font-weight:600;font-size:15px">{c}</div></div>' for i, (a, b, c) in enumerate(top))
slide(f'''<div class="bd">{head('Creator &amp; Brand Council of India · proposed by CoE-DMAI', 'A Council With 15.8 Crore Combined Reach', 'Its first 16 seats come from the Influencia 3.0 Guests of Honour; the 199-creator network speaks through it.')}
<div class="row" style="margin-top:12px;gap:10px">{stat('199', 'creators in the Influencia 3.0 network', 24, pad='9px 14px')}{stat('15.8 cr', 'combined reach', 24, pad='9px 14px')}{stat('8', 'themes', 24, pad='9px 14px')}{stat('16', 'first council seats', 24, pad='9px 14px')}</div>
<div class="row" style="margin-top:12px;gap:12px">
 <div class="card" style="flex:1;padding:10px 14px 12px"><div class="tag">Combined reach by theme</div>{tb}</div>
 <div class="dark" style="width:270px;border-radius:8px;padding:12px 16px">
  <div class="tag" style="color:#F6B8AE">Largest voices in the network</div><div style="margin-top:8px">{tp}</div>
  <div style="font-size:9.5px;opacity:.85;margin-top:8px;line-height:1.4">Council members brief students, judge our events and lend their reach to CoE campaigns.</div></div>
</div></div>''', foot='Part 03 · What’s next in 2027 · Source: Influencia 3.0 confirmed list, 17 Nov 2026 · Seats are invitations')

# ---------------------------------------------------------------- MoU LIFECYCLE
steps6 = [('Sign', 'MoU signed with at least one named activity'), ('Map', 'Logged on the dashboard, matched to a programme'), ('Activate', 'First activity scheduled'),
          ('Deliver', 'Every output logged'), ('Review', 'Health score checked'), ('Renew', 'Renewed with a bigger ask at the annual review')]
s6 = ''.join(f'''<div style="flex:1;text-align:center;position:relative;z-index:1"><div style="width:40px;height:40px;border-radius:50%;margin:0 auto;background:{'var(--red)' if i==0 else '#fff'};color:{'#fff' if i==0 else 'var(--red)'};border:2px solid var(--red);display:flex;align-items:center;justify-content:center" class="F"><b style="font-size:16px">{i+1}</b></div>
<div class="F" style="font-weight:600;font-size:13.5px;margin-top:6px">{t}</div><div class="lab" style="font-size:9px;padding:0 6px">{d}</div></div>''' for i, (t, d) in enumerate(steps6))
promise = ['An owner at the CoE for every MoU', 'At least one activity a year, agreed up front', 'Every output logged on the Connect Portal', 'One health score, on one dashboard', 'A yearly review to renew and grow']
cad = [('Q1', 'Map &amp; match', 'Jan–Mar'), ('Q2', 'Activate', 'Apr–Jun'), ('Q3', 'Deliver', 'Jul–Sep'), ('Q4', 'Review &amp; renew', 'Oct–Dec')]
cd = ''.join(f'<div class="card tc" style="flex:1;padding:10px 12px"><div class="num" style="font-size:20px">{a}</div><div class="F" style="font-weight:600;font-size:12.5px;margin-top:4px">{b}</div><div class="lab">{c} 2027</div></div>' for a, b, c in cad)
slide(f'''<div class="bd">{head('Transforming MoUs into activities', 'From a Signed Paper to a Working Partnership', '135+ MoUs are signed. From 2027 every one is mapped, given a next activity and tracked on one dashboard.')}
<div class="card" style="margin-top:14px;padding:14px 10px 12px;position:relative"><div style="position:absolute;left:8%;right:8%;top:34px;border-top:2px dashed #E3B5AE"></div><div style="display:flex">{s6}</div></div>
<div class="row" style="margin-top:12px;gap:12px">
 <div class="dark" style="width:330px;border-radius:8px;padding:12px 16px"><div class="tag" style="color:#F6B8AE">Every MoU, from 2027</div>
 <ul class="b" style="margin-top:8px">{''.join(f'<li style="color:#fff;margin-bottom:5px">{p}</li>' for p in promise)}</ul></div>
 <div style="flex:1"><div class="tag">The 2027 cadence</div><div class="row" style="gap:8px;margin-top:6px">{cd}</div>
 <div class="row" style="gap:8px;margin-top:8px">{stat('135+', 'MoUs signed', 22, pad='9px 12px')}{stat('1', 'dashboard for all of them', 22, pad='9px 12px')}{stat('100%', 'delivering by Dec 2027', 22, pad='9px 12px')}</div></div>
</div></div>''', foot='Part 03 · What’s next in 2027 · Industry Liaisoning &amp; Innovation roadmap')

# ---------------------------------------------------------------- ACTIVITY MENU + HEALTH SCORE
menu = [(12, 'Live brief', 'A real problem for a student team'), (12, 'Workshop or certification', 'Partner-led skills workshop with certificate'), (6, 'Internship seat', 'Per student hosted'),
        (10, 'Guest session', 'Masterclass on campus or online'), (8, 'Industry visit', 'Students at the partner’s site'), (10, 'Ideas Stage talk', 'A leader speaks at the APEX Ideas Stage'),
        (6, 'Magazine feature', 'Profile or case in Influencia Digital'), (15, 'AI pilot', 'Prototype tested with the partner'), (10, 'Board or Council seat', 'Advisory Board or Creator &amp; Brand Council')]
mn = ''.join(f'<div class="card" style="padding:9px 10px;display:flex;gap:9px;align-items:center"><div style="width:32px;height:32px;border-radius:7px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;flex:none" class="F"><b style="font-size:14px">{p}</b></div><div><div style="font-size:10.5px;font-weight:600;line-height:1.2">{t}</div><div style="font-size:8.5px;color:var(--mute);line-height:1.3">{d}</div></div></div>' for p, t, d in menu)
slide(f'''<div class="bd">{head('The activity menu', 'What Every MoU Can Deliver', 'At signing, each partner picks at least one activity a year. Each activity carries points that build the MoU’s health score.')}
<div class="row" style="margin-top:14px;gap:14px">
 <div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:8px">{mn}</div>
 <div class="card tc" style="width:230px;padding:14px 16px;display:flex;flex-direction:column">
  <div class="tag">The health score</div>
  <div class="F" style="font-weight:600;font-size:15px;margin-top:4px;line-height:1.2">One number for every partnership</div>
  <div class="lab">Points for each activity delivered in the last 12 months, capped at 100.</div>
  <div style="display:flex;height:12px;border-radius:6px;overflow:hidden;margin-top:14px"><div style="flex:25;background:#F2C1B8"></div><div style="flex:35;background:#E5322D"></div><div style="flex:40;background:#7E1915"></div></div>
  <div style="display:flex;justify-content:space-between;font-size:8.5px;color:var(--mute);margin-top:3px"><span>0</span><span>25</span><span>60</span><span>100</span></div>
  <div style="font-size:10px;margin-top:10px;line-height:1.6"><b style="color:#7E1915">60–100 · Active</b><br><b style="color:#E5322D">25–59 · Delivering</b><br><b style="color:#C9796D">0–24 · Activity agreed</b></div>
  <div style="margin-top:auto;background:var(--tint);border-radius:6px;padding:8px 10px;font-size:9.5px">Example: one live brief + one workshop + one guest session + one visit = <b class="hl">42 points</b></div>
 </div></div></div>''', foot='Part 03 · What’s next in 2027 · Industry Liaisoning &amp; Innovation roadmap')

# ---------------------------------------------------------------- MoU MAP
comp = [('IBM', 'MBA Business Analytics', 'Gen AI with watsonx · 5 certifications'), ('NSE Academy', 'MBA FinTech &amp; AI', 'Markets and fintech certifications'),
        ('SAS', 'MBA Data Science &amp; AI', 'Analytics tools and training'), ('CII', 'MBA Logistics &amp; Supply Chain', 'Industry body sessions and visits'),
        ('Moody’s Analytics', 'MBA Banking &amp; Financial Services', 'Credit and risk case work'), ('SBI · Tally', 'MBA Banking &amp; Financial Services', 'Banking and accounting skills'),
        ('AON', 'MBA Strategic HR', 'Certification cohort'), ('Adobe', 'MBA Digital Marketing', 'Live brief on the Connect Portal'), ('Max Healthcare', 'MBA Healthcare &amp; Hospital Mgmt', 'Guest masterclass and industry visit')]
cm = ''.join(f'<tr><td style="font-weight:600">{a}</td><td>{b}</td><td style="color:var(--mute)">{c}</td></tr>' for a, b, c in comp)
progs = [('MBA Digital Marketing', 170, 'Live campaign briefs, guest masterclasses'), ('BBA Digital Marketing', 148, 'Content labs, reel workshops, shadow weeks'),
         ('MBA Global Business', 32, 'Brand and export stories'), ('MBA Healthcare', 17, 'Health-awareness campaigns'), ('MBA Strategic HR', 17, 'Wellness drives, employer branding')]
pg = ''.join(f'''<div style="margin-top:7px"><div style="display:flex;justify-content:space-between;font-size:10px"><b>{a}</b><span class="hl" style="font-weight:700">{n}</span></div>
<div style="background:#F0ECE6;border-radius:3px;height:7px;margin-top:2px"><div style="width:{n/199*100:.0f}%;background:var(--red);height:7px;border-radius:3px"></div></div><div style="font-size:8.5px;color:var(--mute);margin-top:1px">{d}</div></div>''' for a, n, d in progs)
slide(f'''<div class="bd">{head('The MoU map · company-wise and creator-wise', 'Every Partner Matched to a Programme')}
<div class="row" style="margin-top:14px;gap:14px">
 <div style="flex:1"><div class="tag" style="margin-bottom:6px">Companies · what each can deliver</div>
 <table class="tbl"><tr><th>Partner</th><th>Programme it fits</th><th>Next activity</th></tr>{cm}</table></div>
 <div class="card" style="width:290px;padding:12px 14px"><div class="tag">Creators · 199 mapped by niche</div>
 <div class="lab">Each creator is routed to the programmes their audience and skills can serve. Creators matched per programme:</div>{pg}</div>
</div></div>''', foot='Part 03 · What’s next in 2027 · Company records from the department MoU sheet; activities are proposals')

# ---------------------------------------------------------------- VISITS
days = [('day_vegaas', 'Dr. Vegaas Singh', 'Doctor · health, fitness &amp; nutrition · 1M reach', 'MBA Healthcare'),
        ('day_kailash', 'Kailashvati', 'Greens, health &amp; lifestyle · 15.9L reach', 'BBA Digital Marketing'),
        ('day_sangram', 'Sangram Chougule', 'Bodybuilder, 2× world champion · 36.4L reach', 'MBA Strategic HR')]
dy = ''.join(f'''<div class="card" style="flex:1;overflow:hidden"><div style="height:112px;position:relative"><img src="ph/{p}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:center 12%;display:block"><span style="position:absolute;left:0;top:0;height:30px;min-width:150px;padding:0 12px;background:var(--red);color:#fff;font-size:9.5px;font-weight:600;display:flex;align-items:center;border-bottom-right-radius:8px">{g}</span><span class="F" style="position:absolute;right:0;top:0;width:52px;height:30px;background:var(--maroon);color:#fff;font-weight:700;font-size:15px;display:flex;align-items:center;justify-content:center;border-bottom-left-radius:8px">0{days.index((p,n,d,g))+1}</span></div>
<div style="padding:6px 12px 8px"><div style="font-size:8px;font-weight:700;letter-spacing:.12em;color:var(--red)">A DAY IN THE LIFE OF</div><div class="F" style="font-weight:600;font-size:14.5px">{n}</div><div class="lab" style="font-size:9px;margin-top:1px">{d}</div></div></div>''' for p, n, d, g in days)
def track(lbl, t, nums, d, chips=''):
    ns = ''.join(f'<div><div class="num" style="font-size:26px">{a}</div><div class="lab" style="margin-top:2px">{b}</div></div>' for a, b in nums)
    return f'<div class="card tc" style="flex:1;padding:11px 14px"><div class="tag">{lbl}</div><div class="F" style="font-weight:600;font-size:15px;margin-top:1px">{t}</div><div style="display:flex;gap:22px;margin-top:6px">{ns}</div><div class="lab" style="margin-top:6px">{d}</div>{chips}</div>'
ch = '<div style="display:flex;gap:4px;margin-top:6px">' + ''.join(f'<span class="chip" style="padding:2px 8px;font-size:8.5px">{x}</span>' for x in ['IBM', 'Adobe', 'SBI', 'CII', 'NAL Academy', 'Max Healthcare']) + '</div>'
slide(f'''<div class="bd">{head('Industry &amp; creator visits · 2027', 'Students Go Where the Work Happens')}
<div class="row" style="margin-top:12px;gap:12px">
 {track('Track 1 · Industry visits', 'Inside our MoU partners', [('12', 'visits, one a month'), ('30', 'students per visit')], 'Shop floor, studio or office of a partner; every visit ends with a live brief.', ch)}
 {track('Track 2 · Creator visits', 'A Day in the Life of…', [('8', 'creator days'), ('20', 'students per day'), ('8', 'episodes')], 'Students plan, shoot and edit alongside the creator; each day becomes a podcast episode, reels and a magazine feature.')}
</div>
<div class="tag" style="margin-top:10px">The first creator days · Guests of Honour from Influencia 3.0</div>
<div class="row" style="margin-top:6px;gap:12px">{dy}</div>
</div>''', foot='Part 03 · What’s next in 2027 · Each creator day is an invitation until the creator agrees')
# ---------------------------------------------------------------- 24 CASEBOOK & INNOVATION
pipe = [('30', 'Problems', 'collected from MoU partners'), ('10', 'Prototypes', 'AI tools built by student teams'), ('3', 'Pilots', 'tested inside partner companies'), ('2', 'Ventures', 'grown into student start-ups')]
pp = ''
for i, (n, t, d) in enumerate(pipe):
    pp += f'<div class="card" style="flex:1;padding:9px 14px;border-left:4px solid var(--red)"><div class="num" style="font-size:24px">{n}</div><div class="F" style="font-weight:600;font-size:13px;margin-top:3px">{t}</div><div class="lab">{d}</div></div>'
    if i < 3: pp += f'<div style="display:flex;align-items:center">{svg("arrow", 16)}</div>'
partners = ['IBM', 'SAS', 'SBI', 'Moody’s Analytics', 'Tally', 'AON', 'CII Institute of Logistics', 'Adobe', 'Meta', 'HubSpot', 'Max Healthcare Institute', 'KPMG', 'NAL Academy', 'Millipixels']
pc2 = ''.join(f'<span class="chip" style="padding:3px 9px;font-size:9px">{p}</span>' for p in partners)
slide(f'''<div class="bd">{head('Industry problems → cases → ventures', 'Partner Problems Become Cases and Products')}
<div class="row" style="margin-top:14px;gap:14px">
<div class="dark" style="width:300px;border-radius:8px;padding:16px 18px">
 <div class="tag" style="color:#F6B8AE">The output · launch at Influencia 4.0</div>
 <div class="F" style="font-weight:600;font-size:21px;margin-top:4px;line-height:1.15">CoE-DMAI Industry Casebook, Volume 1</div>
 <ul class="b" style="margin-top:10px">{''.join(f'<li style="color:#fff">{x}</li>' for x in ['12 cases with teaching notes, published with an ISBN', '5 best cases sent to The Case Centre', '20 cases taught in the January 2028 semester', 'Student authors named on every case'])}</ul>
</div>
<div style="flex:1">
 <div class="row" style="gap:8px">{stat('15', 'programme partners', 22, pad='10px 12px')}{stat('30', 'problem statements', 22, pad='10px 12px')}{stat('20', 'teaching cases written', 22, pad='10px 12px')}</div>
 <div class="tag" style="margin-top:12px">Programme partners we will collect problems from</div>
 <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:6px">{pc2}</div>
</div></div>
<div class="tag" style="margin-top:12px">Innovation pipeline · one 48-hour sprint every quarter</div>
<div class="row" style="margin-top:6px;gap:8px">{pp}</div>
</div>''', foot='Part 03 · What’s next in 2027 · Partner names are existing programme collaborations')

# ---------------------------------------------------------------- MAGAZINE
issues = [('mag1', 'Mar 2027', 'The Alphas'), ('mag2', 'Jun 2027', 'Ideas Stage'), ('mag3', 'Sep 2027', 'Brands Built'), ('mag4', 'Dec 2027', 'Year of AI')]
cv = ''.join(f'<div style="flex:1"><div style="border-radius:6px;overflow:hidden;box-shadow:0 4px 12px rgba(0,0,0,.18);aspect-ratio:184/250"><img src="ph/{p}.jpg" style="width:100%;height:100%;object-fit:cover;display:block"></div><div style="font-size:9.5px;font-weight:600;margin-top:5px">{t}</div><div style="font-size:8.5px;color:var(--mute)">{m}</div></div>' for p, m, t in issues)
secs = [('Cover Story', 'One leader, one long conversation'), ('Creator Files', 'Ten creators from the network'), ('Brand Desk', 'Two CXO interviews'),
        ('AI Lab', 'Our own prototypes and pilots'), ('Campus Creators', 'Student work and briefs'), ('Data Room', 'Numbers from our events')]
sc = ''.join(f'<div style="display:flex;gap:7px;align-items:baseline;padding:4px 0;border-bottom:1px solid var(--line)"><span class="F hl" style="font-weight:700;font-size:10px;width:16px">{"i ii iii iv v vi".split()[i]}</span><span style="font-size:10px;font-weight:600;width:96px">{a}</span><span style="font-size:9px;color:var(--mute)">{b}</span></div>' for i, (a, b) in enumerate(secs))
flow = ['Invite', 'Record', 'Go live', 'Publish', 'Cut']
fl = f' {svg("arrow", 11)} '.join(f'<span class="chip" style="padding:3px 9px;font-size:9.5px;font-weight:600">{x}</span>' for x in flow)
slide(f'''<div class="bd">{head('Influencia Digital · a quarterly magazine of India’s creator economy', 'Every Partner, Creator and Student, in Print')}
<div class="row" style="margin-top:12px;gap:16px">
 <div style="width:440px"><div class="row" style="gap:10px">{cv}</div>
  <div class="card" style="margin-top:12px;padding:9px 12px"><div class="tag">Recorded once. Published four times.</div><div style="display:flex;align-items:center;gap:3px;margin-top:6px">{fl}</div>
  <div class="lab" style="font-size:9px">Long read in the issue · video podcast · Instagram and LinkedIn Lives hosted by students · reels and carousels</div></div></div>
 <div style="flex:1;display:flex;flex-direction:column">
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">{stat('4', 'issues: Mar, Jun, Sep, Dec', 24, pad='9px 12px')}{stat('40', 'creators featured', 24, pad='9px 12px')}{stat('8', 'CXO interviews', 24, pad='9px 12px')}{stat('12', 'podcast episodes, one a month', 24, pad='9px 12px')}</div>
  <div class="tag" style="margin-top:10px">Six sections in every issue</div><div style="margin-top:2px">{sc}</div>
  <div style="font-size:9px;color:var(--mute);margin-top:auto">Publisher &amp; owner: <b style="color:var(--ink)">Sameep Kaur Gill</b> · made at CoE-DMAI · student editors from the Earn While You Learn Studio</div>
 </div></div></div>''', foot='Part 03 · What’s next in 2027 · Cover lines are working titles')
# ---------------------------------------------------------------- 25 PEOPLE / EARN WHILE YOU LEARN
pods = [('Web & SEO', 6), ('Content & Social', 8), ('Design & Video', 7), ('Product', 8), ('Sales & Clients', 8), ('Events & Schools', 8)]
pd = ''.join(f'<div class="card" style="padding:13px 12px;display:flex;justify-content:space-between;align-items:center"><span style="font-size:10.5px;font-weight:600">{a}</span><span class="num" style="font-size:16px">{b}</span></div>' for a, b in pods)
slide(f'''<div class="bd">{head('People &amp; structure · from January 2027', 'Students Deliver. Faculty Guide.', 'The CoE runs like a real agency: every project is delivered by students, supervised by faculty mentors.')}
<div class="row" style="margin-top:14px;gap:14px">
<div style="width:300px">
 <div class="row" style="gap:8px">{stat('45', 'students on live projects: 15 MBA + 30 BBA', 34, pad='14px 14px')}{stat('3', 'faculty mentors guiding the pods', 34, pad='14px 14px')}</div>
 <div class="tag" style="margin-top:12px">Six delivery pods</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px">{pd}</div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:10px">
 <div class="card tc" style="padding:16px 16px"><div class="tag">Career ladder</div><div style="display:flex;gap:6px;align-items:center;margin-top:8px;font-size:10px;font-weight:600">
 <span class="chip">Associate</span>{svg('arrow', 12)}<span class="chip">Senior Associate</span>{svg('arrow', 12)}<span class="chip">Pod Lead</span>{svg('arrow', 12)}<span class="chip" style="background:var(--red);color:#fff;border-color:var(--red)">Project Manager</span></div>
 <div class="lab" style="margin-top:6px">Three student project managers (1 MBA, 2 BBA) keep every workstream on time.</div></div>
 <div class="card tc" style="padding:16px 16px;display:flex;gap:12px">{ic('award', 34)}<div><div class="F" style="font-weight:600;font-size:13px">Internship certificates, earned not given</div><div class="lab">Issued by Xperiia after 8+ weeks, 120+ hours and two shipped deliverables, with mentor sign-off.</div></div></div>
 <div class="card tc" style="padding:16px 16px;display:flex;gap:12px">{ic('school', 34)}<div><div class="F" style="font-weight:600;font-size:13px">School outreach for admissions</div><div class="lab">Free “AI and the Creator Economy” workshops in 12 schools, reaching about 1,500 Class 11–12 students.</div></div></div>
</div></div></div>''', foot='Part 03 · What’s next in 2027')

# ---------------------------------------------------------------- 26 EVENTS CALENDAR
qs = [('Q1', 'January – March', [('Jan–Mar', 'Influencia Juniors', 'A reel league for Class 11–12 students from 12 schools, finale on campus', 'n'),
                                  ('Feb', 'AdSprint 2.0', 'National · real brand briefs on AdVerse, our own ad simulator', 'n'),
                                  ('Mar', 'Brand Brawl', '10 Tricity businesses rebuilt in 48 hours, re-measured at day 30', 'n')]),
      ('Q2', 'April – June', [('Apr', 'TEDx edition at APEX', 'Planned with the TEDxChandigarhUniversity licence team', 'n'),
                              ('Quarterly', 'APEX Ideas Stage', 'Short talks by industry leaders, creators and students', 'r')]),
      ('Q3', 'July – September', [('Sep', 'Creator Marathon 2027', 'The five-brand, five-day reel marathon returns', 'r'),
                                  ('Quarterly', 'APEX Ideas Stage', 'Speakers from the Board, Council and students', 'r')]),
      ('Q4', 'October – December', [('Nov', 'Influencia 4.0', '“Alphas: Leading the Future”, built on the Influencia 3.0 network', 'r'),
                                    ('Nov', 'Casebook Vol. 1 launch', 'Industry casebook unveiled on the Influencia stage', 'n')])]
cols = ''
for q, rng, evs in qs:
    e = ''.join(f"""<div style="background:{'var(--red)' if k=='n' else '#fff'};color:{'#fff' if k=='n' else 'var(--ink)'};border:1px solid {'var(--red)' if k=='n' else 'var(--line)'};border-radius:8px;padding:9px 11px;margin-top:8px">
      <div style="font-size:8.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;opacity:.8">{m}</div>
      <div class="F" style="font-size:13.5px;font-weight:600;line-height:1.2;margin-top:2px">{t}</div><div style="font-size:9.5px;opacity:.85;margin-top:3px;line-height:1.35">{d}</div></div>""" for m, t, d, k in evs)
    cols += f'<div style="flex:1"><div style="display:flex;align-items:baseline;gap:8px;border-bottom:2px solid var(--red);padding-bottom:4px"><span class="num" style="font-size:20px">{q}</span><span style="font-size:10px;color:var(--mute)">{rng}</span></div>{e}</div>'
slide(f"""<div class="bd">{head('Signature events · 2027', 'A Year of Firsts on Our Stage', 'New formats no other campus runs, alongside our returning flagships.')}
<div class="row" style="margin-top:14px;gap:12px">{cols}</div>
<div class="row" style="margin-top:12px;gap:18px;font-size:9.5px;align-items:center">
 <span style="display:flex;gap:6px;align-items:center"><span style="width:12px;height:12px;border-radius:3px;background:var(--red)"></span>New in 2027</span>
 <span style="display:flex;gap:6px;align-items:center"><span style="width:12px;height:12px;border-radius:3px;background:#fff;border:1px solid var(--line)"></span>Returning flagship or series</span>
 <span style="margin-left:auto;color:var(--mute)">Plus <b style="color:var(--ink)">Influencia Digital</b>, a quarterly creator-economy magazine: March, June, September, December.</span>
</div></div>""", foot='Part 03 · What’s next in 2027')

# ---------------------------------------------------------------- WHAT EACH SIDE GETS
sides = [('grad', 'Students', [('250', 'on paid or credit live work'), ('150', 'live industry projects for their portfolios'), ('20', 'published case studies with their names as co-authors')]),
         ('spark', 'The CoE', [('135+', 'MoU partners delivering, each one scored'), ('22 + 16', 'Advisory Board members and Council seats'), ('4 · 12', 'magazine issues · podcast episodes')]),
         ('school', 'Chandigarh University', [('135+', 'MoUs with measured output, ready as accreditation evidence'), ('2', 'national stages: TEDx at APEX and Influencia 4.0'), ('199', 'creators in the university’s creator network')])]
sd = ''
for i, t, items in sides:
    it = ''.join(f'<div style="padding:10px 0;border-top:1px solid var(--line)"><div class="num" style="font-size:28px">{n}</div><div class="lab" style="font-size:10px">{l}</div></div>' for n, l in items)
    sd += f'<div class="card tc" style="flex:1;padding:14px 16px"><div style="display:flex;gap:10px;align-items:center;margin-bottom:8px">{ic(i, 32)}<div class="F" style="font-weight:600;font-size:17px">{t}</div></div>{it}</div>'
slide(f'''<div class="bd">{head('2027 · what this adds up to', 'What Each Side Gets')}
<div class="row" style="margin-top:16px;gap:14px">{sd}</div>
</div>''', foot='Part 03 · What’s next in 2027 · 2027 figures are targets, reviewed at each quarterly Advisory Board meeting')
# ---------------------------------------------------------------- 27 Q1 TARGETS
tg = [('₹10L', 'projected business in 90 days, building to ₹2.5L recurring a month'), ('45', 'MBA and BBA students shipping live projects'), ('200', 'creators on Ripplr, 60 of them IIP-trained'),
      ('1,500', 'Class 11–12 students reached in 12 schools'), ('3', 'new signature events, each a first'), ('1,500', 'organic website visits a month across CoE, Xperiia and Hallmark')]
tt = ''.join(f'<div class="card tc" style="padding:16px 18px;height:116px"><div class="num" style="font-size:34px">{n}</div><div class="lab" style="font-size:10.5px;margin-top:8px">{l}</div></div>' for n, l in tg)
steps = [('January', 'Set up', 'Students back 5 Jan · pods formed · first scorecard'), ('February', 'Launch', 'New CoE website · AdSprint 2.0 · first retainers'), ('March', 'Scale', 'Brand Brawl · 200 creators · 90-day review')]
st = ''.join(f'<div style="flex:1;border-left:3px solid var(--red);padding:2px 0 2px 10px"><div class="tag">{a} · {b}</div><div style="font-size:10px;color:var(--mute);margin-top:2px">{c}</div></div>' for a, b, c in steps)
slide(f'''<div class="bd">{head('First 90 days · by 31 March 2027', 'What We Will Deliver by March')}
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:16px">{tt}</div>
<div class="row" style="margin-top:16px;gap:14px">{st}</div>
</div>''', foot='Part 03 · What’s next in 2027 · Targets are projections, reviewed every month')

# ---------------------------------------------------------------- 28 THANK YOU
slide(f'''
<div style="position:absolute;inset:64px 0 0 0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
 <img src="assets/coe_d.png" style="height:70px">
 <div class="F" style="font-weight:600;font-size:46px;margin-top:22px">Thank You</div>
 <div class="F" style="font-weight:600;font-size:16px;color:var(--red);margin-top:8px">Centre of Excellence in Digital Marketing &amp; AI</div>
 <div style="font-size:10px;letter-spacing:.14em;font-weight:600;margin-top:10px">CHANDIGARH UNIVERSITY</div>
 <div style="width:56px;height:3px;background:var(--red2);margin:18px 0"></div>
 <div style="font-size:12px;color:var(--red);font-weight:600">coe.xperiia.com</div>
</div>''')

html = f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="deck.css"></head><body>{"".join(PAGES)}</body></html>'
open(os.path.join(W, 'deck.html'), 'w').write(html)
out = os.path.join(W, 'deck.pdf')
subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=10000',
                f'--print-to-pdf={out}', 'file://' + os.path.join(W, 'deck.html')], check=True, capture_output=True)
print(len(PAGES), 'pages ->', out)
