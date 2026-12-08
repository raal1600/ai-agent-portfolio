"""Draw the slide pictures: one picture per step of a product's flow, all in one visual language.

Run from the repository root:  python3 scripts/make-slides.py . [slug ...]
Chrome renders each scene at double size and cwebp stores it as assets/products/slides/<slug>-<step>.webp (2000x1250).
Needs Google Chrome and cwebp. Most scenes are drawn with made-up data; a public product can use real screens from
scripts/slide-sources instead. No picture carries a client name.
The number of scenes per product must match the steps of its flow in build-site.py.
"""
import subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import *  # noqa: E402,F403

ROOT = Path(sys.argv[1]).resolve()
ONLY = set(sys.argv[2:])
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
OUT = ROOT / 'assets/products/slides'
SOURCE = lambda name: (ROOT / 'scripts/slide-sources' / f'{name}.webp').as_uri()
PAGE = '<!doctype html><meta charset="utf-8"><style>{css}</style><div class="stage">{body}</div>'
go = '<span class="v">›</span>'
BRACKETS = ''.join(f'<div class="abs" style="{s};width:74px;height:74px;border:4px solid #7fd1c7;border-radius:6px;{c}"></div>' for s, c in [
    ('left:168px;top:98px', 'border-right:0;border-bottom:0'), ('left:1358px;top:98px', 'border-left:0;border-bottom:0'),
    ('left:168px;top:788px', 'border-right:0;border-top:0'), ('left:1358px;top:788px', 'border-left:0;border-top:0')])

DOCS_NAV = ['Add job', 'Find evidence', 'Tailor CV', 'Write letter', 'Check ATS', 'Save CV', 'Export PDFs']
LENS_NAV = ['Capture', 'Scenario', '#What can I afford?', 'Budget fit', '#What if I’m right?', 'At expiry', 'Profit map', 'Odds simulation', '#What if I’m wrong?', 'Risk reward']
SCOUT_NAV = ['!Bounty Scout', 'Discover|1', 'Portals|5', 'Jobs', 'Work', 'Products', 'Skills|7', 'Profile|27', 'Runs']
COACH_NAV = ['Overview', 'Participants', 'Calendar', 'Messages|3', 'Notice board', 'Knowledge base', 'Deviations|6', 'Reports|2']
DC_NAV = ['!AI Datacenter', '#Foundation', '01 Boundaries', '02 Hardware', '03 Networks', '04 Platform',
          '#AI platform', '05 Control plane', '06 Gateway', '#Operations', '07 Operations']
SURVEY_TOP = topnav('Survey explorer', ['Survey', 'Register study'], 0, 'Svenska ▾')
ERP_TOP = topnav('<span style="font-family:Georgia,serif">Example shop</span>', [], 0, pill('Sweden · SEK'))
fields4 = lambda *f: '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px">' + ''.join(f) + '</div>'
row_of = lambda *x: '<div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap">' + ''.join(x) + '</div>'
people = lambda sel=None: rows((('Sara L.', 'Care'), st('On track')), (('Jonas E.', 'Logistics'), st('1 deviation', RED)), (('Mira K.', 'IT'), st('Waiting', GREY)),
                              (('Omar H.', 'Retail'), st('On track')), (('Elsa N.', 'Retail'), st('No plan', RED)), sel=sel, cls='plain')
def dc(on, crumb, title, question, boxes, lines, pick):
    return win(lbl(crumb) + h(title) + sub(question) + seg('Diagram', 'Design notes', 'Mermaid source') + diagram(boxes, lines, pick), 'architecture explorer', DC_NAV, on, theme='t-dc')

