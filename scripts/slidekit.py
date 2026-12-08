"""Building blocks for the slide pictures: one visual language for every product.

A scene is HTML on a 1600x1000 dark stage: usually one app window with content, plus a caption chip.
make-slides.py composes scenes from these blocks and renders them. Everything shown is made up for the picture.
"""
import random

A = '#7fd1c7'


def css(fonts):
    return THEME_AFTER(f'''
@font-face {{ font-family: Inter; font-weight: 100 900; src: url("{fonts}/inter-latin-wght-normal.woff2"); }}
@font-face {{ font-family: Plex; src: url("{fonts}/ibm-plex-mono-latin-400-normal.woff2"); }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; width: 1600px; height: 1000px; overflow: hidden; background: #0a0c0f; }}
body {{ font-family: Inter, sans-serif; color: #f2f3f0; -webkit-font-smoothing: antialiased; }}
.stage {{ position: relative; width: 1600px; height: 1000px; overflow: hidden;
  background: radial-gradient(900px 640px at 66% 40%, rgba(127,209,199,.17), transparent 70%),
              radial-gradient(700px 520px at 14% 92%, rgba(127,209,199,.07), transparent 70%), #0a0c0f; }}
.stage::before {{ content: ""; position: absolute; inset: 0; background-image: radial-gradient(rgba(255,255,255,.075) 1.2px, transparent 1.6px);
  background-size: 34px 34px; -webkit-mask-image: radial-gradient(ellipse 70% 70% at 50% 50%, #000 30%, transparent 100%); }}
.abs {{ position: absolute; }}
.win {{ position: absolute; display: flex; flex-direction: column; border-radius: 22px; overflow: hidden; background: #12161b;
  border: 1px solid rgba(255,255,255,.13); box-shadow: 0 60px 110px -50px rgba(0,0,0,.9), inset 0 1px 0 rgba(255,255,255,.08); }}
.win.dim {{ opacity: .42; }}
.win.bound {{ border-color: {A}; box-shadow: 0 0 0 3px rgba(127,209,199,.35), 0 0 90px 10px rgba(127,209,199,.18), 0 60px 110px -50px rgba(0,0,0,.9); }}
.titlebar {{ flex: none; height: 50px; display: flex; align-items: center; gap: 9px; padding: 0 20px; background: rgba(255,255,255,.045); border-bottom: 1px solid rgba(255,255,255,.08); }}
.titlebar i {{ width: 12px; height: 12px; border-radius: 50%; background: rgba(255,255,255,.2); }}
.titlebar b {{ margin-left: 12px; font: 400 17px Plex, monospace; color: #9aa3ad; }}
.winbody {{ flex: 1; display: flex; min-height: 0; }}
.side {{ flex: none; width: 224px; padding: 22px 16px; display: flex; flex-direction: column; gap: 6px; background: rgba(255,255,255,.03); border-right: 1px solid rgba(255,255,255,.07); }}
.nav {{ height: 42px; border-radius: 11px; display: flex; align-items: center; gap: 12px; padding: 0 14px; font: 500 19px Inter, sans-serif; color: #9aa3ad; white-space: nowrap; }}
.nav::before {{ content: ""; flex: none; width: 14px; height: 14px; border-radius: 4px; background: rgba(255,255,255,.16); }}
.nav.on {{ background: rgba(127,209,199,.14); color: #f2f3f0; }}
.nav.on::before {{ background: {A}; }}
.main {{ flex: 1; min-width: 0; padding: 30px 34px; display: flex; flex-direction: column; gap: 20px; position: relative; }}
.h {{ font: 700 32px/1.15 Inter, sans-serif; letter-spacing: -.02em; }}
.sub {{ font: 400 20px/1.35 Inter, sans-serif; color: #9aa3ad; margin-top: -10px; }}
.lbl {{ font: 600 15px Inter, sans-serif; letter-spacing: .07em; text-transform: uppercase; color: #9aa3ad; }}
.txt {{ font: 400 21px/1.45 Inter, sans-serif; color: #d3d7d4; }}
.kpis {{ display: flex; gap: 16px; }}
.kpi {{ flex: 1; padding: 18px 22px; border-radius: 16px; background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.08); }}
.kpi b {{ display: block; font: 700 36px Inter, sans-serif; letter-spacing: -.02em; }}
.kpi span {{ font: 500 17px Inter, sans-serif; color: #9aa3ad; }}
.kpi.a b {{ color: {A}; }}
.list {{ display: flex; flex-direction: column; border-radius: 16px; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.08); overflow: hidden; }}
.row {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 0 20px; height: 54px; font: 500 20px Inter, sans-serif; color: #d3d7d4; white-space: nowrap; }}
.row + .row {{ border-top: 1px solid rgba(255,255,255,.07); }}
.row.on {{ background: rgba(127,209,199,.13); color: #f2f3f0; }}
.row .v {{ font: 400 18px Plex, monospace; color: #9aa3ad; }}
.row.on .v {{ color: #a8e3db; }}
.pill {{ display: inline-flex; align-items: center; padding: 5px 14px; border-radius: 999px; font: 600 16px Inter, sans-serif; background: rgba(255,255,255,.08); color: #d3d7d4; white-space: nowrap; }}
.pill.a {{ background: {A}; color: #0b0f14; }}
.pill.w {{ background: rgba(243,181,98,.18); color: #f3b562; }}
.pill.o {{ box-shadow: inset 0 0 0 1px {A}; background: transparent; color: #a8e3db; }}
.pills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.btn {{ align-self: flex-start; padding: 13px 26px; border-radius: 999px; font: 600 20px Inter, sans-serif; background: rgba(255,255,255,.1); color: #f2f3f0; white-space: nowrap; }}
.btn.a {{ background: {A}; color: #0b0f14; box-shadow: 0 0 40px 4px rgba(127,209,199,.3); }}
.cols {{ display: flex; gap: 20px; flex: 1; min-height: 0; }}
.cols > div {{ flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 16px; }}
.card {{ padding: 20px 22px; border-radius: 16px; background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.08); display: flex; flex-direction: column; gap: 13px; }}
.card.a {{ border-color: {A}; background: rgba(127,209,199,.1); box-shadow: 0 0 60px -10px rgba(127,209,199,.3); }}
.card.grow {{ flex: 1; }}
.card .t {{ font: 650 22px Inter, sans-serif; }}
.bar {{ height: 11px; border-radius: 6px; background: rgba(255,255,255,.14); flex: none; }}
.bar.a {{ background: {A}; }}
.bar.s {{ background: rgba(255,255,255,.08); }}
.tbl {{ display: grid; border-radius: 16px; overflow: hidden; border: 1px solid rgba(255,255,255,.08); }}
.tbl > div {{ padding: 13px 18px; font: 400 19px Plex, monospace; color: #d3d7d4; border-top: 1px solid rgba(255,255,255,.07); background: rgba(255,255,255,.03); white-space: nowrap; }}
.tbl .th {{ font: 600 15px Inter, sans-serif; letter-spacing: .06em; text-transform: uppercase; color: #9aa3ad; border-top: 0; background: rgba(255,255,255,.06); }}
.tbl .hi {{ background: rgba(127,209,199,.16); color: #f2f3f0; }}
.term {{ flex: 1; border-radius: 16px; background: #0a0d10; border: 1px solid rgba(255,255,255,.08); padding: 22px 26px; font: 400 20px/1.62 Plex, monospace; color: #d3d7d4; white-space: pre; overflow: hidden; }}
.term .p {{ color: {A}; }}
.term .m {{ color: #6f7a86; }}
.term .w {{ color: #f3b562; }}
.field {{ display: flex; flex-direction: column; gap: 7px; }}
.field .box {{ height: 50px; border-radius: 12px; border: 1px solid rgba(255,255,255,.14); background: rgba(255,255,255,.05); display: flex; align-items: center; padding: 0 16px; font: 400 19px Inter, sans-serif; color: #d3d7d4; white-space: nowrap; }}
.field.on .box {{ border-color: {A}; box-shadow: 0 0 0 3px rgba(127,209,199,.2); }}
.doc {{ border-radius: 10px; background: #f2f3f0; padding: 26px 28px; display: flex; flex-direction: column; gap: 12px; color: #0b0f14; box-shadow: 0 30px 50px -30px rgba(0,0,0,.8); }}
.doc.grow {{ flex: 1; min-height: 380px; }}
.doc b {{ font: 700 22px Inter, sans-serif; }}
.doc .bar {{ background: rgba(11,15,20,.15); }}
.doc .bar.a {{ background: #0d5c63; }}
.bub {{ max-width: 78%; padding: 13px 18px; border-radius: 18px; font: 400 20px/1.4 Inter, sans-serif; background: rgba(255,255,255,.08); color: #f2f3f0; align-self: flex-start; }}
.bub.me {{ align-self: flex-end; background: {A}; color: #0b0f14; }}
.chip {{ position: absolute; display: inline-flex; align-items: center; gap: 12px; padding: 12px 22px; border-radius: 999px; background: #14181d;
  border: 1px solid #343d47; font: 600 23px Inter, sans-serif; color: #f2f3f0; white-space: nowrap; box-shadow: 0 20px 40px -20px rgba(0,0,0,.8); }}
.chip.a {{ background: {A}; color: #0b0f14; border-color: transparent; }}
.chip.m {{ font: 400 21px Plex, monospace; color: #a8e3db; }}
.chip.w {{ background: #2e2311; border-color: #6b4d1a; color: #f3b562; }}
.chip.c {{ left: 50%; transform: translateX(-50%); }}
.dot {{ flex: none; width: 12px; height: 12px; border-radius: 50%; background: {A}; box-shadow: 0 0 14px 3px rgba(127,209,199,.6); }}
.orb {{ position: absolute; width: 84px; height: 84px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #d9f6f1, {A} 46%, #2c7f78 100%);
  box-shadow: 0 0 70px 22px rgba(127,209,199,.33); }}
.check {{ flex: none; display: inline-grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: rgba(127,209,199,.2); }}
.check::after {{ content: ""; width: 12px; height: 6px; border-left: 3px solid {A}; border-bottom: 3px solid {A}; transform: rotate(-45deg) translate(1px, -2px); }}
.chip.a .check {{ background: #0b0f14; }}
.cross {{ flex: none; display: inline-grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: rgba(243,181,98,.18); color: #f3b562; font: 700 17px Inter, sans-serif; }}
.node {{ position: absolute; padding: 18px 22px; border-radius: 18px; background: linear-gradient(160deg, rgba(255,255,255,.11), rgba(255,255,255,.035)); border: 1px solid rgba(255,255,255,.14);
  box-shadow: 0 40px 70px -40px rgba(0,0,0,.85), inset 0 1px 0 rgba(255,255,255,.09); display: flex; flex-direction: column; gap: 6px; }}
.node b {{ font: 650 23px Inter, sans-serif; white-space: nowrap; }}
.node span {{ font: 400 18px Inter, sans-serif; color: #9aa3ad; white-space: nowrap; }}
.node.a {{ border-color: {A}; background: rgba(127,209,199,.13); box-shadow: 0 0 70px -6px rgba(127,209,199,.35); }}
.zone {{ position: absolute; border-radius: 26px; border: 2px dashed rgba(255,255,255,.16); }}
.zone > i {{ position: absolute; left: 22px; top: -15px; padding: 2px 12px; background: #0c0f13; font: 600 15px Inter, sans-serif; font-style: normal; letter-spacing: .07em; text-transform: uppercase; color: #9aa3ad; }}
.tools {{ flex: none; width: 66px; display: flex; flex-direction: column; align-items: center; gap: 12px; padding-top: 18px; background: rgba(255,255,255,.03); border-right: 1px solid rgba(255,255,255,.07); }}
.tools i {{ width: 34px; height: 34px; border-radius: 9px; background: rgba(255,255,255,.09); }}
.tools i:first-child {{ background: rgba(127,209,199,.32); }}
.view {{ flex: 1; min-width: 0; position: relative; background: radial-gradient(70% 70% at 50% 45%, #1b2229, #0e1216); border-radius: 0; overflow: hidden; }}
.view.r {{ border-radius: 16px; border: 1px solid rgba(255,255,255,.08); min-height: 380px; }}
.view svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.props {{ flex: none; width: 27%; min-width: 0; padding: 22px 20px; display: flex; flex-direction: column; gap: 15px; background: rgba(255,255,255,.035); border-left: 1px solid rgba(255,255,255,.07); }}
.props .group {{ display: flex; flex-direction: column; gap: 11px; padding: 14px; border-radius: 12px; background: rgba(255,255,255,.04); }}
.target {{ position: relative; height: 46px; border-radius: 11px; background: rgba(255,255,255,.1); border: 1px solid rgba(255,255,255,.14); display: flex; align-items: center; justify-content: center;
  font: 600 17px Inter, sans-serif; color: #d3d7d4; white-space: nowrap; }}
.target.pick {{ border-color: {A}; background: rgba(127,209,199,.16); color: #f2f3f0; }}
.target.done {{ background: {A}; border-color: transparent; color: #0b0f14; }}
.outline {{ position: absolute; inset: -9px; border-radius: 17px; border: 3px solid {A}; box-shadow: 0 0 34px 6px rgba(127,209,199,.45); }}
.ring {{ position: absolute; left: 50%; top: 50%; border-radius: 50%; border: 2px solid rgba(127,209,199,.55); transform: translate(-50%, -50%); }}
.cal {{ flex: 1; display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; }}
.cal > div {{ border-radius: 14px; background: rgba(255,255,255,.035); border: 1px solid rgba(255,255,255,.07); padding: 12px; display: flex; flex-direction: column; gap: 9px; }}
.cal .d {{ font: 600 15px Inter, sans-serif; letter-spacing: .06em; text-transform: uppercase; color: #9aa3ad; }}
.cal .e {{ border-radius: 10px; padding: 10px 12px; font: 600 17px Inter, sans-serif; background: rgba(255,255,255,.08); color: #d3d7d4; }}
.cal .e.a {{ background: rgba(127,209,199,.22); color: #f2f3f0; box-shadow: inset 3px 0 0 {A}; }}
.tl {{ display: flex; flex-direction: column; gap: 0; }}
.tl > div {{ position: relative; padding: 0 0 20px 34px; font: 500 20px Inter, sans-serif; color: #d3d7d4; white-space: nowrap; }}
.tl > div::before {{ content: ""; position: absolute; left: 4px; top: 6px; width: 14px; height: 14px; border-radius: 50%; background: rgba(255,255,255,.25); }}
.tl > div::after {{ content: ""; position: absolute; left: 10px; top: 24px; bottom: 0; width: 2px; background: rgba(255,255,255,.12); }}
.tl > div:last-child::after {{ display: none; }}
.tl > div.a::before {{ background: {A}; box-shadow: 0 0 14px 3px rgba(127,209,199,.6); }}
.tl > div span {{ display: block; font: 400 17px Inter, sans-serif; color: #9aa3ad; }}
''')


