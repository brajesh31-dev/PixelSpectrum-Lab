"""Chromium interaction checks against exact staged Pages artifact or live URL."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright, expect
from build_pages import build, FILES

ROOT=Path(__file__).resolve().parents[1]
LIVE="https://brajesh31-dev.github.io/PixelSpectrum-Lab/"
OPERATIONS=("gray","rotate","log","gaussian","gamma","threshold","sobel","dilate","erode","spectrum","roundtrip","lowpass","red","green","blue","compression","template")


def verify(browser,url,sha,width,height):
    context=browser.new_context(viewport={"width":width,"height":height},has_touch=True,reduced_motion="reduce",accept_downloads=True)
    page=context.new_page()
    origin=urlsplit(url)
    unexpected,errors,failures=[],[],[]
    def permitted(u):
        p=urlsplit(u)
        return (p.scheme,p.netloc)==(origin.scheme,origin.netloc) and p.path.startswith(origin.path) and p.path.removeprefix(origin.path) in ("","build-info.json",*FILES)
    def route(r):
        if permitted(r.request.url):r.continue_()
        else:unexpected.append(r.request.url);r.abort()
    page.route("**/*",route)
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("response",lambda r:failures.append(r.url) if r.status>=400 else None)
    page.add_init_script("""window.cameraCalls=0;Object.defineProperty(navigator,'mediaDevices',{value:{getUserMedia:async()=>{window.cameraCalls++;throw Error('Camera forbidden')}}});""")
    assert page.goto(url,wait_until="networkidle").ok
    expect(page.locator("#status")).to_have_text("Experiment complete.")
    assert context.request.get(url+"build-info.json",max_redirects=0).json()=={"commit":sha,"scope":"client-only"}
    for name in FILES:
        response=context.request.get(url+name,max_redirects=0)
        source=ROOT/name if name=="LICENSE" else ROOT/"web"/name
        assert response.ok,name
        assert response.body()==source.read_bytes(),f"Served bytes do not match source: {name}"
    page.keyboard.press("Tab")
    expect(page.locator(".skip")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("#workspace")).to_be_focused()
    page.locator("#operation").focus()
    assert page.locator("#operation").evaluate("(e)=>getComputedStyle(e).outlineStyle==='solid'")
    assert page.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
    assert page.locator("#apply").evaluate("(e)=>getComputedStyle(e).transitionDuration==='0s'")
    for op in OPERATIONS:
        page.locator("#operation").select_option(op)
        expect(page.locator("#status")).to_have_text("Experiment complete.")
        expect(page.locator("#export")).to_be_enabled()
        assert page.locator("#processed").evaluate("(c)=>c.getContext('2d').getImageData(0,0,1,1).data[3]") == 255
        if op=="gaussian":
            expect(page.locator("#comparison")).to_be_visible()
            assert page.locator("#secondary").evaluate("(c)=>c.toDataURL()") != page.locator("#processed").evaluate("(c)=>c.toDataURL()")
        if op=="roundtrip":
            metric=page.locator("#metrics").inner_text()
            err=float(metric.split("maximum error: ")[1].split(". RGB")[0].rstrip("."))
            assert err<1e-12,metric
        if op=="compression":
            metric=page.locator("#metrics").inner_text()
            assert "Encoded PNG:" in metric and "JPEG:" in metric and "bytes" in metric
        if op=="template":
            assert "39, 44" in page.locator("#metrics").inner_text()
    with page.expect_download() as d:
        page.locator("#export").click()
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/"fixture.png";d.value.save_as(path)
        data=path.read_bytes()
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        assert int.from_bytes(data[16:20],"big")==128 and int.from_bytes(data[20:24],"big")==128
        before=page.locator("#original").evaluate("(c)=>c.toDataURL()")
        page.locator("#upload").set_input_files(str(path))
        expect(page.locator("#status")).to_have_text("Experiment complete.")
        expect(page.locator("#export")).to_be_enabled()
        assert page.locator("#original").evaluate("(c)=>c.toDataURL()") != before
    page.locator("#sample").tap()
    expect(page.locator("#status")).to_have_text("Experiment complete.")
    # Hold a real PNG encoder callback while a newer experiment takes over.
    page.evaluate("""() => {
      const canvas = document.querySelector('#processed');
      const encode = canvas.toBlob.bind(canvas);
      canvas.toBlob = (callback, ...options) => encode(blob => {
        window.finishFixtureExport = () => callback(blob);
      }, ...options);
    }""")
    page.locator("#export").click()
    page.wait_for_function("() => typeof window.finishFixtureExport === 'function'")
    page.locator("#operation").select_option("gray")
    expect(page.locator("#status")).to_have_text("Experiment complete.")
    with page.expect_download() as pending:
        page.evaluate("window.finishFixtureExport()")
    assert pending.value.suggested_filename=="pixelspectrum-result.png"
    expect(page.locator("#status")).to_have_text("Experiment complete.")
    page.evaluate("delete document.querySelector('#processed').toBlob")
    assert page.locator("#status").get_attribute("role")=="status"
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    assert page.evaluate("window.cameraCalls")==0
    assert not unexpected and not failures and not errors,(unexpected,failures,errors)
    context.close()
    print(f"PASS {width}x{height}: all 17 operations, local input, PNG export, focus, reduced motion, exact SHA, no unexpected network or camera calls")


def check(url,sha):
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for w,h in [(1440,900),(390,844)]:verify(browser,url,sha,w,h)
        browser.close()

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--expected-sha")
    args=parser.parse_args()
    if args.live:
        if not args.expected_sha:parser.error("--expected-sha is required")
        check(LIVE,args.expected_sha)
    else:
        with TemporaryDirectory() as tmp:
            sha=build(Path(tmp)/"PixelSpectrum-Lab")
            server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=tmp))
            Thread(target=server.serve_forever,daemon=True).start()
            try:check(f"http://127.0.0.1:{server.server_port}/PixelSpectrum-Lab/",sha)
            finally:server.shutdown()
