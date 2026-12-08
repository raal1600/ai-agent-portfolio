"""Generate the portfolio's static pages. Run from the repository root: python3 scripts/build-site.py ."""
import html, sys
from pathlib import Path

ROOT = Path(sys.argv[1])
# A short fingerprint of the stylesheet and the script. It goes into their links, so a browser that still holds
# an older copy fetches the new one together with the new page.
import hashlib
ASSET_VERSION = hashlib.sha256(b''.join((ROOT / 'assets' / n).read_bytes() for n in ('style.css', 'site.js'))).hexdigest()[:10]
LINKEDIN = 'https://www.linkedin.com/in/rami-halabi-2a5573195/'
GITHUB = 'https://github.com/raal1600'
e = html.escape


AREAS = [
    ('data', 'Data and analysis',
     'Research data often sits in spreadsheets that only the researchers can read. I build tools that put aggregated data on a map '
     'without losing track of where each number came from: every value is checked against its source, and the published site is '
     'tested before and after it goes live.'),
    ('business', 'Business systems',
     'Small teams need tools that answer one question well: what something costs, what it should sell for, what others charge, or '
     'which version of a document to send. I keep the rules in the database, keep people in charge of decisions, and never let a '
     'tool change live data without approval.'),
    ('simulation', 'Simulation and robotics',
     'In automation, the hard bugs appear when a machine and the software around it disagree about what happened. I build '
     'simulators that make those moments repeatable, so a team can rehearse recovery before it costs anything.'),
    ('agents', 'AI agent tooling',
     'Agents are useful when they work inside clear limits. My agent tooling makes the limits explicit: the agent proposes, a '
     'person approves, and every step leaves evidence that can be checked afterwards.'),
    ('creative', 'Design and 3D tooling',
     'An agent can take over the repetitive parts of 3D work while a person keeps creative control. These tools let a coding '
     'agent reuse assets and adapt motion in Blender, or point at the interface while the learner makes every click.'),
    ('architecture', 'Architecture',
     'A design has to be clear enough for others to challenge before anything is built. I write architecture as editable '
     'diagrams, with notes on why each boundary exists and what happens when something fails.'),
]