def THEME_AFTER(base):
    return base + THEME


# Each product is drawn in its own look. A theme sets these variables on the window; the rules below use them.
THEME = """
.win { --bg: #12161b; --side: rgba(255,255,255,.03); --sidefg: #9aa3ad; --fg: #f2f3f0; --fg2: #d3d7d4; --mut: #9aa3ad; --line: rgba(255,255,255,.08);
  --fill: rgba(255,255,255,.045); --soft: rgba(255,255,255,.14); --soft2: rgba(255,255,255,.08); --acc: #7fd1c7; --on: #0b0f14; --accsoft: rgba(127,209,199,.13);
  --navon: rgba(127,209,199,.14); --navfg: #f2f3f0; --badge: #e5484d; --hfont: Inter, sans-serif; --tb: rgba(255,255,255,.045); --hi: #a8e3db;
  background: var(--bg); color: var(--fg); }
.t-apple { --bg: #161618; --side: #1e1e21; --sidefg: #e5e5ea; --fg: #fff; --fg2: #e5e5ea; --mut: #98989f; --line: rgba(255,255,255,.09); --fill: #232326;
  --soft: rgba(255,255,255,.18); --soft2: rgba(255,255,255,.09); --acc: #0a84ff; --on: #fff; --accsoft: rgba(10,132,255,.2); --navon: #0a6fe0; --navfg: #fff; --hi: #6cb6ff; --tb: #1e1e21; }
.t-black { --bg: #000; --side: #000; --sidefg: #e5e5ea; --fg: #fff; --fg2: #e5e5ea; --mut: #8e8e93; --line: rgba(255,255,255,.1); --fill: #1c1c1e;
  --soft: rgba(255,255,255,.18); --soft2: rgba(255,255,255,.1); --acc: #0a84ff; --on: #fff; --accsoft: rgba(10,132,255,.2); --navon: #0b2440; --navfg: #4aa3ff; --badge: #0a66d8; --hi: #6cb6ff; --tb: #0b0b0c; }
.t-light { --bg: #f2f2f7; --side: #f7f7fa; --sidefg: #1c1c1e; --fg: #111114; --fg2: #2a2a2e; --mut: #6b6b72; --line: rgba(0,0,0,.09); --fill: #fff;
  --soft: rgba(0,0,0,.16); --soft2: rgba(0,0,0,.07); --acc: #0a66d8; --on: #fff; --accsoft: rgba(10,102,216,.1); --navon: #0a66d8; --navfg: #fff; --hi: #0a66d8; --tb: #e9e9ee; }
.t-paper { --bg: #f4f3ec; --side: #ecebe2; --sidefg: #1d2a24; --fg: #1d2a24; --fg2: #2c3a33; --mut: #5d665f; --line: rgba(31,77,58,.16); --fill: #fff;
  --soft: rgba(31,77,58,.2); --soft2: rgba(31,77,58,.09); --acc: #1f4d3a; --on: #fff; --accsoft: rgba(31,77,58,.1); --navon: #1f4d3a; --navfg: #fff; --hi: #1f4d3a; --tb: #fff;
  --hfont: Georgia, "Times New Roman", serif; }
.t-survey { --bg: #f3f1ec; --side: #fff; --sidefg: #14213d; --fg: #14213d; --fg2: #24304a; --mut: #5b6472; --line: rgba(20,33,61,.12); --fill: #fff;
  --soft: rgba(20,33,61,.18); --soft2: rgba(20,33,61,.07); --acc: #1f5fbf; --on: #fff; --accsoft: rgba(31,95,191,.1); --navon: #1f5fbf; --navfg: #fff; --hi: #1f5fbf; --tb: #fff; --mapbg: #e6ebf2; }
.t-docs { --bg: #f6f4ee; --side: #16302a; --sidefg: #b9cdc5; --fg: #17251f; --fg2: #2a3a33; --mut: #5f6b64; --line: rgba(23,48,42,.14); --fill: #fff;
  --soft: rgba(23,48,42,.2); --soft2: rgba(23,48,42,.08); --acc: #1f6b4f; --on: #fff; --accsoft: rgba(31,107,79,.1); --navon: rgba(255,255,255,.13); --navfg: #fff; --hi: #1f6b4f; --tb: #ebe8df; }
.t-rig { --bg: #080d1c; --side: #080d1c; --sidefg: #b6bfd9; --fg: #f1f4ff; --fg2: #cfd6ee; --mut: #8b95b5; --line: rgba(120,140,255,.2); --fill: rgba(255,255,255,.04);
  --soft: rgba(160,175,255,.22); --soft2: rgba(160,175,255,.1); --acc: #22d3ee; --on: #04121a; --accsoft: rgba(34,211,238,.13); --navon: rgba(34,211,238,.16); --navfg: #7be7f7; --hi: #7be7f7; --tb: #0b1124;
  border-color: rgba(70,100,255,.55); box-shadow: 0 0 0 2px rgba(60,90,255,.25), 0 0 90px 8px rgba(60,90,255,.22), 0 60px 110px -50px rgba(0,0,0,.9); }
.t-twin { --bg: #0e1b21; --side: #0c171c; --sidefg: #a9c1c2; --fg: #eaf6f5; --fg2: #c7dcdb; --mut: #86a1a2; --line: rgba(120,200,195,.16); --fill: rgba(255,255,255,.04);
  --soft: rgba(150,220,215,.2); --soft2: rgba(150,220,215,.09); --acc: #2fb8a6; --on: #04201c; --accsoft: rgba(47,184,166,.14); --navon: rgba(47,184,166,.18); --navfg: #d8fff8; --hi: #7fe3d4; --tb: #0c171c; }
.t-dc { --bg: #0d1117; --side: #0f141b; --sidefg: #b8c2cc; --fg: #eef2f6; --fg2: #cfd6dd; --mut: #8793a0; --line: rgba(255,255,255,.09); --fill: rgba(255,255,255,.035);
  --soft: rgba(255,255,255,.16); --soft2: rgba(255,255,255,.08); --acc: #5fd39a; --on: #06140d; --accsoft: rgba(95,211,154,.13); --navon: rgba(95,211,154,.16); --navfg: #d9fbe9; --hi: #9be8c0; --tb: #0f141b; }
.t-orange { --acc: #f08a3c; --on: #1a0f05; --accsoft: rgba(240,138,60,.14); --navon: rgba(240,138,60,.16); --hi: #ffb37a; }

.titlebar { background: var(--tb); border-bottom: 1px solid var(--line); }
.titlebar i { background: var(--soft); }
.titlebar b { color: var(--mut); }
.side { background: var(--side); border-right: 1px solid var(--line); }
.nav { color: var(--sidefg); }
.nav::before { background: var(--soft); }
.nav.on { background: var(--navon); color: var(--navfg); }
.nav.on::before { background: currentColor; }
.nav .n { margin-left: auto; min-width: 24px; height: 24px; padding: 0 7px; border-radius: 12px; background: var(--badge); color: #fff; font: 600 14px Inter, sans-serif; display: grid; place-items: center; }
.navh { margin-top: 10px; height: 34px; display: flex; align-items: center; gap: 12px; padding: 0 14px; font: 600 15px Inter, sans-serif; color: var(--mut); white-space: nowrap; }
.navh::before { content: ""; flex: none; width: 18px; height: 18px; border-radius: 5px; background: var(--acc); opacity: .85; }
.brandrow { height: 42px; display: flex; align-items: center; padding: 0 14px; font: 650 19px Inter, sans-serif; color: var(--fg); margin-bottom: 6px; white-space: nowrap; }
.h { font-family: var(--hfont); color: var(--fg); }
.sub, .lbl { color: var(--mut); }
.txt { color: var(--fg2); }
.kpi { background: var(--fill); border-color: var(--line); }
.kpi span { color: var(--mut); }
.kpi.a b { color: var(--hi); }
.list { background: var(--fill); border-color: var(--line); }
.row { color: var(--fg2); }
.row + .row { border-top-color: var(--line); }
.row.on { background: var(--accsoft); color: var(--fg); }
.row.sel { background: var(--navon); color: var(--navfg); }
.row.sel .rs, .row.sel .v, .row.sel .st { color: var(--navfg); opacity: .85; }
.row .v { color: var(--mut); }
.row.on .v { color: var(--hi); }
.row.two { height: auto; padding: 11px 20px; }
.row .rt { display: block; font: 600 20px Inter, sans-serif; color: inherit; }
.row .rs { display: block; margin-top: 2px; font: 400 16px Inter, sans-serif; color: var(--mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 560px; }
.pill { background: var(--soft2); color: var(--fg2); }
.pill.a { background: var(--acc); color: var(--on); }
.pill.o { box-shadow: inset 0 0 0 1px var(--acc); color: var(--hi); }
.btn { background: var(--soft2); color: var(--fg); }
.btn.a { background: var(--acc); color: var(--on); box-shadow: none; }
.card { background: var(--fill); border-color: var(--line); }
.card.a { border-color: var(--acc); background: var(--accsoft); box-shadow: none; }
.bar { background: var(--soft); }
.bar.a { background: var(--acc); }
.bar.s { background: var(--soft2); }
.tbl { border-color: var(--line); }
.tbl > div { color: var(--fg2); border-top-color: var(--line); background: var(--fill); }
.tbl .th { color: var(--mut); background: var(--soft2); }
.tbl .hi { background: var(--accsoft); color: var(--fg); }
.field .box { border-color: var(--soft); background: var(--fill); color: var(--fg2); }
.field.on .box { border-color: var(--acc); box-shadow: 0 0 0 3px var(--accsoft); }
.check { background: var(--accsoft, rgba(127,209,199,.2)); }
.check::after { border-color: var(--acc, #7fd1c7); }
.tl > div { color: var(--fg2); }
.tl > div::before { background: var(--soft); }
.tl > div::after { background: var(--line); }
.tl > div.a::before { background: var(--acc); box-shadow: none; }
.tl > div span { color: var(--mut); }
.cal > div { background: var(--fill); border-color: var(--line); }
.cal .d { color: var(--mut); }
.cal .e { background: var(--soft2); color: var(--fg2); }
.cal .e.a { background: var(--accsoft); color: var(--fg); box-shadow: inset 3px 0 0 var(--acc); }
.seg { align-self: flex-start; display: inline-flex; gap: 2px; padding: 3px; border-radius: 11px; background: var(--soft2); }
.seg span { padding: 6px 15px; border-radius: 8px; font: 600 17px Inter, sans-serif; color: var(--mut); white-space: nowrap; }
.seg span.on { background: var(--fill); color: var(--fg); box-shadow: 0 1px 3px rgba(0,0,0,.25); }
.seg span i { font-style: normal; font-weight: 400; margin-left: 6px; opacity: .8; }
.st { display: inline-flex; align-items: center; gap: 8px; font: 500 16px Inter, sans-serif; color: var(--mut); white-space: nowrap; }
.st i { width: 9px; height: 9px; border-radius: 50%; }
.panes { display: flex; flex: 1; margin: -30px -34px; min-height: 0; }
.panes .pl { flex: none; border-right: 1px solid var(--line); padding: 22px 16px; display: flex; flex-direction: column; gap: 12px; }
.panes .pd { flex: 1; min-width: 0; padding: 26px 28px; display: flex; flex-direction: column; gap: 16px; }
.plain { background: none !important; border: 0 !important; border-radius: 0 !important; }
.topnav { display: flex; align-items: center; gap: 26px; margin: -30px -34px 0; padding: 14px 30px; border-bottom: 1px solid var(--line); font: 500 18px Inter, sans-serif; color: var(--mut); white-space: nowrap; }
.topnav b { font: 700 21px Inter, sans-serif; color: var(--fg); margin-right: 14px; }
.topnav .on { color: var(--navfg); background: var(--navon); padding: 6px 14px; border-radius: 9px; }
.topnav .r { margin-left: auto; }
.grad { background: linear-gradient(90deg, #7be7f7, #6d7cff 55%, #d06bff); -webkit-background-clip: text; background-clip: text; color: transparent; }
.kv { display: grid; grid-template-columns: 220px 1fr; border-radius: 16px; background: var(--fill); border: 1px solid var(--line); overflow: hidden; }
.kv > div { padding: 13px 20px; font: 400 19px Inter, sans-serif; color: var(--fg2); border-top: 1px solid var(--line); }
.kv > div:nth-child(-n+2) { border-top: 0; }
.kv > div:nth-child(odd) { color: var(--mut); }
.heat { display: grid; gap: 4px; }
.heat span { height: 38px; border-radius: 6px; display: grid; place-items: center; font: 400 15px Plex, monospace; color: var(--fg); }
.slot { display: flex; align-items: center; justify-content: space-between; padding: 14px 16px; border-radius: 12px; border: 1px dashed var(--line); background: var(--fill); font: 600 18px Inter, sans-serif; color: var(--fg2); }
.slot span { display: block; font: 400 15px Inter, sans-serif; color: var(--mut); }
.slot i { font-style: normal; color: var(--acc); font-size: 24px; }
.notice { padding: 13px 18px; border-radius: 10px; background: rgba(160,150,90,.16); border: 1px solid rgba(120,110,60,.25); font: 400 18px Inter, sans-serif; color: var(--fg2); }
.sheet { position: absolute; top: 0; right: 0; bottom: 0; width: 46%; background: var(--bg); border-left: 1px solid var(--line); box-shadow: -30px 0 60px rgba(0,0,0,.5); padding: 26px 26px; display: flex; flex-direction: column; gap: 14px; }
.dim > *:not(.sheet) { opacity: .45; }
.dgm { flex: 1; min-height: 330px; position: relative; border-radius: 14px; border: 1px solid var(--line); background: var(--fill); overflow: hidden; }
.dgm svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.tl > div.o::before { background: #f08a3c; }
"""


