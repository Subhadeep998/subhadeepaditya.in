# Visual graphics for the Constitution of India casebook series.
# Each figure is theme-aware HTML/SVG using the site's CSS variables.
import math

def _fig(inner, cap, cls=''):
    return f'<figure class="fig {cls}">{inner}<figcaption>{cap}</figcaption></figure>'

def preamble_text():
    ins = lambda w: f'<mark class="ins" title="Inserted by the 42nd Amendment, 1976">{w}</mark>'
    inner = f'''<div class="pre-card" role="group" aria-label="Text of the Preamble">
<span class="kicker">The Preamble · Constitution of India</span>
<p class="pre-lead">WE, THE PEOPLE OF INDIA, having solemnly resolved to constitute India into a <b>SOVEREIGN {ins("SOCIALIST SECULAR")} DEMOCRATIC REPUBLIC</b> and to secure to all its citizens:</p>
<ul class="pre-obj">
<li><b>JUSTICE,</b> social, economic and political;</li>
<li><b>LIBERTY</b> of thought, expression, belief, faith and worship;</li>
<li><b>EQUALITY</b> of status and of opportunity;</li>
<li>and to promote among them all <b>FRATERNITY</b> assuring the dignity of the individual and the unity {ins("and integrity")} of the Nation;</li>
</ul>
<p class="pre-end">IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949, do HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION.</p>
</div>'''
    return _fig(inner, 'The Preamble as it reads today. Highlighted words were inserted by the Constitution (Forty-second Amendment) Act, 1976.')

def preamble_anatomy():
    cols = [
        ('01', 'Source', 'Who gives the Constitution', ['We, the people of India']),
        ('02', 'Nature', 'What kind of state it creates', ['Sovereign', 'Socialist', 'Secular', 'Democratic', 'Republic']),
        ('03', 'Objectives', 'What the state must secure', ['Justice', 'Liberty', 'Equality', 'Fraternity']),
        ('04', 'Adoption', 'When it was given', ['26 November 1949', 'In force 26 January 1950']),
    ]
    inner = '<div class="anat">' + ''.join(
        f'<div class="anat-col"><span class="anat-n">{n}</span><b class="anat-t">{t}</b><span class="anat-s">{s}</span>'
        f'<ul class="chips">{"".join(f"<li>{c}</li>" for c in cs)}</ul></div>' for n, t, s, cs in cols) + '</div>'
    return _fig(inner, 'Anatomy of the Preamble: one sentence, four working parts.')

def _timeline(items, cls='tl'):
    return f'<ol class="{cls}">' + ''.join(
        f'<li class="{"hi" if hi else ""}"><span class="tl-y">{y}</span><b class="tl-t">{t}</b><span class="tl-d">{d}</span></li>'
        for y, t, d, hi in items) + '</ol>'

def preamble_timeline():
    items = [
        ('1960', 'In re Berubari Union', 'Preamble is a key to the framers’ minds, but <em>not</em> part of the Constitution.', False),
        ('1973', 'Kesavananda Bharati', 'Preamble <em>is</em> part of the Constitution; Berubari view corrected.', True),
        ('1976', '42nd Amendment', '“Socialist”, “secular” and “integrity” inserted under Article 368.', False),
        ('1995', 'LIC of India v. CERC', 'Preamble described as an integral part of the Constitution.', True),
        ('2024', 'Dr Balram Singh', 'Challenge to the 1976 insertions dismissed; amending power extends to the Preamble.', False),
    ]
    return _fig(_timeline(items), 'How the Supreme Court’s view of the Preamble evolved, 1960–2024.')