PRODUCTS = [
    dict(slug='survey-map', area='data', name='Bilingual survey map', short='Survey map',
         idea='A map and data tool that presents a cross-border youth survey for 51 municipalities, in Swedish and Norwegian.',
         tags=['Python', 'JavaScript', 'Leaflet', 'GeoJSON', 'Playwright', 'axe'],
         when='Aug – Oct 2026', status='Working version delivered for the research team’s review', source='Private source; live site belongs to the project',
         problem=['A research team had its survey results in one large workbook: 162 measures across five themes, broken down by municipality, gender and group, for municipalities on both sides of a national border. They wanted people outside the team to explore the results on a map, in both languages, without a server to run and without any risk of the numbers drifting from the source.',
                  'The idea: convert the workbook once through a checked Python pipeline, publish the result as a small static site, and test every measure in a real browser before and after each release.'],
         flow=[('Choose a measure', '162 measures in five themes'), ('Read the map', '51 municipalities, coloured by value'), ('Compare', 'Several municipalities side by side'),
               ('Table', 'Every value with what it is based on'), ('Release gate', 'Tests before and after publishing')],
         built=['The Python import that reads the workbook, validates it against a schema, applies the researchers’ documented corrections and prepares the geography.',
                'The map, table, occupational profile and multi-municipality comparison, with shareable links that keep every selection.',
                'Swedish and Norwegian text throughout, keyboard support and a phone layout.',
                'The release workflow: tests before publishing, then the same tests against the live address, plus a manifest of file hashes.',
                'Rounds of feedback and accessibility review with the researchers.'],
         stack=['Python', 'shapely', 'pyproj', 'pyshp', 'JavaScript (ES modules)', 'Leaflet', 'GeoJSON', 'Playwright', 'axe-core', 'GitHub Actions', 'Static hosting'],
         quality=['All 8,262 municipal source cells, 486 totals and 450 standard deviations reconciled against the original workbook with an independent reader.',
                  '12 unit test groups and 16 browser E2E groups, covering every measure on the map and in the table.',
                  'Automated WCAG A/AA checks with axe, keyboard and focus tests, and layouts at 320, 390, 1280 and 1366 px.',
                  'Each release records the exact version and a hash for every published file.'],
         limits=['Some municipal values are withheld until the researchers confirm them.',
                 'Part of the Norwegian data and metadata is waiting for the researchers’ final confirmation.',
                 'The cohort study data has not been delivered yet, so that view is empty.',
                 'A manual screen-reader review and a formal accessibility statement are still to do.']),

    dict(slug='ecommerce-back-office', area='business', name='E-commerce back office', short='Back office',
         idea='Purchase costs, target margins and competitor prices for a 1,150-product online shop, in one read-only dashboard.',
         tags=['PostgreSQL', 'PL/pgSQL', 'Supabase', 'Cloudflare Workers', 'JavaScript'],
         when='Sep 2026 – present', status='Live for one shop; AI monitoring paused', source='Private source',
         problem=['A dropshipping shop sells products it never holds. Supplier costs change, competitors change their prices, and the shop platform has no view of margins. The owner needed to see, for each product, what it costs, what it should sell for and what others charge, without any tool touching the live shop.',
                  'The idea: let PostgreSQL own the rules. Workers, both AI agents and a plain price refresher, can only call validated database functions. Every observation is kept, and the dashboard only reads.'],
         flow=[('Catalogue and costs', '1,150 products, read-only towards the shop'), ('Margins', 'Set a target and the price follows'), ('Competitor prices', 'Verified prices, re-read every 30 minutes'),
               ('Price ledger', 'Append-only history behind row-level security'), ('AI workers', 'Agents find and judge offers under a versioned contract')],
         built=['The data model and 41 versioned migrations, with the domain logic in validating PL/pgSQL functions in a private schema.',
                'Margin calculation in whole öre, editable margin targets and a preview of every price change before it is saved.',
                'Competitor price monitoring: exact matches by EAN, judged equivalent products, seller coverage and an adaptive work queue.',
                'A Cloudflare Worker that re-reads verified offers from the page’s structured data, with sites that earn or lose automatic refresh.',
                'A versioned contract for the AI workers, published by migration, with rollback scripts for each version.'],
         stack=['PostgreSQL 17', 'PL/pgSQL', 'Supabase Auth', 'Row-level security', 'pg_cron', 'Cloudflare Workers', 'Browser Rendering', 'Hyperdrive', 'Cloudflare Pages', 'JavaScript', 'Python', 'GitHub Actions'],
         quality=['About 3,800 lines of SQL tests across the migrations, run in CI.',
                  '92 JavaScript test cases for the dashboard and the price refresher.',
                  'Three CI workflows: SQL tests, dashboard checks and deploy, and the price refresher.',
                  'A deployment log of verified checkpoints that the workers read before they act.'],
         limits=['Shop catalogue and supplier costs are imported by hand; there is no live supplier API.',
                 'Finding new competitor offers depends on AI scheduled tasks, which are paused right now. The refresher only re-reads offers that were already verified.',
                 'Competitor prices exclude shipping, and the margin excludes payment fees and overhead.']),

    dict(slug='soherdocs', area='business', name='SoherDocs', short='SoherDocs',
         idea='Turn one job posting and your saved CV knowledge into a tailored CV, a cover letter, an ATS check and PDFs.',
         tags=['Next.js', 'TypeScript', 'PostgreSQL', 'Drizzle', 'Playwright'],
         when='Jun – Jul 2026', status='In development; private source', source='Private source, available for supervised review',
         problem=['Tailoring a CV and a letter for every application is slow, and generic AI writing invents experience the applicant does not have.',
                  'The idea: keep a knowledge base of saved CV variants, tailor only from that evidence, check the result, and export ready-to-send PDFs.'],
         flow=[('Add job', 'Paste or upload the posting'), ('Find evidence', 'Search saved CV variants'), ('Tailor CV', 'Match profile skills to the role'), ('Write letter', 'From profile, job and personal notes'),
               ('Check ATS', 'Score and improve'), ('Save CV', 'Keep it as a new variant'), ('Export PDFs', 'Download both documents')],
         built=['A multi-user platform with authentication, private storage and ownership checks on every record.',
                'Profile import with validation and a reviewed diff before anything is applied.',
                'Consent controls for any data used to improve the product.',
                'Document generation and PDF export.'],
         stack=['Next.js', 'React', 'TypeScript', 'PostgreSQL', 'Drizzle ORM', 'Nunjucks', 'Vitest', 'Playwright'],
         quality=['About 11,200 lines of unit, visual and E2E tests in the repository.',
                  'Each planned slice ships only after the type check, the test suites and a browser smoke test pass.'],
         limits=['The ATS score is advisory. It is not an employer’s result or a hiring prediction.',
                 'The source is private. I can arrange a supervised review.']),

    dict(slug='robotops-twin', area='simulation', name='RobotOps Twin', short='RobotOps Twin',
         idea='A deterministic simulator for a warehouse robot cell, built to rehearse what happens when the robot and the software disagree.',
         tags=['Python', 'FastAPI', 'PostgreSQL', 'RabbitMQ', 'OPC UA', 'Blender'],
         when='Oct 2026', status='Acceptance criteria met at an audited revision', source='Public source (link on request)',
         problem=['When a robot finishes a pick but its confirmation is lost, the warehouse system cannot tell whether the order is done. Cases like this are rare, and expensive to reproduce on real hardware.',
                  'The idea: simulate the cell deterministically, inject faults on purpose, and make the operator confirm the outcome with fresh evidence before the workflow moves on.'],
         flow=[('New test', 'Choose the cell, product and fault scenario'), ('Durable workflow', 'Plans the pick, sends commands, records every step'),
               ('Simulated cell', 'Blender scene with six tools and injected faults'), ('Verification', 'Fresh observation checks the result'),
               ('Investigation', 'The operator reconciles before the next pick')],
         built=['A FastAPI and WebSocket backend over a durable workflow in PostgreSQL and RabbitMQ.',
                'An OPC UA interface to the simulated cell.',
                'A synthetic robot cell in Blender with six product families, six tools and three camera views, replayed read-only in the browser.',
                'The investigation flow: what happened, the evidence, and manual inspection, kept separate from possible explanations.',
                'A Windows desktop app for the same workspace.'],
         stack=['Python 3.13', 'FastAPI', 'Pydantic', 'psycopg', 'PostgreSQL', 'RabbitMQ', 'asyncua (OPC UA)', 'WebSockets', 'Blender', 'Playwright', 'uv'],
         quality=['Two clean 831-case test runs on Linux and all 169 required acceptance criteria met at the audited revision.',
                  'About 11,000 lines of tests, including runs against real Blender, PostgreSQL and RabbitMQ.',
                  'Linux and Windows CI with ruff, mypy, bandit and pip-audit.'],
         limits=['The cell is synthetic and based on public sources. It is not connected to real robot hardware.',
                 'Only one robot cell can be selected today, although the registry supports more.']),

    dict(slug='pi-agent-harness', area='agents', name='SoherAgent', short='SoherAgent',
         idea='A governed delivery harness for coding agents: an exact authorized batch, leased work, independent review and hard stops.',
         tags=['TypeScript', 'Node.js', 'Pi SDK', 'Obsidian'],
         when='Jul 2026', status='Working extension suite; private source', source='Private source, available for supervised review',
         problem=['Coding agents work fast, but without limits they commit, deploy or widen the scope on their own.',
                  'The idea: the agent can only act on a batch that a person authorized exactly. Work runs under a lease, an independent reviewer checks it, and the harness stops before anything that was not approved.'],
         flow=[('Idea', 'The idea becomes a note you can review'), ('Ask', 'It explains, then asks one question'), ('Spec', 'A specification with traceability'), ('Tickets', 'You approve the ticket plan'),
               ('Reviewer', 'A separate agent is chosen to review'), ('Authorize', 'You arm exactly one batch'), ('Deliver', 'A restricted worker under a lease'),
               ('Review', 'An independent, read-only check'), ('Stop', 'It halts at the batch boundary'), ('Verify', 'The captured test results')],
         built=['An extension suite of about 8,500 lines: a control plane with capability gates, deterministic phase routing and resumable sessions.',
                'Cross-process leases, bounded parallel agents and hard stops before commits, deployment, destructive actions or scope changes.',
                'Obsidian knowledge tools with bounded retrieval, path controls and approved changes only.',
                'Each worker agent runs in its own visible terminal tab, with a status view beside the parent.',
                'A continuity note per session, so work resumes after the context is compacted or the terminal restarts.'],
         stack=['TypeScript', 'Node.js', 'Pi Extension SDK', 'Obsidian', 'Node test runner'],
         quality=['155 of 155 extension tests pass (<a href="../evidence/pi-agent-harness/pi-extension-tests.txt">test output</a>).',
                  '30 of 30 runtime assertions pass in a public synthetic runner (<a href="../evidence/pi-agent-harness/runtime-behavior.json">result</a>, <a href="../evidence/pi-agent-harness/runtime-scenario.mjs">runner</a>).',
                  'Evidence captured on 24 July 2026 by importing the private modules into the public runner.'],
         limits=['The planning steps (idea, ask, specification, tickets, reviewer) show a proposed mode. Authorize, deliver, review and stop are implemented.',
                 'The pictures are drawn for this page around a made-up project. The figures on the last slide are the actual captured test results.',
                 'The test evidence does not prove a full live conversation or a production deployment.',
                 'The source is private. I can arrange a supervised review.']),

    dict(slug='blender-asset-director', area='creative', name='Blender Asset Director', short='Asset Director',
         idea='Gives a coding agent a small Blender production team: reuse assets, adapt motion, plan shots and review the result.',
         tags=['Python', 'Blender', 'MCP', 'Codex skill'],
         when='Sep 2026', status='v0.5.0 released; v0.6 in development', source='<a href="https://github.com/raal1600/blender-asset-director">Public source</a>',
         problem=['Agents that build 3D scenes tend to generate everything from scratch, even when suitable assets already exist. And moving an animation from one character rig to another often breaks the footwork and timing.',
                  'The idea: index what the scene and library already have, plan the transfer and have it reviewed, then adapt the motion with explicit checks, and keep technical tests separate from a person’s judgement of the performance.'],
         flow=[('Prompt and scene', 'Start from what already exists'), ('Index', 'Assets and motion clips'), ('Plan', 'Reviewed transfer plan'),
               ('Adapt', 'Retarget with grounding and timing checks'), ('Review', 'The real result: four transitions, side by side')],
         video={5: 'assets/products/video/blender-asset-director-review'},
         video_label='Recording: two motion clips joined four ways, as a hard cut, a crossfade, an aligned crossfade and the Director bridge',
         built=['A Python package and command-line tool with no third-party dependencies, plus an installer.',
                'One agent skill that loads seven roles as needed: director, scout, performance, camera, lighting, editing and continuity.',
                'Motion retargeting with reference-frame conversion, optional foot grounding, and fixes for import timing and clip endpoints.',
                'Full-clip sequencing with a reviewed bridge between clips, and a public technical lab on GitHub Pages.'],
         stack=['Python 3.11', 'Blender', 'Blender MCP', 'Codex skills', 'GitHub Actions', 'GitHub Pages'],
         quality=['523 test functions, including Blender component tests and end-to-end job tests in CI.',
                  'Releases are published only after the complete CI suite passes, and the public installer is checked after each release.'],
         limits=['A technically correct transfer is not proof of natural movement; unsuitable source clips still look wrong.',
                 'Video-to-motion capture and live streaming are not implemented.',
                 'The installer still installs v0.5.0; the development branch is ahead of it.']),

    dict(slug='teaching-overlay', area='creative', name='Blender Teaching Overlay', short='Teaching Overlay',
         idea='A Windows MCP server that lets an AI tutor point at Blender’s interface while the learner makes every click.',
         tags=['C#', '.NET 10', 'MCP', 'Windows'],
         when='Sep 2026', status='Early source release for Windows', source='<a href="https://github.com/raal1600/blender-teaching-overlay-mcp">Public source</a>',
         problem=['Following a Blender tutorial means hunting for small controls. Letting an agent take over the mouse would be quicker, but it takes away the learning and puts the user’s work at risk.',
                  'The idea: the agent can see Blender and point, but it cannot click, type or change the scene. The learner does every step.'],
         flow=[('Find Blender', 'Discover and bind one window'), ('Capture', 'A fresh image of the interface'), ('Decide', 'The agent picks the control'),
               ('Point', 'Click-through pointer, outline and label'), ('Learner clicks', 'Optionally verified through Blender MCP')],
         built=['The MCP server in C# on .NET 10, with strict tool schemas over local stdio.',
                'Window capture through Windows Graphics Capture and Direct3D 11, with correct coordinates at 100 to 200 % display scaling and on monitors with negative positions.',
                'A click-through overlay that never takes focus, so the learner keeps full control.',
                'PowerShell build and test scripts that use a pinned SDK and committed lockfiles.'],
         stack=['C#', '.NET 10', 'Windows Graphics Capture', 'Direct3D 11', 'MCP (stdio)', 'PowerShell', 'GitHub Actions'],
         quality=['Automated tests for coordinates and rounding, window identity, snapshot expiry and race conditions, and the MCP protocol.',
                  '12 test groups passed, including a real guided lesson, on the original test machine.',
                  'Windows CI builds and tests every change.'],
         limits=['Validated on one Windows 11, Blender 5.2.1, 150 % scaling setup so far.',
                 'No installer yet; it is built from source.',
                 'HDR displays, separate Blender dialog windows and ARM64 are not supported.']),

    dict(slug='private-ai-datacenter', area='architecture', name='Private AI Datacenter', short='AI Datacenter',
         idea='A reference design for running AI workflows on premises, in 18 linked views from hardware to tenant offboarding.',
         tags=['Mermaid', 'HTML', 'JavaScript', 'Python'],
         when='Sep 2026', status='Reference design; not deployed', source='<a href="https://github.com/raal1600/private-ai-datacenter">Public source</a>',
         problem=['Organisations want AI to help run their infrastructure, but they cannot send data out or let the AI hold broad credentials.',
                  'The idea: keep customer traffic, estate management and AI inference on separate planes, and let the AI act only through a gateway that scopes every credential and records every request.'],
         flow=[('Boundaries', 'Estate, networks and service ownership'), ('Platform', 'VMware with tenant isolation'),
               ('AI control plane', 'Local models and durable workflow state'), ('Execution gateway', 'Scoped credentials and approvals'),
               ('Operations', 'Patching, backups, incidents and break-glass')],
         built=['18 editable Mermaid diagrams, each with design notes and source references.',
                'A self-contained explorer with search, zoom and pan, fullscreen and exports, and no framework, backend or tracking.',
                'A hardware memory worksheet, an automation acceptance catalogue and an offline ZIP.'],
         stack=['HTML', 'CSS', 'JavaScript', 'Mermaid', 'SVG', 'Python', 'GitHub Actions', 'GitHub Pages'],
         quality=['Structural validation and browser regression tests run in CI before publishing.',
                  'Rendered SVGs ship with a manifest of their Mermaid source hashes.'],
         limits=['A design only. Nothing is deployed, and the hardware figures are worksheet estimates.']),

    dict(slug='lens', area='data', name='Lens', short='Lens',
         idea='Analyse an option before buying it: a browser agent captures the chain, and a dashboard turns it and your own inputs into tables and simulations.',
         tags=['TypeScript', 'React', 'Supabase', 'Cloudflare'],
         when='Nov 2026', status='Private tool, live for its owner', source='Private source',
         problem=['Judging an option means comparing dozens of contracts across strikes and expiries, and the numbers a broker shows do not say what must happen for a purchase to pay off.',
                  'The idea: capture the option chain once, then answer one question at a time from the owner’s own inputs, with every figure explained in plain words. Lens analyses. It never places orders and never recommends what to buy.'],
         flow=[('Capture', 'An agent reads the option chain'), ('Scenario', 'Your budget and the prices you expect'), ('What can I afford?', 'What the budget buys in each expiry'),
               ('What if I’m right?', 'Worth at every price and date'), ('What if I’m wrong?', 'What you can lose, in plain words')],
         built=['A pricing and analysis engine in pure TypeScript that runs in the browser, with one function per analysis.',
                'A capture step where a browser agent reads the option chain from the broker’s page and sends it to the backend.',
                'A Supabase backend that stores captures, scenarios and settings, and fetches price history and currency rates.',
                'The dashboard, deployed as a Cloudflare Worker with static assets.'],
         stack=['TypeScript', 'React', 'Vite', 'Observable Plot', 'PostgreSQL (Supabase)', 'Supabase Edge Functions', 'Cloudflare Workers', 'Vitest'],
         quality=['A recorded capture and reference results that the engine must reproduce in its tests.',
                  'Each analysis is documented with the question it answers and how it is computed.'],
         limits=['Built for one owner and one broker’s page.',
                 'It covers buying call options. It gives no investment advice and places no orders.']),

    dict(slug='coaching-portal', area='business', name='Coaching portal', short='Coaching portal',
         idea='An MVP for providers of an employment programme: the decision becomes a plan, the plan becomes the schedule, and a nightly watch flags deviations early.',
         tags=['Next.js', 'Prisma', 'Supabase', 'Cloudflare Workers'],
         when='Dec 2026', status='Deployed MVP on made-up data', source='Private source',
         problem=['Providers of employment coaching follow each participant through decisions, plans, sessions and reports, often in spreadsheets. A missed session or a late report can end in a sanction.',
                  'The idea: one chain from the authority’s decision to the coach’s plan, to the schedule, to an outcome for every session, with a watch that tells management about deviations before they become a problem.'],
         flow=[('Decision', 'The authority’s decision starts the work'), ('Plan', 'The coach plans from it, in versions'), ('Schedule', 'The plan becomes the schedule'),
               ('Outcome', 'Every session gets an outcome'), ('Watch', 'A nightly watch flags deviations')],
         built=['Five roles (participant, coach, management, the authority and administrator), each with its own set of modules.',
                'Plans kept in versions, a schedule with attendance, messages with attachments, a notice board and a knowledge base.',
                'A watch that runs every night on a scheduled Worker and flags deviations.',
                'Sign-in through Supabase Auth, where only the administrator creates users and can view the app as another user.'],
         stack=['Next.js', 'React', 'TypeScript', 'Prisma', 'PostgreSQL (Supabase)', 'Supabase Auth', 'Cloudflare Workers', 'Vitest'],
         quality=['Tests for the rules behind the watch, the schedule, conversations, decisions and the glossary.',
                  'One vocabulary across the database, the code and the screens.'],
         limits=['An MVP built as a basis for discussion. It runs on made-up data.',
                 'No integration with the authority’s own systems.']),

    dict(slug='bounty-scout', area='agents', name='Bounty Scout', short='Bounty Scout',
         idea='Finds short, remote, platform-paid coding work, checks every job against five rules and shows it on a private dashboard.',
         tags=['Node.js', 'Supabase', 'Cloudflare Workers', 'Playwright'],
         when='Nov 2026', status='Private tool, running on a schedule', source='Private source',
         problem=['Paid coding tasks are spread over many portals. Most turn out not to pay out to where you live, and checking them by hand takes longer than the work.',
                  'The idea: scheduled agents read the portals, code applies the rules and owns every number, and a portal counts as ready only when it has shown that it can pay.'],
         flow=[('Discover', 'A weekly bot finds portals'), ('Portals', 'Set up until they are ready'), ('Payout check', 'Ready only when the portal can pay'),
               ('Jobs', 'Five rules for every job'), ('Runs', 'What each bot did and handed off')],
         built=['Scheduled agents for discovery, portals, jobs and skills, reading pages in a real browser or through an API.',
                'A status rule that lives in the database and is mirrored in code and tests. A bot can never mark something as ready or approved.',
                'A dashboard with one pattern throughout: a list, and a sheet with everything about a row, updating by itself.',
                'A run log where every run is closed: by success, by failure or by a watchdog.'],
         stack=['Node.js', 'PostgreSQL (Supabase)', 'Cloudflare Workers', 'Playwright', 'Scheduled coding agents', 'Node test runner'],
         quality=['Tests for the status rules, the portal checks and the page parsers, run on saved pages.',
                  'The model only judges. Timestamps, thresholds, scores and statuses come from code and one rules file.'],
         limits=['Built for one person’s situation and country.',
                 'It finds and checks work. Applying for it and doing it stay with the person.']),
]