def box(x, y, w, h):
    return f'left:{x}px;top:{y}px;width:{w}px;height:{h}px'


# ---- windows and layout
def side_nav(items, on):
    """Sidebar rows. '#Heading' is a group heading, '!Name' the app's name, and 'Label|3' a row with a count."""
    out, n = '', 0
    for item in items:
        if item.startswith('#'):
            out += f'<div class="navh">{item[1:]}</div>'
            continue
        if item.startswith('!'):
            out += f'<div class="brandrow">{item[1:]}</div>'
            continue
        label, _, count = item.partition('|')
        badge = f'<span class="n">{count}</span>' if count else ''
        out += f'<div class="nav{" on" if n == on else ""}">{label}{badge}</div>'
        n += 1
    return f'<div class="side">{out}</div>'


def win(body, title='', side=None, on=0, x=None, y=None, w=None, h=None, cls='', theme=''):
    """An app window. Without a position it is as tall as its content, enlarged a little and centred above the caption."""
    if x is None:
        z, w = 1.15, w or 1060
        place = f'left:{(1600 - w * z) / 2 / z:.0f}px;top:{452 / z:.0f}px;width:{w}px;min-height:430px;transform:translateY(-50%);zoom:{z}'
    else:
        place = box(x, y, w, h)
    nav = '' if side is None else side_nav(side, on)
    return (f'<div class="win {cls} {theme}" style="{place}"><div class="titlebar"><i></i><i></i><i></i><b>{title}</b></div>'
            f'<div class="winbody">{nav}<div class="main">{body}</div></div></div>')


