"""Capture portfolio screenshots of the checked-out Explore Your Bible app."""
from pathlib import Path
from datetime import datetime, timedelta, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
import os
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "docs" / "screenshots"
OUTPUT.mkdir(parents=True, exist_ok=True)
os.chdir(ROOT)
server = ThreadingHTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_port}/"
NOW = datetime(2026, 12, 21, 10, 0, tzinfo=timezone(timedelta(hours=-6)))

def capture(browser, name, route, mobile=False, expect=None, advent=False):
    width, height = (390, 940) if mobile else (1440, 1050)
    ctx = browser.new_context(viewport={"width": width, "height": height},
        device_scale_factor=2 if mobile else 1, is_mobile=mobile,
        has_touch=mobile, timezone_id="America/Chicago", reduced_motion="reduce",
        service_workers="block")
    p = ctx.new_page()
    errors = []
    p.on("pageerror", lambda err: errors.append(str(err)))
    # No analytics or third-party calls except the public fonts used by the app.
    p.route("**/*", lambda r: r.continue_() if r.request.url.startswith(BASE) or
        r.request.url.startswith(("https://fonts.googleapis.com/", "https://fonts.gstatic.com/"))
        else r.abort())
    p.clock.set_fixed_time(NOW)
    p.goto(BASE+route, wait_until="domcontentloaded")
    if route.startswith("child/"):
        p.locator("header").wait_for()
        if advent:
            p.locator("#advent").wait_for(state="visible")
    else:
        p.wait_for_function("document.querySelector('#app')?.innerText.trim().length > 150")
    if expect:
        p.wait_for_function("(s) => document.body.innerText.toLowerCase().includes(s.toLowerCase())", arg=expect, timeout=15000)
    try:
        p.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        print("Some nonessential requests are still loading", name)
    p.evaluate("document.fonts.ready")
    if advent:
        p.evaluate("window.scrollTo(0, Math.max(0, document.querySelector('#advent').getBoundingClientRect().top + window.scrollY - 100))")
    else:
        p.evaluate("window.scrollTo(0, 0)")
    p.wait_for_timeout(250)
    assert not errors, (name, errors)
    assert p.locator("body").inner_text().strip(), name
    print("Captured:", name, "—", p.title(), "—", p.locator("body").inner_text()[:180].replace("\n"," | "))
    p.screenshot(path=str(OUTPUT/name),animations="disabled")
    ctx.close()

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    capture(browser, "home.png", "", expect="The Bible in One Story")
    capture(browser, "mobile-path.png", "?tab=plan&pathId=story&pathStep=3", True, expect="The Bible in One Story")
    capture(browser, "mobile-paths.png", "?tab=plan", True, expect="The Bible in One Story")
    capture(browser, "traditions.png", "?tab=compare")
    capture(browser, "path-step.png", "?tab=plan&pathId=story&pathStep=3", expect="The Bible in One Story")
    capture(browser, "reader.png", "?tab=read&book=gen&chap=1", expect="In the beginning")
    capture(browser, "story.png", "?tab=story&era=2")
    capture(browser, "mobile-kids.png", "child/explorers/#advent", True, expect="Advent Quest", advent=True)
    capture(browser, "mobile-little.png", "child/little/#advent", True, advent=True)
    capture(browser, "advent.png", "?tab=plan&pathId=advent&pathStep=21", expect="Advent")
    capture(browser, "themes.png", "?tab=themes")
    browser.close()
server.shutdown()