AREA_NAME = {k: n for k, n, _ in AREAS}
# Dark is the default. The saved choice is applied before the page paints, so a light page never flashes dark.
THEME_BOOT = ("(function(){var d=document.documentElement;d.classList.add('js');"
              "try{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')d.dataset.theme=t}catch(e){}})();")
SUN = ('<svg class="icon-sun" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="3" fill="none" stroke="currentColor" stroke-width="1.5"/>'
       '<path d="M8 1v1.6M8 13.4V15M1 8h1.6M13.4 8H15M3 3l1.1 1.1M11.9 11.9 13 13M3 13l1.1-1.1M11.9 4.1 13 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')
MOON = ('<svg class="icon-moon" viewBox="0 0 16 16" aria-hidden="true" focusable="false">'
        '<path d="M13.5 9.6A5.6 5.6 0 0 1 6.4 2.5a5.6 5.6 0 1 0 7.1 7.1Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>')
THEME_TOGGLE = f'<button class="theme-toggle" type="button" data-theme-toggle>{SUN}{MOON}<span data-theme-label>Light mode</span></button>'


def head(title, description, depth, extra=''):
    up = '../' * depth
    on_products = ' aria-current="page"' if depth == 0 and title.startswith('Rami Halabi') else ''
    on_stack = ' aria-current="page"' if title.startswith('Stack') else ''
    return f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>{THEME_BOOT}</script>
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="preload" href="{up}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css?v={ASSET_VERSION}">
<script src="{up}assets/site.js?v={ASSET_VERSION}" defer></script>{extra}
</head>
<body>
<a class="skip-link" href="#content">Skip to content</a>
<header class="site-header"><div class="wrap">
<p class="brand-line"><a class="brand" href="{up}index.html"><span class="brand-mark" aria-hidden="true">RH</span>Rami Halabi</a><span class="brand-role">Software developer · Stockholm</span></p>
<nav class="site-nav" aria-label="Main">
<a href="{up}index.html"{on_products}>Products</a>
<a href="{up}stack.html"{on_stack}>Stack</a>
<a class="nav-gh" href="{GITHUB}">GitHub</a>
<a class="nav-cta" href="{LINKEDIN}">LinkedIn</a>
{THEME_TOGGLE}
</nav>
</div></header>
"""


def foot(depth):
    up = '../' * depth
    return f"""<footer class="site-footer"><div class="wrap">