def shot_win(src, title='', w=1150, theme='', ratio=None, pos='50% 0'):
    """A real screenshot of the product in a window frame, centred above the caption. src is a file URL.
    With a ratio the picture is cropped to it, keeping the part that pos points at."""
    img = (f'<div style="aspect-ratio:{ratio};overflow:hidden"><img src="{src}" style="display:block;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>'
           if ratio else f'<img src="{src}" style="display:block;width:100%">')
    return (f'<div class="win {theme}" style="left:{(1600 - w) / 2:.0f}px;top:446px;width:{w}px;transform:translateY(-50%)">'
            f'<div class="titlebar"><i></i><i></i><i></i><b>{title}</b></div>{img}</div>')


def shot_plain(src, w=1180):
    """A real capture that already shows its own window, placed on the stage without another frame."""
    return (f'<img src="{src}" style="position:absolute;left:{(1600 - w) / 2:.0f}px;top:446px;width:{w}px;transform:translateY(-50%);display:block;'
            'border-radius:20px;border:1px solid rgba(255,255,255,.14);box-shadow:0 60px 110px -50px rgba(0,0,0,.9)">')


def raw_win(inner, title='', x=190, y=92, w=1220, h=728, cls=''):
    return (f'<div class="win {cls}" style="{box(x, y, w, h)}"><div class="titlebar"><i></i><i></i><i></i><b>{title}</b></div>'
            f'<div class="winbody">{inner}</div></div>')