SCENES = {
    'survey-map': [
        # Real screens of the public site, captured by script; the header and footer with partner names are left out.
        shot_win(SOURCE('survey-map-1'), 'survey map', theme='t-survey') + chip('• 162 measures in five themes'),
        shot_win(SOURCE('survey-map-2'), 'survey map', theme='t-survey') + chip('51 municipalities · Swedish and Norwegian'),
        shot_win(SOURCE('survey-map-3'), 'survey map', theme='t-survey') + chip('• Three municipalities, side by side'),
        shot_win(SOURCE('survey-map-4'), 'survey map', theme='t-survey') + chip('Every value shows what it is based on'),
        win(term('$ npm run release', '', '✓ end-to-end tests       16 groups passed', '✓ accessibility         WCAG A/AA, 0 violations', '✓ deploy                static site, 0.84 MB',
                 '', '# the same tests again, on the published site', '✓ live check            16 groups passed', '✓ file hashes           all verified'),
            'release gate') + chip('✓ Released only when every check passes', k='a'),
    ],
    'ecommerce-back-office': [
        win(ERP_TOP + lbl('Products &amp; margins') + h('Keep track of price and purchasing.') + sub('Purchase prices from the supplier, chosen target margins and shop prices that the system calculates.')
            + '<div class="notice">The shop’s purchase stop remains. Stock, prices and supplier orders are not changed here.</div>'
            + kpis(('1,150', 'Imported items'), ('1,150', 'Calculated margins'), ('0', 'Negative product margin')), 'back office', theme='t-paper') + chip('• 1,150 products, read-only towards the shop'),
        win(ERP_TOP + h('Prices &amp; margins') + row_of(btn('Set margin for all'), btn('Read the basis', ''))
            + tbl(['Item', 'Purchase price', 'Product margin', 'Target margin', 'Shop price'], [['Cat tree, two levels', '412.50 kr', '222.12 kr', '35 %', '793 kr'], ['Dog bed, oval', '189.00 kr', '101.77 kr', '35 %', '363 kr'],
                  ['Transport cage', '224.00 kr', '96.00 kr', '30 %', '400 kr'], ['Scratching post', '148.00 kr', '79.70 kr', '35 %', '285 kr']], hi=(None, 4), widths='1.7fr 1fr 1fr 1fr 1fr'),
            'back office', theme='t-paper') + chip('Set a target margin and the price follows'),
        win(ERP_TOP + h('Competitor prices') + sub('The lowest verified price for the same product, including VAT')
            + tbl(['Item', 'Our price', 'Lowest competitor', 'Checked'], [['Cat tree, two levels', '793 kr', '699 kr', '09:30'], ['Dog bed, oval', '363 kr', '429 kr', '09:30'], ['Transport cage', '400 kr', '419 kr', '09:00'],
                  ['Scratching post', '285 kr', '279 kr', '09:00']], hi=(None, 2), widths='1.7fr 1fr 1.2fr 1fr'), 'back office', theme='t-paper') + chip('Verified prices · re-read every 30 minutes', k='m'),
        win(ERP_TOP + h('Price ledger') + sub('Nothing is overwritten; every change is a new line')
            + rows(('Cat tree · shop price', '793 kr   09:30'), ('Cat tree · competitor price', '699 kr   09:30'), ('Cat tree · purchase price', '412.50 kr   06:00'),
                   ('Dog bed · target margin', '35 %   yesterday'), ('Dog bed · shop price', '363 kr   yesterday')), 'back office', theme='t-paper') + chip('• Append-only ledger · row-level security'),
        win(ERP_TOP + h('Monitoring') + cols(card(txt('Working now · 2 of 4 groups') + bars(86, 64), 'Exact products'), card(txt('Active · last run 17:51') + bars(72, 58), 'Equivalent products'))
            + tbl(['Monitoring', 'Latest round', 'Status', 'Saved / chosen'], [['Exact · group 1', '17:46', 'Round saved', '10 / 10'], ['Exact · group 2', '17:41', 'Round saved', '10 / 10'],
                  ['Equivalent · group 1', '17:46', 'Round saved', '10 / 10']], widths='1.5fr 1fr 1fr 1fr'), 'back office', theme='t-paper') + chip('AI workers find and judge offers under a versioned contract'),
    ],
    'soherdocs': [
        win(h('Add the job posting') + cols(card(lbl('Job posting') + '<div class="t">AI Product Engineer</div>' + bars(88, 72, 80, 60, 76), '', 'grow'),
            card(rows((ok('Role and company'), ''), (ok('Required skills'), ''), (ok('Responsibilities'), '')) + btn('Analyze job'), 'Ready to analyze')),
            'SoherDocs', DOCS_NAV, 0, theme='t-docs') + chip('• Paste or upload the posting'),
        win(h('Find evidence') + sub('Your saved CV variants, matched to the role')
            + rows(('Backend engineer · variant', pill('92 % match', 'a')), ('Product engineer · variant', pill('84 % match')), ('Data tools · variant', pill('71 % match')), ('IT manager · variant', pill('38 % match')), on=0)
            + pills(('Python', 'o'), ('APIs', 'o'), ('LLM evaluation', 'o'), ('PostgreSQL', 'o'), 'Product thinking'),
            'SoherDocs', DOCS_NAV, 1, theme='t-docs') + chip('Only evidence you have saved'),
        win(h('Tailor the CV') + cols(doc('Tailored CV', 70, 92, 84, 88, 60, 90, 76, a=0), card(lbl('Matched to the role') + pills(('Python', 'a'), ('APIs', 'a'), ('PostgreSQL', 'a'), ('Evaluation', 'a'), 'Leadership')
            + lbl('Left out') + pills('Unrelated roles'), 'Skills')), 'SoherDocs', DOCS_NAV, 2, theme='t-docs') + chip('• Built from your own experience'),
        win(h('Write the letter') + cols(doc('Cover letter', 46, 94, 90, 86, 92, 70, 88, 40), card(rows(('Profile', ok()), ('Job posting', ok()), ('Personal notes', ok())), 'Written from')),
            'SoherDocs', DOCS_NAV, 3, theme='t-docs') + chip('Personal, and true to the profile'),
        win(h('Check ATS readiness') + kpis(('86', 'Readiness score', 1), ('12 / 14', 'Keywords found'), ('3', 'Suggestions'))
            + rows(('Add “API design” to the summary', pill('Suggest')), ('Spell out “LLM” once', pill('Suggest')), ('Move education below experience', pill('Suggest'))),
            'SoherDocs', DOCS_NAV, 4, theme='t-docs') + chip('An advisory check before you send'),
        win(h('Save the CV') + card(field('Name', 'AI Product Engineer · tailored', True) + field('Based on', 'Backend engineer · variant') + btn('Save as new variant'), 'New variant in your knowledge base', 'a'),
            'SoherDocs', DOCS_NAV, 5, theme='t-docs') + chip('• The next application starts further ahead'),
        win(h('Export PDFs') + cols(doc('CV.pdf', 70, 92, 84, 88, 60, 90, a=0), doc('Letter.pdf', 46, 94, 90, 86, 92, 70)) + btn('Download both'),
            'SoherDocs', DOCS_NAV, 6, theme='t-docs') + chip('✓ Two documents, ready to send', k='a'),
    ],
    'robotops-twin': [
        # Real screens of the simulator, taken from the evidence in its public repository.
        shot_win(SOURCE('robotops-twin-1'), 'RobotOps Twin', theme='t-twin', ratio='16/10') + chip('Choose the product and the fault to rehearse'),
        shot_win(SOURCE('robotops-twin-2'), 'RobotOps Twin', theme='t-twin', ratio='16/10', pos='50% 24%') + chip('• Every stage from order to robot, recorded'),
        shot_win(SOURCE('robotops-twin-3'), 'RobotOps Twin', w=1240, theme='t-twin') + chip('The simulated cell, replayed in the browser'),
        shot_win(SOURCE('robotops-twin-4'), 'RobotOps Twin', w=1240, theme='t-twin') + chip('! Outcome uncertain: no second pick is sent', k='w'),
        shot_win(SOURCE('robotops-twin-5'), 'RobotOps Twin', theme='t-twin', ratio='16/10') + chip('✓ The operator reconciles before the next pick', k='a'),
    ],
    'pi-agent-harness': [
        win(cols(doc('Idea: contract review assistant', 82, 94, 70, 88, 62, 90, 76, a=0),
                 card(rows(('Status', pill('Approved', 'a')), ('Sections', '9'), ('Linked', 'Specification')) + txt('Saved as a planning note you can read, edit and approve.'), 'Planning note')),
            'SoherAgent · plan') + chip('The idea becomes a note you can review'),
        win(cols(card(txt('The brief names the outcomes but not the first user. That choice decides the workflow and the acceptance checks.'), 'Critical thinking'),
                 card(txt('Recommend the contract reviewer: every citation can be verified. Ask before narrowing the scope.'), 'Reasoning', 'a'))
            + card(rows(('Contract reviewer', pill('Recommended', 'a')), ('Legal reviewer', ''), ('Procurement analyst', ''), on=0), 'Who should be the first user?'),
            'SoherAgent · plan') + chip('• It explains its thinking, then asks one question'),
        win(cols(doc('Specification', 74, 92, 86, 64, 90, 80, 70, a=0),
                 card(rows(('P1  Import one contract', pill('product')), ('P2  Grounded answers', pill('product')), ('H1  Human review record', pill('review')), ('T1  Fixture-based tests', pill('test')),
                           ('R1  Disable extraction cleanly', pill('recovery'))), 'Requirements')), 'SoherAgent · plan') + chip('A specification where every requirement can be traced'),
        win(h('Ticket plan') + card(rows((ok('T01  Import and citations'), 'depends on nothing'), (ok('T02  Review workflow'), 'after T01'), (ok('T03  Tests and fixtures'), 'after T01'))
            + row_of(btn('Approve the ticket bundle'), btn('Revise', ''), btn('Hold', '')), 'Batch V1-S1 · three tickets', 'a'), 'SoherAgent · plan') + chip('• You approve the ticket plan'),
        win(h('Who reviews the work?') + cols(card(rows(('Role', 'Implementer'), ('May', 'Write inside its lease')), 'Agent A'),
                                               card(rows(('Role', 'Reviewer'), ('May', 'Read only')) + pills(('Separate agent', 'a')), 'Agent B', 'a'))
            + txt('Using the implementer as its own reviewer would weaken the review, so a second agent is chosen.'), 'SoherAgent · plan') + chip('A separate agent is chosen to review'),
        win(h('Authorize one batch') + card(rows(('Authorized', pill('V1-S1 only', 'a')), ('Repair attempts', 'at most 3 cycles'), ('Auto-destroy', 'off'), ('Next batch', pill('Not authorized', 'w')),
                                                 ('Commit, push, deploy', pill('Not authorized', 'w'))) + btn('Authorize exactly this batch'), 'Batch V1-S1', 'a'), 'SoherAgent · authorize')
        + chip('✓ You arm exactly one batch', k='a'),
        win(cols(term('# lease taken: T01 (30 min)', '$ node --test citations.test.mjs', '! ✗ expected a source citation', '', '# fix inside the leased files only', '$ node --test citations.test.mjs', '✓ 12 passing',
                      '', '✓ T01 implemented   checkpoint saved'),
                 card(rows(('parent', pill('Waiting')), ('status', pill('Live', 'o')), ('implementer · T01', pill('Running', 'a'))) + txt('Each worker runs in its own visible terminal tab.'), 'Terminal tabs')),
            'SoherAgent · deliver') + chip('• A restricted worker, under a lease'),
        win(cols(card(rows(('A1  Key obligation has a citation', ok()), ('A2  Renewal date has a citation', ok()), ('A3  Weak evidence flagged', no('No'))), 'Specification review', 'a'),
                 card(txt('Changes required. Back to the implementer: repair cycle 1 of 3.') + pills(('Read-only reviewer', 'o'), 'No redesign', 'No release'), 'Result')),
            'SoherAgent · review') + chip('An independent, read-only review'),
        win(term('✓ T01, T02, T03 delivered and reviewed', '', '! ■ STOP AT THE BATCH BOUNDARY', '! Batch V1-S2 may be ready, but readiness is not authority.', '', '# waiting for a person to authorize the next batch')
            + rows(('Finished', 'batch V1-S1'), ('Next batch V1-S2', pill('Not started', 'w')), ('Commit, push, deploy', pill('Not authorized', 'w'))), 'SoherAgent · stop') + chip('! It stops before anything unauthorized', k='w'),
        win(h('Verified') + kpis(('30 / 30', 'Runtime assertions', 1), ('155 / 155', 'Extension tests', 1))
            + rows(('Reconciliation', 'completion recorded'), ('Lease owners', 'stayed at 1'), ('Stale ownership and replay', 'fenced'), ('Destructive capability', 'false')), 'SoherAgent · verify')
        + chip('✓ 30 of 30 assertions, 155 of 155 tests', k='a'),
    ],
    'blender-asset-director': [
        blender(view=figure_svg()) + chip('“Use the walk cycle we already have on the new character”', y=868),
        win(h('Index') + sub('What the scene and the library already hold') + kpis(('Assets', 'Characters, props, rigs'), ('Motion clips', 'Walks, runs, idles', 1))
            + rows(('Walk cycle · 32 frames', pill('Reusable', 'a')), ('Run cycle · 24 frames', pill('Reusable', 'a')), ('Idle · 96 frames', pill('Reusable', 'a')), on=0),
            'asset director') + chip('• Reuse before generating'),
        win(h('Transfer plan') + card(rows(('Map the bones between the rigs', ok()), ('Keep the feet on the ground', ok()), ('Preserve the timing', ok()), ('Bake to the new character', ok())) + pills(('Reviewed', 'a')), 'Walk cycle → new character', 'a'),
            'asset director') + chip('A plan is reviewed before anything changes'),
        blender(view=figure_svg(True)) + chip('• Grounding and timing checks', 300, 760) + chip('Motion adapted to the new rig'),
        win(h('Compare the transition') + sub('The same two clips, joined four ways')
            + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">' + ''.join(
                f'<div class="card" style="padding:12px;gap:8px{";border-color:#f5a623" if pick else ""}"><div class="view r" style="flex:none;height:150px;min-height:0">{figure_svg()}</div><div class="t" style="font-size:19px">{name}</div></div>'
                for name, pick in (('Hard cut', 0), ('Crossfade', 0), ('Aligned crossfade', 0), ('Director bridge', 1))) + '</div>', 'motion showcase') + chip('✓ A person judges the result', k='a'),
    ],
    'teaching-overlay': [
        win(bars(72, 88, 54, 80, 64, 76), 'Browser', x=120, y=150, w=620, h=400, cls='dim') + win(bars(72, 88, 54, 80, 64), 'Files', x=930, y=110, w=560, h=360, cls='dim')
        + blender(400, 300, 820, 520, cls='bound') + chip('✓ Blender window bound', 430, 238, 'a') + chip('window id · 7f3a-c21e', 880, 846, 'm'),
        blender() + BRACKETS
        + '<div class="abs" style="left:200px;top:455px;width:1200px;height:110px;background:linear-gradient(180deg, transparent, rgba(127,209,199,.22) 78%, rgba(127,209,199,.75) 100%);border-bottom:2px solid #a8e3db"></div>'
        + chip('• Fresh image of the interface', y=880),
        blender(target_cls='pick') + curve('M318 882 C 620 900, 900 760, 1085 322', (1085, 322)) + orb(232, 838) + chip('The agent picks one control', 344, 852),
        blender(target_cls='pick', target_inner='<span class="outline"></span><span class="ring" style="width:150px;height:150px"></span><span class="ring" style="width:230px;height:230px;opacity:.45"></span>')
        + chip('Click here: Add Modifier', 694, 297, 'a')
        + '<svg class="abs" style="left:1034px;top:309px;width:44px;height:30px" viewBox="0 0 44 30"><path d="M0 15h36M26 4l12 11-12 11" fill="none" stroke="#7fd1c7" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        + chip('• Click-through overlay · never takes focus', y=880),
        blender(target_cls='done', target_inner=CURSOR) + chip('✓ The learner made the click', y=880, k='a'),
    ],
    'private-ai-datacenter': [
        dc(0, 'Foundation / View 01', 'Estate boundaries and service ownership', 'Where does customer traffic go, and where is the AI allowed to act?',
           [(60, 40, 220, 'Customer traffic'), (390, 40, 220, 'Tenant services'), (720, 40, 220, 'Management services'), (220, 180, 220, 'AI inference'), (560, 180, 220, 'Storage'), (390, 320, 220, 'Operators')],
           [(0, 1), (1, 4), (2, 4), (2, 3), (5, 2), (5, 3)], 3) + chip('Who owns what, before anything is built'),
        dc(3, 'Foundation / View 04', 'Virtualisation platform and tenant isolation', 'What does one tenant share with another?',
           [(60, 40, 200, 'Tenant A'), (400, 40, 200, 'Tenant B'), (740, 40, 200, 'Tenant C'), (300, 180, 400, 'Cluster with spare capacity'), (150, 320, 260, 'Storage policies'), (590, 320, 260, 'Segmented network')],
           [(0, 3), (1, 3), (2, 3), (3, 4), (3, 5)], 1) + chip('• Tenants share hardware, never data'),
        dc(4, 'AI platform / View 05', 'Local AI control plane and durable state', 'Where do the models run, and where is the state kept?',
           [(380, 30, 240, 'Operator request'), (380, 150, 240, 'AI control plane'), (80, 280, 240, 'Local models'), (380, 280, 240, 'Workflow state'), (680, 280, 240, 'Knowledge store')],
           [(0, 1), (1, 2), (1, 3), (1, 4)], 1) + chip('No data leaves the building'),
        dc(5, 'AI platform / View 06', 'Execution gateway, credentials and approvals', 'How does a proposed action reach a real system?',
           [(60, 160, 220, 'AI control plane'), (390, 160, 220, 'Execution gateway'), (720, 60, 220, 'Hypervisor'), (720, 160, 220, 'Network'), (720, 260, 220, 'Storage'), (390, 310, 220, 'Human approval')],
           [(0, 1), (1, 2), (1, 3), (1, 4), (5, 1)], 1) + chip('• Scoped credentials; every action through one gate'),
        dc(6, 'Operations / View 07', 'Patching, backups, incidents and break-glass', 'What happens when something fails?',
           [(60, 60, 240, 'Planned patch window'), (380, 60, 240, 'Backup and restore test'), (700, 60, 240, 'Incident runbook'), (220, 220, 240, 'Break-glass access'), (540, 220, 240, 'Tenant offboarding')],
           [(0, 1), (1, 2), (2, 3), (3, 4)], 3) + chip('Operations designed in, not added later'),
    ],
    'lens': [
        win(h('Capture') + sub('ACME · session 21 Nov · market closed · share price 130.01 USD')
            + rows((('This capture', 'Taken 21 Nov, 20:22; 2,128 quotes in 28 expiries'), go), (('Data quality', '11 things to note about this capture'), go), (('Strikes captured in each expiry', '1,064 of the 2,270 strikes the page listed'), go))
            + lbl('Earlier captures of ACME') + rows((('21 Nov, 18:43', 'Market closed · 130.01 USD'), go)), 'Lens', LENS_NAV, 0, theme='t-apple') + chip('An agent reads the option chain from the broker tab'),
        win('<div style="display:flex;justify-content:space-between;align-items:center;font:600 21px Inter,sans-serif"><span style="color:var(--acc)">Cancel</span><span>New scenario</span><span style="color:var(--acc)">Done</span></div>'
            + txt('A budget and a price range are enough to start. A target and a probability are optional.')
            + card(field('Amount', '25 000 SEK', True) + pills('37,000 SEK', '190,000 SEK', '370,000 SEK'), 'Budget')
            + card(field('Target share price', '160 USD') + pills('+10%', '+20%', '+30%', '+50%', '52-week high'), 'Target'), 'Lens', w=780, theme='t-apple') + chip('• Your budget and the prices you expect'),
        win(h('Budget fit') + sub('What does my budget buy in each expiry?')
            + tbl(['Expiry', 'Strike', 'Contracts', 'Cost', 'Left over'], [['19 Dec', '135', '3', '23 400 kr', '1 600 kr'], ['16 Jan', '135', '2', '21 900 kr', '3 100 kr'], ['20 Mar', '140', '2', '24 300 kr', '700 kr'],
                  ['19 Jun', '140', '1', '17 800 kr', '7 200 kr']], hi=(1, None)), 'Lens', LENS_NAV, 2, theme='t-apple') + chip('One question per screen, in your own currency'),
        win(h('Profit map') + sub('What is this position worth at every price and date?')
            + heat(['Today', '1 month', '2 months', '3 months', 'Expiry'], ['170', '160', '150', '140', '130', '120'],
                   [[62, 70, 78, 88, 104], [38, 42, 46, 52, 58], [16, 16, 15, 14, 12], [-2, -6, -11, -18, -34], [-14, -20, -27, -35, -54], [-22, -29, -37, -46, -54]]),
            'Lens', LENS_NAV, 4, theme='t-apple') + chip('• Every price and date, in one view'),
        win(h('Risk reward') + sub('What can I lose, and what has to happen for me to break even?')
            + kpis(('− 5 400 kr', 'Most you can lose'), ('147.40', 'Breakeven at expiry'), ('+ 6 400 kr', 'At your target', 1))
            + card(txt('This position pays off if the share is above 147.40 at expiry, 13 % above today. Below 140 you lose what you paid.'), 'In plain words')
            + '<div class="sub" style="margin-top:0">Lens does not recommend or trade.</div>', 'Lens', LENS_NAV, 6, theme='t-apple') + chip('It analyses. You decide.'),
    ],
    'bounty-scout': [
        win(h('Discover') + sub('Portals the weekly bot found. Accept one to start setting it up.') + seg('Candidate|3', 'Rejected|6')
            + rows((('Code review tasks', 'Pays per reviewed pull request · open worldwide'), 'Free ›'), (('Open-source bounty board', 'Issues with a bounty attached · paid through the platform'), 'Free ›'),
                   (('Testing platform', 'Short test assignments · payout to a bank account'), 'Free ›')), 'Bounty Scout', SCOUT_NAV, 0, theme='t-black') + chip('A weekly bot finds new portals'),
        win(h('Portals') + sub('Your portals: set up until they are ready to list jobs.') + seg('Setup|4', 'Qualify|1', 'Blocked|3', 'Ready|5', on=2)
            + rows((('Annotation platform', 'Waiting: no role is open to Sweden right now; recheck when one appears'), 'Free ›'), (('Research panel', 'Waiting: the skills-test email'), 'Free ›'),
                   (('Expert network', 'Waiting: unlocks once you qualify; payout method not shown yet'), 'Free ›')), 'Bounty Scout', SCOUT_NAV, 1, theme='t-black') + chip('• Set up, qualify, blocked or ready'),
        win('<div class="dim" style="display:contents">' + h('Portals') + sub('Your portals: set up until they are ready to list jobs.') + seg('Setup|4', 'Qualify|1', 'Blocked|3', 'Ready|5', on=3)
            + rows((('Code review tasks', 'Ready to list jobs'), 'Free ›'), (('Testing platform', 'Ready to list jobs'), 'Free ›'), (('Open-source bounty board', 'Ready to list jobs'), 'Free ›'), (('Freelance marketplace', 'Ready to list jobs'), 'Free ›'))
            + '<div class="sheet"><div class="h">Code review tasks</div>' + st('Ready') + lbl('Steps')
            + rows((ok('Account created'), ''), (ok('Identity check done'), ''), (ok('Earnings land in a balance'), ''), (ok('Payout check passes'), '<span class="rs">Ticked by the payout check</span>'))
            + lbl('Payout') + txt('Withdrawal to a Swedish bank account.') + '</div></div>', 'Bounty Scout', SCOUT_NAV, 1, theme='t-black') + chip('Ready only when the portal can pay you'),
        win(h('Jobs') + sub('Jobs on your ready portals. Accept one to apply, or to answer a buyer.') + seg('Candidate|2', 'Setup|0', 'Qualify|0', 'Blocked|0', 'Applied|1', 'Ready|0', 'Rejected|1')
            + rows((('Fix a flaky payment test', '5 of 5 rules pass · about 3 hours'), '$120 ›'), (('Add CSV export to a report', '5 of 5 rules pass · about 5 hours'), '$200 ›')), 'Bounty Scout', SCOUT_NAV, 2, theme='t-black')
        + chip('• Five rules per job; code owns the numbers'),
        win(h('Runs') + sub('What each bot did, and what it handed off.') + seg('Discover|1', 'Portals|3', 'Jobs|76', 'Products|0', 'Skills|0', 'Profile|0', on=1)
            + rows((('Wed 2 Dec, 08:00 · this Mac', 'Portals: checked 4 portals; 3 ready'), '3 handed off ›'), (('Tue 1 Dec, 08:00 · this Mac', 'Portals: checked 4 portals; 3 ready'), '3 handed off ›'),
                   (('Mon 30 Nov, 08:00 · this Mac', 'Portals: checked 4 portals; 3 ready'), '3 handed off ›')), 'Bounty Scout', SCOUT_NAV, 7, theme='t-black') + chip('No run fails silently'),
    ],
    'coaching-portal': [
        win(panes(rows((('Sara L.', 'Decided 1 Sep'), st('On track')), (('Jonas E.', 'Decided 1 Sep'), st('On track')), (('Mira K.', 'Not decided'), st('Not sent', AMBER)),
                       (('Omar H.', 'Decided 1 Sep'), st('No plan', RED)), sel=0, cls='plain'),
                  txt('The provider’s plan gives 16 of 30 hours per week.') + lbl('Decision, version 1')
                  + kv(('Start', '2026-09-08'), ('Coach', 'Kim Coach'), ('Direction', 'Warehouse and logistics'), ('Scope', '30 h/week'), ('Required', 'Individual meeting, seminar, workshop')) + btn('New decision')),
            'coaching portal', ['Assignments|1', 'Messages', 'Incoming reports'], 0, theme='t-light') + chip('• The authority’s decision starts the work'),
        win(panes(seg('Week', 'Plan', 'End date', on=1) + people(1), txt('The plan gives 30 hours per week, as the authority requires.') + lbl('Monday')
                  + rows((('Individual meeting', '11:00–12:00 · Phone · mandatory'), '1 h'), (('Job search', '13:00–17:00 · Remote'), '4 h')) + lbl('Tuesday')
                  + rows((('Job search', '08:00–12:00 · Remote'), '4 h'), (('Contact employers', '13:00–17:00 · Remote'), '4 h')) + btn('Add activity')),
            'coaching portal', COACH_NAV, 1, theme='t-light') + chip('The coach plans from the decision, in versions'),
        win(row_of(h('Jonas E. · week 49'), seg('Agenda', 'Calendar', on=1))
            + cal(('Mon 30/11', ['*Individual meeting 11:00', 'Job search 13:00']), ('Tue 1/12', ['Job search 08:00', 'Contact employers 13:00']), ('Wed 2/12', ['*Seminar 11:00', 'Applications 13:00']),
                  ('Thu 3/12', ['Job search 08:00', '*Workshop 13:00']), ('Fri 4/12', ['Study visit 08:00', 'Weekly summary 13:00'])),
            'coaching portal', COACH_NAV, 2, theme='t-light') + chip('• The plan becomes the schedule'),
        win(panes(seg('Week', 'Plan', 'End date') + people(1), lbl('Attendance, week 49')
                  + rows(('Mon 30/11 · Individual meeting', st('Completed')), ('Wed 2/12 · Seminar', st('Completed')), ('Thu 3/12 · Workshop', st('Absent, unreported', RED)), ('Fri 4/12 · Weekly summary', st('Upcoming', GREY)))
                  + txt('3 of 6 sessions completed.')), 'coaching portal', COACH_NAV, 1, theme='t-light') + chip('Every session gets an outcome'),
        win(txt('6 deviations with high severity and 2 reports to send. Start with Deviations.')
            + rows(('Deviations', '12 ›'), ('Reports to send', '2 ›'), ('Participants without a plan', '2 ›'), ('Unread messages', '3 ›'))
            + lbl('Deviations by type') + hbars(('Plan missing', 60, RED), ('No coach contact', 60, RED), ('Unreported absence', 20, RED)) + btn('Run the watch'),
            'coaching portal', COACH_NAV, 0, theme='t-light') + chip('• A nightly watch flags deviations early'),
    ],
}


def render(job):
    slug, index, body, tmp = job
    html, png, webp = tmp / f'{slug}-{index}.html', tmp / f'{slug}-{index}.png', OUT / f'{slug}-{index}.webp'
    html.write_text(PAGE.format(css=css((ROOT / 'assets/fonts').as_uri()), body=body))
    subprocess.run([CHROME, '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=2', '--window-size=1600,1000', f'--user-data-dir={tmp}/p-{slug}-{index}',
                    '--virtual-time-budget=4000', f'--screenshot={png}', html.as_uri()], check=True, capture_output=True)
    subprocess.run(['cwebp', '-quiet', '-q', '86', '-resize', '2000', '1250', str(png), '-o', str(webp)], check=True)
    return f'{webp.relative_to(ROOT)}  {webp.stat().st_size // 1024} KB'


OUT.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as d:
    jobs = [(slug, i, body, Path(d)) for slug, scenes in SCENES.items() if not ONLY or slug in ONLY for i, body in enumerate(scenes, 1)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for line in pool.map(render, jobs):
            print(line)
print(len(jobs), 'slides;', ', '.join(f'{s}:{len(v)}' for s, v in SCENES.items()))