<p><span class="brand-small">Rami Halabi</span> · Software developer, Stockholm</p>
<nav class="footer-nav" aria-label="Footer"><a href="{up}index.html">Products</a><a href="{up}stack.html">Stack</a><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a></nav>
<p class="footer-note">Static site, no tracking.</p>
</div></footer>
</body>
</html>
"""


def tags(items):
    return '<ul class="tags">' + ''.join(f'<li>{e(t)}</li>' for t in items) + '</ul>'


def slide_files(p):
    """The slide pictures of a product, one per step of its flow, or None until all of them are made."""
    files = [f'assets/products/slides/{p["slug"]}-{i}.webp' for i in range(1, len(p['flow']) + 1)]
    return files if all((ROOT / f).exists() for f in files) else None


def media(p, up):
    """A product's cover picture: its first slide, or a quiet tile listing the steps of its flow until the slides are made."""
    files = slide_files(p)
    if files:
        return f'<img src="{up}{files[0]}" alt="" width="2000" height="1250" loading="lazy" decoding="async">'
    steps = ''.join(f'<li>{e(t)}</li>' for t, _ in p['flow'])
    return f'<ol class="thumb-steps">{steps}</ol>'


def slides(p):
    """How the product works: one picture per step under a segmented control. Without script it is a swipe strip."""
    files = slide_files(p)
    if not files:
        return ('<ol class="flow" aria-label="Diagram: how ' + e(p['name']) + ' works">'
                + ''.join(f'<li><strong>{e(t)}</strong><span>{e(d)}</span></li>' for t, d in p['flow']) + '</ol>')
    tabs, figs = [], []
    for i, ((t, d), f) in enumerate(zip(p['flow'], files), 1):
        current = ' aria-current="true"' if i == 1 else ''
        tabs.append(f'<li><a href="#slide-{i}"{current}><span class="num">{i:02d}</span><span class="tab-title">{e(t)}</span></a></li>')
        lazy = '' if i == 1 else ' loading="lazy"'
        video = p.get('video', {}).get(i)
        if video:
            # A real recording of this step: silent, started by the visitor, with the same frame as the pictures.
            shown = (f'<video controls muted playsinline preload="none" poster="../{video}.jpg" aria-label="{e(p["video_label"])}">'
                     f'<source src="../{video}.mp4" type="video/mp4"></video>')
        else:
            shown = f'<img src="../{f}" alt="{e(t)}: {e(d)}." width="2000" height="1250"{lazy} decoding="async">'
        figs.append(f'<figure class="slide" id="slide-{i}">{shown}'
                    f'<figcaption><span class="num">{i:02d}</span><strong>{e(t)}</strong><span class="cap">{e(d)}</span></figcaption></figure>')
    return (f'<div class="slides" data-slides><ol class="slide-tabs" aria-label="Steps">{"".join(tabs)}</ol>'
            f'<div class="slide-track" tabindex="0" role="group" aria-label="How {e(p["name"])} works, step by step">{"".join(figs)}</div>'
            '</div>')