def h(t): return f'<div class="h">{t}</div>'
def sub(t): return f'<div class="sub">{t}</div>'
def lbl(t): return f'<div class="lbl">{t}</div>'
def txt(t): return f'<div class="txt">{t}</div>'
def pill(t, k=''): return f'<span class="pill {k}">{t}</span>'
def pills(*items): return '<div class="pills">' + ''.join(pill(*(i if isinstance(i, tuple) else (i,))) for i in items) + '</div>'
def btn(t, k='a'): return f'<div class="btn {k}">{t}</div>'
def cols(*c): return '<div class="cols">' + ''.join(f'<div>{x}</div>' for x in c) + '</div>'
def card(inner, t='', cls=''): return f'<div class="card {cls}">' + (f'<div class="t">{t}</div>' if t else '') + inner + '</div>'
def ok(t=''): return f'<span style="display:inline-flex;align-items:center;gap:10px"><span class="check"></span>{t}</span>'
def no(t=''): return f'<span style="display:inline-flex;align-items:center;gap:10px"><span class="cross">!</span>{t}</span>'


def kpis(*items):
    return '<div class="kpis">' + ''.join(f'<div class="kpi{" a" if len(i) > 2 else ""}"><b>{i[0]}</b><span>{i[1]}</span></div>' for i in items) + '</div>'