def organs_triangle():
    W, H = 640, 520
    N = {'L': (320, 62, 'Legislature', 'Makes the law'),
         'E': (104, 440, 'Executive', 'Implements the law'),
         'J': (536, 440, 'Judiciary', 'Interprets the law')}
    edges = [('L', 'E', 1), ('E', 'L', 2), ('J', 'L', 3), ('L', 'J', 4), ('J', 'E', 5), ('E', 'J', 6)]
    out = [f'<svg class="tri" viewBox="0 0 {W} {H}" role="img" aria-labelledby="tri-t"><title id="tri-t">The three organs of the state and the checks each exercises on the others</title>',
           '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>']
    def pt(a, b, t):
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    for a, b, n in edges:
        A, B = N[a], N[b]
        dx, dy = B[0] - A[0], B[1] - A[1]; L = math.hypot(dx, dy)
        ox, oy = -dy / L * 16, dx / L * 16  # offset each direction to its own side
        s = pt(A, B, .27); t = pt(A, B, .73)
        x1, y1, x2, y2 = s[0] + ox, s[1] + oy, t[0] + ox, t[1] + oy
        out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" class="edge" marker-end="url(#ah)"/>')
        m = pt(A, B, .5); bx, by = m[0] + ox * 2.15, m[1] + oy * 2.15
        out.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="15" class="badge"/><text x="{bx:.0f}" y="{by + 6:.0f}" class="badge-n">{n}</text>')
    out.append('<ellipse cx="320" cy="322" rx="64" ry="40" class="core"/><text x="320" y="317" class="core-t">THE</text><text x="320" y="336" class="core-t">CONSTITUTION</text>')
    for k, (x, y, t, s) in N.items():
        out.append(f'<rect x="{x - 96}" y="{y - 40}" width="192" height="80" rx="16" class="node"/><text x="{x}" y="{y - 4}" class="node-t">{t}</text><text x="{x}" y="{y + 22}" class="node-s">{s}</text>')
    out.append('</svg>')
    legend = [
        ('1', 'Legislature → Executive', 'Collective responsibility (Art. 75(3)), no-confidence motion, budget control, Question Hour'),
        ('2', 'Executive → Legislature', 'Summons and dissolution of the House, ordinances (Art. 123), assent to Bills'),
        ('3', 'Judiciary → Legislature', 'Judicial review of laws (Arts. 13, 32, 226); basic structure limit on amendments'),
        ('4', 'Legislature → Judiciary', 'Removal of judges by special majority (Art. 124(4)); laws on jurisdiction and salaries'),
        ('5', 'Judiciary → Executive', 'Review of executive action and President’s Rule (S.R. Bommai, 1994)'),
        ('6', 'Executive → Judiciary', 'Formal appointment of judges (Arts. 124, 217), on the collegium’s recommendation'),
    ]
    lg = '<ol class="tri-lg">' + ''.join(f'<li><span class="badge-l">{n}</span><span><b>{t}</b>{d}</span></li>' for n, t, d in legend) + '</ol>'
    return _fig(f'<div class="tri-wrap">{"".join(out)}{lg}</div>', 'Checks and balances: each organ holds constitutional tools that restrain the other two.')

def organs_table():
    cards = [
        ('Legislature', 'Parliament: President, Rajya Sabha, Lok Sabha. State legislatures in each State.', 'Arts. 79–122 · 168–212', 'Makes laws, approves taxes and spending, holds the executive to account.', 'Presiding officers: Speaker and Chairman'),
        ('Executive', 'President and Governors (formal); Council of Ministers led by the Prime Minister or Chief Minister (real); civil services.', 'Arts. 52–78 · 153–167', 'Implements laws, runs the administration, conducts foreign and defence policy.', 'Head of State: President'),
        ('Judiciary', 'Supreme Court, High Courts and subordinate courts, forming a single integrated system.', 'Arts. 124–147 · 214–231', 'Resolves disputes, interprets the Constitution, enforces Fundamental Rights.', 'Head: Chief Justice of India'),
    ]
    inner = '<div class="org-cards">' + ''.join(
        f'<div class="org"><b class="org-t">{t}</b><dl><dt>Made up of</dt><dd>{a}</dd><dt>Key articles</dt><dd class="mono">{b}</dd><dt>Core function</dt><dd>{c}</dd><dt>Leadership</dt><dd>{d}</dd></dl></div>'
        for t, a, b, c, d in cards) + '</div>'
    return _fig(inner, 'The three organs at a glance. Article ranges cover the Union and the State provisions respectively.')

def amending_power():
    rows = [
        ('1951', 'Shankari Prasad', 'Parliament can amend any part, including Fundamental Rights', 100),
        ('1967', 'Golaknath', 'Fundamental Rights cannot be taken away or abridged', 15),
        ('1971', '24th Amendment', 'Parliament reasserts power to amend any provision', 100),
        ('1973', 'Kesavananda Bharati', 'Any part may be amended, but not the basic structure', 62),
        ('1980', 'Minerva Mills', 'Limited amending power is itself a basic feature', 62),
    ]
    inner = '<div class="amend"><div class="amend-scale"><span>No power</span><span>Parliament’s power to amend Fundamental Rights</span><span>Unlimited</span></div>' + ''.join(
        f'<div class="amend-row"><span class="tl-y">{y}</span><div class="amend-main"><b>{c}</b><span>{d}</span><div class="meter" role="img" aria-label="{v} percent"><i style="width:{v}%"></i></div></div></div>'
        for y, c, d, v in rows) + '</div>'
    return _fig(inner, 'The pendulum of amending power, from unlimited to none to the basic structure doctrine. Bar lengths are illustrative.')

def judgments_timeline():
    items = [
        ('1951', 'Shankari Prasad', 'Amendments are not “law” under Art. 13', False),
        ('1967', 'Golaknath', 'Fundamental Rights beyond amendment', False),
        ('1973', 'Kesavananda Bharati', 'Basic structure doctrine', True),
        ('1975', 'Indira Gandhi v. Raj Narain', 'Free and fair elections are basic', False),
        ('1978', 'Maneka Gandhi', 'Just, fair and reasonable procedure', True),
        ('1980', 'Minerva Mills', 'Balance of rights and directives', False),
        ('1994', 'S.R. Bommai', 'Limits on President’s Rule', False),
        ('1997', 'Vishaka', 'Workplace harassment guidelines', False),
        ('2007', 'I.R. Coelho', 'Ninth Schedule open to review', False),
        ('2017', 'K.S. Puttaswamy', 'Privacy is a fundamental right', True),
    ]
    return _fig(_timeline(items, 'tl tl-10'), 'Ten judgments at a glance. Highlighted cases are widely regarded as the most influential.')

FIGS = {
    'preamble-text': preamble_text, 'preamble-anatomy': preamble_anatomy, 'preamble-timeline': preamble_timeline,
    'organs-triangle': organs_triangle, 'organs-table': organs_table,
    'amending-power': amending_power, 'judgments-timeline': judgments_timeline,
}