def product_page(p, prev, nxt):
    lis = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    body = f"""<main id="content">
<div class="wrap">
<section class="hero product-hero" aria-labelledby="title">
<p class="eyebrow"><a href="../index.html#{p["area"]}">{e(AREA_NAME[p["area"]])}</a></p>
<h1 id="title">{e(p["name"])}</h1>
<p class="lead">{e(p["idea"])}</p>
</section>
<section id="how" aria-label="How it works">{slides(p)}</section>
<section class="section about" id="problem" aria-labelledby="problem-title">
<div><div class="section-head"><h2 id="problem-title">Problem and idea</h2></div><div class="prose">{''.join(f'<p>{x}</p>' for x in p["problem"])}</div></div>
<dl class="facts">
<div><dt>When</dt><dd class="date">{e(p["when"])}</dd></div>
<div><dt>Status</dt><dd>{e(p["status"])}</dd></div>
<div><dt>Source</dt><dd>{p["source"]}</dd></div>
<div id="stack"><dt>Stack</dt><dd>{tags(p["stack"])}</dd></div>
</dl>
</section>
<section class="section panels" aria-label="Details">
<div class="panel" id="built"><h2>What I built</h2><ul>{lis(p["built"])}</ul></div>
<div class="panel" id="quality"><h2>Quality evidence</h2><ul class="checklist">{lis(p["quality"])}</ul></div>
<div class="panel wide" id="limits"><h2>Current limits</h2><ul>{lis(p["limits"])}</ul></div>
</section>
<nav class="next-links" aria-label="More products">
<a class="next-link" href="{prev["slug"]}.html"><span>Previous</span>{e(prev["name"])}</a>
<a class="next-link next" href="{nxt["slug"]}.html"><span>Next</span>{e(nxt["name"])}</a>
</nav>
</div>
</main>
"""
    return head(f'{p["name"]} · Rami Halabi', p['idea'], 1) + body + foot(1)