def rows(*items, on=None, sel=None, cls=''):
    """A grouped list. The left side is a text or (title, line under it); the right side a text or ready HTML."""
    out = ''
    for n, (left, right) in enumerate(items):
        two = isinstance(left, tuple)
        l = f'<span><span class="rt">{left[0]}</span><span class="rs">{left[1]}</span></span>' if two else f'<span>{left}</span>'
        r = right if right.startswith('<') else f'<span class="v">{right}</span>'
        state = ' sel' if n == sel else ' on' if n == on else ''
        out += f'<div class="row{" two" if two else ""}{state}">{l}{r}</div>'
    return f'<div class="list {cls}">{out}</div>'


def seg(*items, on=0):
    """A segmented control; 'Label|4' adds a count."""
    out = ''
    for n, item in enumerate(items):
        label, _, count = item.partition('|')
        out += f'<span class="{"on" if n == on else ""}">{label}' + (f'<i>{count}</i>' if count else '') + '</span>'
    return f'<div class="seg">{out}</div>'


def st(text, colour='#34c759'):
    """A status with a coloured dot."""
    return f'<span class="st"><i style="background:{colour}"></i>{text}</span>'


GREEN, RED, AMBER, GREY = '#34c759', '#e5484d', '#f5a623', '#8e8e93'


def panes(left, right, lw=330):
    """A list column and a detail column that fill the window's content area."""
    return f'<div class="panes"><div class="pl" style="width:{lw}px">{left}</div><div class="pd">{right}</div></div>'


def topnav(brand, items, on=0, right=''):
    links = ''.join(f'<span class="{"on" if i == on else ""}">{t}</span>' for i, t in enumerate(items))
    return f'<div class="topnav"><b>{brand}</b>{links}<span class="r">{right}</span></div>'


def kv(*pairs):
    """Label and value rows in one group."""
    return '<div class="kv">' + ''.join(f'<div>{k}</div><div>{v}</div>' for k, v in pairs) + '</div>'


def heat(col_labels, row_labels, values):
    """A grid of values, green for profit and red for loss."""
    out = '<span></span>' + ''.join(f'<span style="color:var(--mut)">{c}</span>' for c in col_labels)
    for label, line in zip(row_labels, values):
        out += f'<span style="color:var(--mut);justify-content:start">{label}</span>'
        for v in line:
            colour = f'rgba(52,199,89,{min(.85, .12 + abs(v) / 140):.2f})' if v >= 0 else f'rgba(229,72,77,{min(.85, .12 + abs(v) / 140):.2f})'
            out += f'<span style="background:{colour}">{v:+d}</span>'
    return f'<div class="heat" style="grid-template-columns:90px repeat({len(col_labels)}, 1fr)">{out}</div>'


def slots(*items):
    return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">' + ''.join(f'<div class="slot"><div>{t}<span>{s_}</span></div><i>+</i></div>' for t, s_ in items) + '</div>'


def diagram(boxes, lines, pick=None):
    """A small architecture diagram: boxes (x, y, w, label) on a 1000x400 canvas and lines between box indexes."""
    out = ''
    centre = lambda b: (b[0] + b[2] / 2, b[1] + 28)
    for a, b in lines:
        (x1, y1), (x2, y2) = centre(boxes[a]), centre(boxes[b])
        out += f'<path d="M{x1} {y1} C {x1} {(y1 + y2) / 2}, {x2} {(y1 + y2) / 2}, {x2} {y2}" fill="none" stroke="var(--soft)" stroke-width="2"/>'
    for n, (x, y, w, label) in enumerate(boxes):
        on = n == pick
        out += (f'<rect x="{x}" y="{y}" width="{w}" height="56" rx="10" fill="{"var(--accsoft)" if on else "var(--bg)"}" stroke="{"var(--acc)" if on else "var(--soft)"}" stroke-width="{2.5 if on else 1.5}"/>'
                f'<text x="{x + w / 2}" y="{y + 35}" text-anchor="middle" font-family="Inter, sans-serif" font-size="21" font-weight="600" fill="var(--fg2)">{label}</text>')
    return f'<div class="dgm"><svg viewBox="0 0 1000 400" preserveAspectRatio="xMidYMid meet">{out}</svg></div>'


def bars(*widths, a=None):
    return ''.join(f'<div class="bar {"a" if i == a else "s"}" style="width:{w}%"></div>' for i, w in enumerate(widths))


def tbl(head, body, hi=None, widths=None):
    n = len(head)
    grid = widths or ' '.join(['1fr'] * n)
    cells = ''.join(f'<div class="th">{c}</div>' for c in head)
    for r, line in enumerate(body):
        for c, v in enumerate(line):
            cells += f'<div class="{"hi" if hi and (hi == (r, c) or hi == (r, None) or hi == (None, c)) else ""}">{v}</div>'
    return f'<div class="tbl" style="grid-template-columns:{grid}">{cells}</div>'


def term(*lines):
    out = []
    for l in lines:
        if l.startswith('$ '): out.append(f'<span class="p">$</span> {l[2:]}')
        elif l.startswith('# '): out.append(f'<span class="m">{l}</span>')
        elif l.startswith('! '): out.append(f'<span class="w">{l[2:]}</span>')
        elif l.startswith('+ '): out.append(f'<span class="p">{l}</span>')
        else: out.append(l.replace('✓', '<span class="p">✓</span>'))
    return '<div class="term">' + '\n'.join(out) + '</div>'


def field(label, value, on=False):
    return f'<div class="field{" on" if on else ""}">{lbl(label)}<div class="box">{value}</div></div>'


def doc(title, *widths, a=None, grow=True):
    return f'<div class="doc{" grow" if grow else ""}"><b>{title}</b>' + ''.join(f'<div class="bar {"a" if i == a else ""}" style="width:{w}%"></div>' for i, w in enumerate(widths)) + '</div>'


def chat(*msgs):
    return '<div style="display:flex;flex-direction:column;gap:12px;flex:1">' + ''.join(f'<div class="bub{" me" if m.startswith(">") else ""}">{m.lstrip(">")}</div>' for m in msgs) + '</div>'


def tl(*items, on=None):
    lit = lambda i: on == 'all' or i == on or (isinstance(on, (list, tuple)) and i in on)
    return '<div class="tl">' + ''.join(f'<div class="{"a" if lit(i) else ""}">{t}<span>{s}</span></div>' for i, (t, s) in enumerate(items)) + '</div>'


