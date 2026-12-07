#!/usr/bin/env python3
"""Rebuild the four kitchen electrical PDFs from the generated HTML in plans/kitchen-electrical/.

The HTML files are the print source (inline CSS, inline SVG; they need no other file). Three routes give the same pages:

  1. python3 tools/build_kitchen_electrical_pdfs.py                  Chrome command line only. No Python packages needed.
  2. python3 tools/build_kitchen_electrical_pdfs.py --playwright     Same Chrome, driven through Playwright (pip package).
  3. Open the HTML in Chrome, File > Print, Destination "Save as PDF", Paper size Letter, Margins Default,
     "Headers and footers" off, "Background graphics" on.

Options:
  --out-dir DIR      write the PDFs to DIR instead of plans/kitchen-electrical/ (use it to compare routes).
  --check-figures    optional, needs Playwright: measure every figure under print media (smallest text in points, a line
                     through a label, text outside the drawing, overlapping labels, equal x and y scale) and exit 1 on a finding.
  --report FILE      with --check-figures, also write the full measurements as JSON.

Local only: route 1 reads file:// paths, route 2 serves the worktree on 127.0.0.1. Nothing is requested from outside.
Each run prints one line per PDF: page count and the first 12 characters of its sha256. Chrome stamps the build time into
the PDF, so the sha256 changes on every rebuild; the page count and the page content do not.
"""
import argparse, functools, hashlib, http.server, json, pathlib, re, subprocess, sys, threading

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLAN = ROOT / "plans" / "kitchen-electrical"
EDITIONS = ("builder-en", "builder-es", "diy-en", "diy-es")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FIGURE_CHECK_JS = r"""()=>{const out=[];
const seg=(el)=>{const m=el.getCTM();const pt=(x,y)=>{const p=el.ownerSVGElement.createSVGPoint();p.x=x;p.y=y;return p.matrixTransform(m);};
  const t=el.tagName;let pts=[];
  if(t==='line')pts=[[+el.getAttribute('x1'),+el.getAttribute('y1')],[+el.getAttribute('x2'),+el.getAttribute('y2')]];
  else if(t==='polyline')pts=el.getAttribute('points').trim().split(/\s+/).map(q=>q.split(',').map(Number));
  else if(t==='rect'){const x=+el.getAttribute('x'),y=+el.getAttribute('y'),w=+el.getAttribute('width'),h=+el.getAttribute('height');pts=[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];}
  const r=[];for(let i=0;i+1<pts.length;i++){const a=pt(...pts[i]),b=pt(...pts[i+1]);r.push([a.x,a.y,b.x,b.y]);}return r;};
const hit=(s,b)=>{ // segment s crosses the inner part of box b
  const [x1,y1,x2,y2]=s,L=b.x+1.5,R=b.x+b.width-1.5,T=b.y+2.5,B=b.y+b.height-2.5;if(R<=L||B<=T)return false;
  let t0=0,t1=1;const dx=x2-x1,dy=y2-y1;
  for(const [p,q] of [[-dx,x1-L],[dx,R-x1],[-dy,y1-T],[dy,B-y1]]){if(p===0){if(q<0)return false;}else{const r=q/p;if(p<0){if(r>t1)return false;if(r>t0)t0=r;}else{if(r<t0)return false;if(r<t1)t1=r;}}}
  return t1-t0>0.02;};
for(const sheet of document.querySelectorAll('section.sheet'))for(const [fi,svg] of [...sheet.querySelectorAll('figure svg')].entries()){
  const vb=svg.viewBox.baseVal,box=svg.getBoundingClientRect(),k=box.width/vb.width;
  const texts=[...svg.querySelectorAll('text')].map(t=>{const m=t.getCTM(),bb=t.getBBox();
    // bbox in root svg units, allowing rotation
    const c=[[bb.x,bb.y],[bb.x+bb.width,bb.y],[bb.x,bb.y+bb.height],[bb.x+bb.width,bb.y+bb.height]].map(([x,y])=>{const p=svg.createSVGPoint();p.x=x;p.y=y;return p.matrixTransform(m);});
    const sm=svg.getCTM().inverse();const u=c.map(p=>p.matrixTransform(sm));
    const xs=u.map(p=>p.x),ys=u.map(p=>p.y);
    return {el:t,s:t.textContent.trim(),x:Math.min(...xs),y:Math.min(...ys),width:Math.max(...xs)-Math.min(...xs),height:Math.max(...ys)-Math.min(...ys),pt:parseFloat(getComputedStyle(t).fontSize)*k*0.75};});
  const sm=svg.getCTM().inverse();
  const segs=[];for(const el of svg.querySelectorAll('line,polyline,rect')){if(el.closest('defs'))continue;const cls=el.getAttribute('class')||'';
    for(const s of seg(el)){const a=svg.createSVGPoint();a.x=s[0];a.y=s[1];const b=svg.createSVGPoint();b.x=s[2];b.y=s[3];const A=a.matrixTransform(sm),Bq=b.matrixTransform(sm);segs.push({s:[A.x,A.y,Bq.x,Bq.y],cls,tag:el.tagName});}}
  const struck=[],outside=[],overlap=[];
  for(const t of texts){if(!t.s)continue;
    if(t.x<-0.5||t.y<-0.5||t.x+t.width>vb.width+0.5||t.y+t.height>vb.height+0.5)outside.push(t.s);
    for(const g of segs){if(g.tag==='rect'&&!/exclude|opening|appliance|cab|shell/.test(g.cls)&&false)continue;if(hit(g.s,t)){struck.push(t.s+' <- '+g.tag+'.'+g.cls);break;}}}
  for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++){const a=texts[i],b=texts[j];if(!a.s||!b.s)continue;
    const ox=Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x),oy=Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y);if(ox>2&&oy>3)overlap.push(a.s+' / '+b.s);}
  out.push({sheet:sheet.id,fig:fi,label:svg.getAttribute('aria-label'),viewBox:[vb.width,vb.height],css_px:[Math.round(box.width),Math.round(box.height)],scale_x_eq_y:Math.abs(box.width/vb.width-box.height/vb.height)<0.01,
    texts:texts.length,min_pt:Math.round(Math.min(...texts.map(t=>t.pt))*100)/100,struck,outside,overlap});}
const html=[...document.querySelectorAll('section.sheet *')].filter(e=>e.children.length===0&&e.textContent.trim()&&!e.closest('svg')).map(e=>parseFloat(getComputedStyle(e).fontSize)*0.75);
return {figures:out,min_html_pt:Math.round(Math.min(...html)*100)/100};}"""