# One line per area on the home page; the longer text in AREAS is kept for reference.
AREA_LINE = {
    'data': 'Data on a map or in a table, with every number traceable to its source.',
    'business': 'Tools that answer one question well, with the rules kept in the database.',
    'simulation': 'Simulators that make the hard moments between machine and software repeatable.',
    'agents': 'Agents that work inside clear limits: they propose, a person approves.',
    'creative': 'Agents take the repetitive parts of design and 3D work; a person keeps creative control.',
    'architecture': 'Designs clear enough for others to challenge before anything is built.',
}


def index_page():
    areas = []
    for key, name, _ in AREAS:
        items = [p for p in PRODUCTS if p['area'] == key]
        cards = ''.join(
            f'<li class="card"><div class="card-media">{media(p, "")}</div>'
            f'<div class="card-text"><h3>{e(p["name"])}</h3><p>{e(p["idea"])}</p>{tags(p["tags"])}'
            f'<a class="card-link" href="projects/{p["slug"]}.html" aria-label="View {e(p["name"])}">View product</a></div></li>'
            for p in items)
        single = ' single' if len(items) == 1 else ''
        areas.append(f'<section class="area" id="{key}" aria-labelledby="area-{key}"><div class="area-head">'
                     f'<h2 id="area-{key}">{e(name)}</h2><p class="area-intro">{e(AREA_LINE[key])}</p></div>'
                     f'<ul class="cards{single}">{cards}</ul></section>')
    body = f"""<main id="content">
<div class="wrap">
<section class="hero" aria-labelledby="title">
<h1 id="title">Products, built end to end.</h1>
<p class="lead">I am a software developer in Stockholm. I design, build and ship data tools, business systems, simulators and AI agent tooling.</p>
<p class="hero-actions"><a class="button" href="#products">See the products</a><a class="text-link" href="stack.html">How I build</a></p>
</section>
<ul class="proof">
<li><strong>{len(PRODUCTS)} products</strong><span>In {len(AREAS)} areas, each with its own page.</span></li>
<li><strong>Shown, not claimed</strong><span>Every page shows how it works and the evidence behind it.</span></li>
<li><strong>Honest limits</strong><span>What is not finished is written down.</span></li>
</ul>
<div id="products">
{''.join(areas)}
</div>
</div>
</main>
"""
    return head('Rami Halabi · Products', 'Products designed and built by Rami Halabi: data tools, business systems, simulation, AI agent tooling, design and 3D tooling, and architecture.', 0) + body + foot(0)

# The stack page. Each tool is used in a product with its own page (linked), used in a project without a product page
# yet (named), or preferred for new work. Only tools backed by source code, test output or repository history count as used.
STACK_FLOW = [
    ('Interface', 'React with Next.js, Vite or Astro, typed forms and charts.'),
    ('API and auth', 'FastAPI or Next.js routes, Auth.js or Supabase Auth, validated input.'),
    ('Data', 'PostgreSQL with migrations, row-level security and SQL tests.'),
    ('Background work', 'Queues, cron jobs and AI workers that claim work and wait for approval.'),
    ('Delivery', 'GitHub Actions gates every release; Cloudflare, Vercel or Supabase run it.'),
    ('Agents', 'Claude Code, Codex, pi and Hermes, with skills, approval gates and evidence.'),
]