def cal(*days):
    return '<div class="cal">' + ''.join(f'<div><span class="d">{d}</span>' + ''.join(f'<span class="e{" a" if e.startswith("*") else ""}">{e.lstrip("*")}</span>' for e in ev) + '</div>' for d, ev in days) + '</div>'


# ---- things placed on the stage
def chip(t, x=None, y=868, k=''):
    mark = ''
    if t.startswith('✓ '): mark, t = '<span class="check"></span>', t[2:]
    elif t.startswith('! '): mark, t = '<span class="cross">!</span>', t[2:]
    elif t.startswith('• '): mark, t = '<span class="dot"></span>', t[2:]
    pos = f'left:{x}px;' if x is not None else ''
    return f'<div class="chip {k}{" c" if x is None else ""}" style="{pos}top:{y}px">{mark}{t}</div>'


def orb(x, y): return f'<div class="orb" style="left:{x}px;top:{y}px"></div>'


def curve(d, dot=None):
    end = f'<circle cx="{dot[0]}" cy="{dot[1]}" r="9" fill="#d9f6f1"/>' if dot else ''
    return (f'<svg class="abs" style="inset:0;width:1600px;height:1000px" viewBox="0 0 1600 1000"><path d="{d}" fill="none" stroke="{A}" stroke-width="3" '
            f'stroke-dasharray="2 12" stroke-linecap="round"/>{end}</svg>')


def node(x, y, title, s='', k='', w=None):
    width = f'width:{w}px;' if w else ''
    return f'<div class="node {k}" style="left:{x}px;top:{y}px;{width}"><b>{title}</b>' + (f'<span>{s}</span>' if s else '') + '</div>'


def zone(x, y, w, h_, label): return f'<div class="zone" style="{box(x, y, w, h_)}"><i>{label}</i></div>'


def links(*segs):
    """Arrows between points: (x1, y1, x2, y2)."""
    out = ''
    for x1, y1, x2, y2 in segs:
        out += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="rgba(127,209,199,.75)" stroke-width="3" stroke-linecap="round" marker-end="url(#ah)"/>'
    return ('<svg class="abs" style="inset:0;width:1600px;height:1000px" viewBox="0 0 1600 1000"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{A}"/></marker></defs>{out}</svg>')


# ---- drawings
def line_chart(points, second=None, height=210):
    """A line with a soft area under it; points are 0..100 values."""
    def path(ps):
        step = 1000 / (len(ps) - 1)
        return ' '.join(f'{"M" if i == 0 else "L"}{i * step:.0f} {200 - p * 1.8:.0f}' for i, p in enumerate(ps))
    main = path(points)
    extra = f'<path d="{path(second)}" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-dasharray="8 8"/>' if second else ''
    return (f'<svg viewBox="0 0 1000 210" preserveAspectRatio="none" style="width:100%;height:{height}px;display:block"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="var(--acc)" stop-opacity=".35"/><stop offset="1" stop-color="var(--acc)" stop-opacity="0"/></linearGradient></defs>'
            + ''.join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="rgba(255,255,255,.07)"/>' for y in (40, 90, 140, 190))
            + f'<path d="{main} L1000 210 L0 210z" fill="url(#g)"/>{extra}<path d="{main}" fill="none" stroke="var(--acc)" stroke-width="4" stroke-linejoin="round"/></svg>')


def hbars(*items):
    """Horizontal bars to compare values: (label, percent, highlighted)."""
    out = ''
    for label, pct, *on in items:
        colour = (on[0] if isinstance(on[0], str) else 'var(--acc)') if on else 'var(--soft)'
        out += (f'<div style="display:flex;align-items:center;gap:16px;font:500 20px Inter,sans-serif;color:var(--fg2)"><span style="width:230px;white-space:nowrap">{label}</span>'
                f'<span style="flex:1;height:14px;border-radius:7px;background:var(--soft2)"><span style="display:block;width:{pct}%;height:100%;border-radius:7px;background:{colour}"></span></span>'
                f'<span style="width:60px;text-align:right;font:400 18px Plex,monospace;color:var(--mut)">{pct / 20:.2f}</span></div>')
    return f'<div style="display:flex;flex-direction:column;gap:20px">{out}</div>'


def map_svg(pick=9, rgb='127,209,199', edge='#0e1216', ring='#f2f3f0'):
    """A made-up region of municipalities, coloured by value."""
    rnd = random.Random(7)
    cols_, rows_ = 7, 5
    pts = [[(60 + c * 80 + rnd.uniform(-22, 22), 50 + r * 78 + rnd.uniform(-20, 20)) for c in range(cols_)] for r in range(rows_)]
    cells, n = '', 0
    for r in range(rows_ - 1):
        for c in range(cols_ - 1):
            if (r, c) in ((0, 0), (0, 5), (3, 0), (3, 5), (0, 4)):
                continue
            quad = [pts[r][c], pts[r][c + 1], pts[r + 1][c + 1], pts[r + 1][c]]
            alpha = rnd.choice((.16, .28, .42, .58, .76))
            stroke = ring if n == pick else edge
            width = 4 if n == pick else 3
            cells += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in quad)}" fill="rgba({rgb},{alpha})" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'
            n += 1
    return f'<div class="view r" style="flex:1;background:var(--mapbg, radial-gradient(70% 70% at 50% 45%, #1b2229, #0e1216))"><svg viewBox="0 0 600 420" preserveAspectRatio="xMidYMid meet">{cells}</svg></div>'


def iso_grid(ox=300, oy=320, ux=46, uy=23, n=5):
    lines = ''
    for k in range(-n, n + 1):
        a = (ox - k * ux - (n + .5) * ux, oy + k * uy - (n + .5) * uy); b = (ox - k * ux + (n + .5) * ux, oy + k * uy + (n + .5) * uy)
        c = (ox + k * ux + (n + .5) * ux, oy + k * uy - (n + .5) * uy); d = (ox + k * ux - (n + .5) * ux, oy + k * uy + (n + .5) * uy)
        for p, q in ((a, b), (c, d)):
            lines += f'<line x1="{p[0]:.0f}" y1="{p[1]:.0f}" x2="{q[0]:.0f}" y2="{q[1]:.0f}"/>'
    return f'<g stroke="rgba(255,255,255,.09)" stroke-width="1.2">{lines}</g>'


