"""Record a real browser session against the running Relate application."""
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
from imageio_ffmpeg import get_ffmpeg_exe

out = Path("demo")
out.mkdir(exist_ok=True)
env = {**os.environ, "IMPACTTRACE_STORE": str(out.resolve() / "demo.rl")}
server = subprocess.Popen([sys.executable, "app.py"], env=env)
try:
    for _ in range(60):
        try:
            with urllib.request.urlopen("http://127.0.0.1:8000/api/catalog", timeout=1) as response:
                if response.status == 200:
                    break
        except Exception:
            time.sleep(1)
    else:
        raise RuntimeError("Application did not start")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1440, "height": 900}, record_video_dir=str(out), record_video_size={"width":1440,"height":900})
        page = context.new_page()
        page.goto("http://127.0.0.1:8000")
        page.wait_for_function("document.getElementById('status').textContent.startsWith('Connected')")
        page.screenshot(path=str(out/"01-dashboard.png"))
        def caption(message, seconds):
            page.evaluate("""(message) => {let e=document.getElementById('demo-caption'); if(!e){e=document.createElement('div');e.id='demo-caption';e.style.cssText='position:fixed;bottom:20px;left:5%;width:90%;padding:18px;background:#071725;color:#fff;border:1px solid #78e6b4;border-radius:12px;text-align:center;font:600 22px system-ui;z-index:1000;box-shadow:0 8px 24px #0008';document.body.append(e)}e.textContent=message}""", message)
            page.wait_for_timeout(seconds * 1000)
        caption("ImpactTrace | Connected Product Decisions — actual local Relate-powered prototype", 10)
        caption("A wallet transfer-limit change can affect screens, APIs, controls and release readiness. Select the requirement to trace its downstream impact.", 12)
        page.locator("#graph").scroll_into_view_if_needed()
        caption("Relate supplies the connected graph. Parameterized Cypher queries expand the dependency paths, bounded by the selected depth.", 12)
        page.locator("#items").scroll_into_view_if_needed()
        page.evaluate("document.getElementById('demo-caption')?.remove()")
        page.screenshot(path=str(out/"02-evidence.png"))
        caption("Each impacted artifact has an evidence path. Tests and controls are flagged for review; the example data is synthetic.", 12)
        page.evaluate("window.scrollTo(0,0)")
        page.select_option("#artifact","R2")
        page.locator("button").click()
        page.wait_for_function("document.getElementById('status').textContent.includes('Require step-up authentication')")
        page.locator("#graph").scroll_into_view_if_needed()
        page.evaluate("document.getElementById('demo-caption')?.remove()")
        page.screenshot(path=str(out/"03-step-up.png"))
        caption("Switching to step-up authentication reveals a different impact graph. The results come from the actual embedded database.", 12)
        page.evaluate("window.scrollTo(0,0)")
        caption("Open-source prototype • github.com/samertall/impacttrace-relate • Understand the impact before making the change.", 12)
        video = page.video
        context.close()
        browser.close()
        source = Path(video.path())
        subprocess.run([get_ffmpeg_exe(),"-y","-i",str(source),"-c:v","libx264","-pix_fmt","yuv420p","-crf","22","-movflags","+faststart",str(out/"impacttrace-demo.mp4")],check=True)
finally:
    server.terminate()
    server.wait(timeout=10)