STACK = [
    ('languages', 'Languages',
     'I write most products in Python, TypeScript and SQL, and pick the language by where the work runs: data and services in Python, '
     'web apps and agent tooling in TypeScript, and business rules in the database itself.',
     [('Python', 'Data pipelines, API services, simulators and Blender automation.', ['survey-map', 'robotops-twin', 'blender-asset-director']),
      ('TypeScript', 'Web apps, edge functions and agent tooling, with strict types end to end.', ['soherdocs', 'pi-agent-harness', 'lens', 'coaching-portal']),
      ('JavaScript and Node.js', 'Static sites without a build step, Cloudflare Workers and command-line tools.', ['survey-map', 'ecommerce-back-office', 'bounty-scout']),
      ('SQL and PL/pgSQL', 'Domain rules, validation and jobs inside PostgreSQL, covered by SQL tests.', ['ecommerce-back-office', 'lens']),
      ('C# and .NET', 'A Windows MCP server that captures the screen and draws an overlay.', ['teaching-overlay']),
      ('Shell and PowerShell', 'Install, backup and restore scripts, and Windows build tooling.', ['teaching-overlay', 'hermes-agent'])]),
    ('frontend', 'Frontend',
     'React is my default. I use Next.js when an app needs server rendering, sign-in and API routes in one place, React with Vite '
     'when a client-side app is enough, and Astro for content sites. None of them is a requirement.',
     [('React', 'Component UIs for multi-user apps and dashboards.', ['soherdocs', 'lens', 'coaching-portal']),
      ('Next.js', 'Full-stack apps with authentication and server rendering, on Vercel or Cloudflare Workers.', ['soherdocs', 'coaching-portal']),
      ('Vite', 'Client-side React apps and fast builds.', ['lens', 'coaching-portal']),
      ('Astro', 'Static, bilingual content sites with almost no JavaScript.', ['company-website']),
      ('Tailwind CSS', 'Styling with a shared set of design tokens.', ['rigforge']),
      ('Zod and Zustand', 'Validating form and API input, and small shared client state.', ['soherdocs', 'rigforge']),
      ('Tiptap, Recharts, Observable Plot', 'Rich-text editing, charts and data plots.', ['lens', 'rigforge']),
      ('next-intl and PWA', 'Translated interfaces and installable web apps.', ['rigforge']),
      ('Leaflet and GeoJSON', 'Interactive maps of aggregated data.', ['survey-map']),
      ('React Router, shadcn/ui, TanStack Query, React Hook Form', 'Routing, accessible components, server-state caching and forms in new React apps.', None)]),
    ('backend', 'Backend and APIs',
     'I keep services small and typed: input is validated at the edge, and the contract between client and server is written down '
     'before the code. For new APIs I start from an OpenAPI contract and generate clients from it.',
     [('FastAPI and Pydantic', 'Typed HTTP and WebSocket services with validated models.', ['robotops-twin']),
      ('Next.js route handlers and server actions', 'API routes next to the interface that uses them.', ['soherdocs', 'coaching-portal']),
      ('Cloudflare Workers and Supabase Edge Functions', 'Small services at the edge: ingest, scheduled fetches and webhooks.', ['ecommerce-back-office', 'lens', 'bounty-scout']),
      ('Auth.js and Supabase Auth', 'Sign-in, sessions and argon2 or bcrypt password hashing.', ['soherdocs', 'ecommerce-back-office', 'rigforge']),
      ('JSON Schema (AJV, TypeBox)', 'Validating captured data and agent tool input against a schema.', ['lens', 'pi-agent-harness']),
      ('Stripe, Resend, S3 and Vercel Blob', 'Payments, transactional email and file storage with presigned uploads.', ['company-website', 'soherdocs', 'rigforge']),
      ('OPC UA (asyncua)', 'Talking to industrial equipment the way a real robot cell would.', ['robotops-twin']),
      ('Django, NestJS, Express', 'Django for admin-heavy Python apps, NestJS or Express for TypeScript services.', None),
      ('OpenAPI, Swagger UI, OpenAPI Generator', 'OpenAPI as the API contract, Swagger UI as its interactive documentation, and OpenAPI Generator to produce typed clients.', None)]),
    ('data', 'Databases and data access',
     'PostgreSQL is my database. I use an ORM or direct SQL depending on the project, version every schema change as a migration, '
     'and put access rules in the database with row-level security instead of trusting each client.',
     [('PostgreSQL', 'The system of record, with constraints and tests close to the data.', ['ecommerce-back-office', 'soherdocs', 'robotops-twin', 'lens', 'coaching-portal']),
      ('Supabase', 'Hosted PostgreSQL with Auth, row-level security, pg_cron and Edge Functions.', ['ecommerce-back-office', 'lens', 'bounty-scout', 'coaching-portal']),
      ('Neon, PGlite and embedded PostgreSQL', 'Serverless PostgreSQL in production and real PostgreSQL in tests, without mocks.', ['soherdocs']),
      ('Drizzle ORM', 'Typed queries and migrations in TypeScript apps.', ['soherdocs']),
      ('Prisma', 'Schema, queries and migrations in Next.js apps.', ['coaching-portal']),
      ('psycopg and postgres.js', 'Direct SQL from Python services and Cloudflare Workers.', ['robotops-twin', 'ecommerce-back-office']),
      ('SQLite', 'Local state for agent tooling.', ['pi-agent-harness']),
      ('SQLAlchemy, Alembic, asyncpg, Django ORM', 'ORM and migrations for Python services, or asyncpg where raw speed matters.', None)]),
    ('messaging', 'Messaging and background work',
     'Work that does not need to happen inside a request goes to a queue or a scheduled job, so a slow step never blocks a user. '
     'RabbitMQ is my message broker; for simpler systems the queue lives in PostgreSQL.',
     [('RabbitMQ', 'Events between a workflow engine and the simulated equipment.', ['robotops-twin']),
      ('Work queues in PostgreSQL and pg_cron', 'An adaptive work queue and scheduled maintenance jobs inside the database.', ['ecommerce-back-office']),
      ('Scheduled jobs and AI workers', 'Cron-triggered Workers and scheduled agents that claim work, record every run and stop for approval.', ['ecommerce-back-office', 'bounty-scout', 'lens']),
      ('Celery, aio-pika, amqplib', 'Celery with RabbitMQ as broker in Python, aio-pika for async Python, amqplib from Node.js.', None),
      ('Redis and BullMQ', 'Caching and fast lookups, and BullMQ job queues, which run on Redis rather than RabbitMQ.', None)]),
    ('mobile', 'Mobile',
     'For mobile apps I would use the same React and TypeScript skills, with local storage for offline use and end-to-end tests on real devices.',
     [('React Native, Expo, NativeWind', 'Cross-platform apps with the same component and styling approach as the web.', None),
      ('SQLite, Zustand, TanStack Query', 'Offline data on the device, client state and server-state caching.', None),
      ('Maestro, Appium', 'End-to-end tests of mobile flows.', None)]),
    ('testing', 'Testing and quality',
     'A release goes out only when its checks pass: unit and end-to-end tests, accessibility checks and static analysis run in CI, '
     'and published sites are checked again after they go live.',
     [('Playwright', 'End-to-end tests, recorded demos and browser automation.', ['survey-map', 'soherdocs', 'robotops-twin', 'bounty-scout']),
      ('axe-core and visual regression', 'WCAG 2.2 A/AA checks and pixel comparison of rendered pages.', ['survey-map', 'soherdocs']),
      ('Vitest and Testing Library', 'Unit and integration tests for TypeScript code, with Testing Library for components.', ['soherdocs', 'lens', 'coaching-portal']),
      ('Node test runner', 'Tests for agent extensions without extra dependencies.', ['pi-agent-harness']),
      ('pytest, ruff, mypy, bandit, pip-audit', 'Python tests, linting, type checks and security scans in CI.', ['robotops-twin']),
      ('SQL tests', 'Thousands of lines of tests for database functions and policies.', ['ecommerce-back-office']),
      ('HTTPX, Jest, Supertest', 'API tests for Python and Node.js services.', None)]),
    ('cloud', 'Cloud, hosting and delivery',
     'Every product deploys from GitHub Actions or a scripted deploy, and a failed check stops the release. I prefer managed platforms '
     'for small teams and infrastructure as code once there is more than one environment.',
     [('GitHub Actions', 'CI, gated releases and deploys.', ['survey-map', 'ecommerce-back-office', 'blender-asset-director', 'teaching-overlay', 'lens', 'company-website']),
      ('Cloudflare Workers, Pages, Hyperdrive and Browser Rendering', 'Edge jobs, static hosting, pooled database connections and headless browsers.', ['ecommerce-back-office', 'lens', 'coaching-portal', 'company-website', 'bounty-scout']),
      ('Vercel', 'Next.js hosting with Blob storage, KV and analytics.', ['soherdocs', 'rigforge']),
      ('Supabase', 'Managed PostgreSQL, Auth and Edge Functions.', ['ecommerce-back-office', 'lens', 'coaching-portal']),
      ('GitHub Pages', 'Static sites and documentation, including this one.', ['blender-asset-director', 'private-ai-datacenter']),
      ('Linux servers and systemd', 'A self-hosted agent with services, timers, backups and restore drills.', ['hermes-agent']),
      ('uv and npm workspaces', 'Python environments, lockfiles and multi-package TypeScript repositories.', ['robotops-twin', 'lens']),
      ('Docker, Kubernetes, Terraform', 'Containers for services, and Kubernetes with Terraform when a system outgrows one host.', None)]),
    ('operations', 'Monitoring and security',
     'Security starts with least privilege: row-level security in the database, approval before an agent acts, scanned dependencies. '
     'For running services I add tracing and error reports from the start.',
     [('Row-level security', 'Access rules enforced by PostgreSQL for every request.', ['ecommerce-back-office', 'lens']),
      ('Security scans', 'bandit and pip-audit for Python dependencies and code in CI.', ['robotops-twin']),
      ('Approval gates and audit trails', 'Agents propose, a person approves, and every step leaves evidence.', ['pi-agent-harness']),
      ('Sentry, OpenTelemetry, Prometheus, Grafana', 'Error reports, traces and metrics for services in production.', None),
      ('Pino, structlog', 'Structured logs from Node.js and Python.', None),
      ('OAuth 2.0, OpenID Connect, OWASP practices', 'Standard sign-in and authorisation, and the OWASP checklist for web apps.', None)]),
    ('ai', 'AI and agent engineering',
     'I work with coding agents every day and build the tooling around them: skills that encode how to work, harnesses with capability '
     'gates and approval stops, scheduled agents that do real work, and self-hosted agents I keep running and updated.',
     [('Claude Code', 'Daily coding agent; my own skills and mods, and scheduled agents that run workers and scouting jobs.', ['ecommerce-back-office', 'bounty-scout']),
      ('OpenAI Codex', 'Coding agent driven by repository instructions (AGENTS.md) and Codex skills.', ['blender-asset-director', 'soherdocs']),
      ('pi coding agent', 'Extensions with capability gates, resumable sessions and approval stops, plus maintained patches.', ['pi-agent-harness']),
      ('Hermes Agent', 'Self-hosted on a Linux server, with an overlay patch series, a private skill library and tested backups.', ['hermes-agent']),
      ('MCP servers', 'Tools that give agents safe, narrow access to Blender and the Windows screen.', ['teaching-overlay', 'blender-asset-director']),
      ('Browser agents', 'Agents that read pages in a real browser to capture data or check listings.', ['lens', 'bounty-scout']),
      ('Vercel AI SDK and AI Gateway', 'LLM calls inside an app, with the model chosen behind one gateway.', ['soherdocs']),
      ('PyTorch, TensorFlow, NumPy, Pandas, Polars', 'Models and data processing in Python.', None),
      ('TensorFlow.js, Transformers.js', 'Running models in the browser or in Node.js.', None)]),
]