def iso_box(cx, cy, s=92, hgt=104, glow=True):
    """A wireframe box; (cx, cy) is the centre of its top face."""
    top = [(cx, cy - s / 2), (cx + s, cy), (cx, cy + s / 2), (cx - s, cy)]
    bot = [(x, y + hgt) for x, y in top]
    pts = lambda ps: ' '.join(f'{x:.0f},{y:.0f}' for x, y in ps)
    stroke = A if glow else 'rgba(255,255,255,.45)'
    fill = '127,209,199' if glow else '255,255,255'
    return (f'<polygon points="{pts([top[3], top[2], bot[2], bot[3]])}" fill="rgba({fill},.10)"/><polygon points="{pts([top[2], top[1], bot[1], bot[2]])}" fill="rgba({fill},.05)"/>'
            f'<polygon points="{pts(top)}" fill="rgba({fill},.18)"/><g stroke="{stroke}" stroke-width="2.4" fill="none" stroke-linejoin="round">'
            f'<polygon points="{pts(top)}"/><polyline points="{pts([top[3], bot[3], bot[2], bot[1], top[1]])}"/>'
            f'<line x1="{top[2][0]:.0f}" y1="{top[2][1]:.0f}" x2="{bot[2][0]:.0f}" y2="{bot[2][1]:.0f}"/></g>')


def cube_svg():
    return f'<svg viewBox="0 0 600 520" preserveAspectRatio="xMidYMid slice">{iso_grid()}{iso_box(300, 196)}</svg>'


def robot_svg(fault=False):
    """A robot arm over a conveyor with boxes, on an isometric floor."""
    arm = (f'<g stroke="#d3d7d4" stroke-width="16" stroke-linecap="round" fill="none"><path d="M300 330 L300 250 L390 170 L450 215"/></g>'
           f'<g fill="{A}"><circle cx="300" cy="250" r="13"/><circle cx="390" cy="170" r="13"/></g>'
           '<ellipse cx="300" cy="338" rx="46" ry="22" fill="#2a323b" stroke="#d3d7d4" stroke-width="3"/>'
           '<path d="M438 205l24 24M462 205l-6 28" stroke="#d3d7d4" stroke-width="7" stroke-linecap="round"/>')
    picked = iso_box(470, 262, 26, 30) if not fault else iso_box(505, 300, 26, 30, glow=False)
    belt = '<polygon points="60,330 250,425 250,455 60,360" fill="rgba(255,255,255,.07)" stroke="rgba(255,255,255,.25)" stroke-width="2"/>'
    return (f'<svg viewBox="0 0 600 520" preserveAspectRatio="xMidYMid slice">{iso_grid(300, 340)}{belt}{iso_box(110, 328, 26, 30, glow=False)}{iso_box(190, 368, 26, 30, glow=False)}'
            f'{arm}{picked}</svg>')


def figure_svg(two=False):
    """One or two stick figures mid-stride, for motion retargeting."""
    def fig(x, colour, wd):
        return (f'<g stroke="{colour}" stroke-width="{wd}" stroke-linecap="round" stroke-linejoin="round" fill="none" transform="translate({x} 0)">'
                '<circle cx="0" cy="130" r="24"/><path d="M0 154 L0 270 M0 180 L-46 230 M0 180 L44 214 L70 190 M0 270 L-40 350 L-66 420 M0 270 L36 340 L74 400"/></g>'
                + ''.join(f'<circle cx="{x + dx}" cy="{dy}" r="7" fill="#d9f6f1"/>' for dx, dy in ((0, 180), (0, 270), (-40, 350), (36, 340), (44, 214))))
    one = fig(200 if two else 300, 'rgba(255,255,255,.55)' if two else A, 7)
    other = fig(420, A, 8) + f'<path d="M262 250 C 300 215, 340 215, 372 246" fill="none" stroke="{A}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>' if two else ''
    return f'<svg viewBox="0 0 600 520" preserveAspectRatio="xMidYMid slice">{iso_grid(300, 430)}{one}{other}</svg>'


def wave_svg():
    rnd = random.Random(3)
    bars_ = ''.join(f'<rect x="{20 + i * 16}" y="{60 - hh / 2:.0f}" width="8" height="{hh:.0f}" rx="4" fill="{A if i < 34 else "rgba(255,255,255,.2)"}"/>'
                    for i, hh in enumerate(rnd.uniform(10, 100) for _ in range(58)))
    return f'<svg viewBox="0 0 960 120" style="width:100%;height:120px;display:block">{bars_}</svg>'


def payoff_svg():
    """Profit and loss across share prices at expiry."""
    return (f'<svg viewBox="0 0 1000 300" preserveAspectRatio="none" style="width:100%;height:270px;display:block">'
            + ''.join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="rgba(255,255,255,.07)"/>' for y in (50, 110, 230, 290))
            + '<line x1="0" y1="170" x2="1000" y2="170" stroke="rgba(255,255,255,.3)" stroke-width="2"/>'
            f'<path d="M0 232 L520 232 L640 170 L1000 20 L1000 170 L640 170z" fill="rgba(127,209,199,.18)"/>'
            f'<path d="M0 232 L520 232 L1000 20" fill="none" stroke="{A}" stroke-width="5" stroke-linejoin="round"/>'
            '<circle cx="640" cy="170" r="10" fill="#f2f3f0"/><line x1="760" y1="30" x2="760" y2="290" stroke="rgba(255,255,255,.35)" stroke-width="2" stroke-dasharray="6 8"/></svg>')


def blender(x=200, y=130, w=1200, h_=700, cls='', target_cls='', target_inner='', title='Blender', view=None):
    """A simplified Blender window: tools, a 3D viewport and a properties panel with one target control."""
    return (f'<div class="win {cls}" style="{box(x, y, w, h_)}"><div class="titlebar"><i></i><i></i><i></i><b>{title}</b></div><div class="winbody">'
            '<div class="tools"><i></i><i></i><i></i><i></i><i></i><i></i></div>'
            f'<div class="view">{view or cube_svg()}</div>'
            '<div class="props"><div class="group"><div class="bar" style="width:55%"></div><div class="bar s" style="width:85%"></div><div class="bar s" style="width:70%"></div></div>'
            f'<div class="target {target_cls}">Add Modifier{target_inner}</div>'
            '<div class="group"><div class="bar" style="width:45%"></div><div class="bar s" style="width:80%"></div><div class="bar s" style="width:62%"></div><div class="bar s" style="width:74%"></div></div>'
            '<div class="group"><div class="bar" style="width:38%"></div><div class="bar s" style="width:66%"></div></div></div></div></div>')


CURSOR = ('<svg class="abs" style="left:58%;top:52%;width:54px;height:54px;overflow:visible" viewBox="0 0 24 24">'
          '<path d="M4 2.5v17l4.6-4.2 3 6.6 3-1.3-3-6.5h6.2z" fill="#f2f3f0" stroke="#0b0f14" stroke-width="1.4" stroke-linejoin="round"/></svg>')