def page_count(pdf: pathlib.Path) -> int:
    """Count page objects in a Chrome-written PDF (page dictionaries are stored uncompressed)."""
    return len(re.findall(rb"/Type\s*/Page(?![s\w])", pdf.read_bytes()))


def describe(key: str, pdf: pathlib.Path) -> str:
    return f"{key}.pdf pages {page_count(pdf)} sha256 {hashlib.sha256(pdf.read_bytes()).hexdigest()[:12]}"


def build_with_chrome(out_dir: pathlib.Path, chrome: str) -> None:
    for key in EDITIONS:
        pdf = out_dir / (key + ".pdf")
        subprocess.run(
            [chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", str(PLAN / (key + ".html"))],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180,
        )
        print(describe(key, pdf))


def build_with_playwright(out_dir: pathlib.Path, chrome: str, check: bool, report: str) -> int:
    from playwright.sync_api import sync_playwright  # imported here so route 1 needs no package

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/plans/kitchen-electrical/"
    result = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chrome, headless=True)
        for key in EDITIONS:
            page = browser.new_page(viewport={"width": 720, "height": 960})
            page.goto(base + key + ".html")
            page.emulate_media(media="print")
            if check:
                result[key] = page.evaluate(FIGURE_CHECK_JS)
                result[key]["sections"] = page.locator("section.sheet").count()
            pdf = out_dir / (key + ".pdf")
            page.pdf(path=str(pdf), print_background=True, prefer_css_page_size=True, display_header_footer=False)
            print(describe(key, pdf))
            page.close()
        browser.close()
    server.shutdown()
    if not check:
        return 0
    if report:
        pathlib.Path(report).write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    bad = 0
    for key, r in result.items():
        figs = r["figures"]
        issues = [f for f in figs if f["struck"] or f["outside"] or f["overlap"] or f["min_pt"] < 8 or not f["scale_x_eq_y"]]
        bad += len(issues)
        print(key, "sections", r["sections"], "figures", len(figs), "min figure text pt", min(f["min_pt"] for f in figs),
              "min html pt", r["min_html_pt"], "figures with issues", len(issues))
        for f in issues:
            print("  ", f["sheet"], f["fig"], f["min_pt"], "struck", f["struck"][:6], "outside", f["outside"][:4], "overlap", f["overlap"][:6])
    print("FIGURE-CHECK", "PASS" if not bad else "FAIL", bad)
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--playwright", action="store_true", help="drive Chrome through Playwright instead of the command line")
    ap.add_argument("--check-figures", action="store_true", help="measure every figure under print media (implies --playwright)")
    ap.add_argument("--report", default="", help="with --check-figures: write the measurements to this JSON file")
    ap.add_argument("--out-dir", default=str(PLAN), help="where to write the four PDFs (default: plans/kitchen-electrical)")
    ap.add_argument("--chrome", default=CHROME, help="path to the Chrome binary")
    args = ap.parse_args()
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.playwright or args.check_figures:
        return build_with_playwright(out_dir, args.chrome, args.check_figures, args.report)
    build_with_chrome(out_dir, args.chrome)
    return 0


if __name__ == "__main__":
    sys.exit(main())