def stack_page():
    names = {p['slug']: p['short'] for p in PRODUCTS}
    # My own site and agent setup are not products, so they are named without a product page.
    other = {'company-website': '<a href="https://soher.ai/">soher.ai</a>', 'hermes-agent': 'my self-hosted agent server', 'rigforge': 'an earlier app'}
    def where(used):
        if used is None:
            return '<span class="stack-status preferred">Preferred for new work</span>'
        return '<span class="stack-status">Used in</span> ' + ', '.join(other.get(k) or f'<a href="projects/{k}.html">{e(names[k])}</a>' for k in used)
    blocks = []
    for key, title, intro, rows in STACK:
        items = ''.join(f'<li><p class="stack-tool">{e(tool)}</p><p class="stack-how">{e(how)}</p><p class="stack-where">{where(used)}</p></li>'
                        for tool, how, used in rows)
        blocks.append(f'<section class="block" id="{key}" aria-labelledby="{key}-title"><h2 id="{key}-title">{e(title)}</h2>'
                      f'<div class="block-body"><p>{e(intro)}</p><ul class="stack-rows">{items}</ul></div></section>')
    flow = ('<ol class="flow" aria-label="Diagram: the layers of a product, from interface to agents">'
            + ''.join(f'<li><strong>{e(t)}</strong><span>{e(d)}</span></li>' for t, d in STACK_FLOW) + '</ol>')
    body = f"""<main id="content">
<div class="wrap">
<section class="hero" aria-labelledby="title">
<p class="eyebrow">Technical stack</p>
<h1 id="title">How I build full‑stack products.</h1>
<p class="lead">Every layer I work in, from the interface to the agents that help build and run it. Each tool links to the products that use it.</p>
<p class="hero-actions"><a class="button" href="index.html#products">See the products</a></p>
</section>
<section aria-label="End to end">{flow}</section>
{''.join(blocks)}
</div>
</main>
"""
    return head('Stack · Rami Halabi', 'The full-stack tools Rami Halabi uses and prefers, from interface to AI agents, with how each is used and the products that use it.', 0) + body + foot(0)


(ROOT / 'index.html').write_text(index_page())
(ROOT / 'stack.html').write_text(stack_page())
order = [p for key, _, _ in AREAS for p in PRODUCTS if p['area'] == key]
for i, p in enumerate(order):
    (ROOT / 'projects' / f'{p["slug"]}.html').write_text(product_page(p, order[i - 1], order[(i + 1) % len(order)]))
print('wrote', 2 + len(order), 'pages')
