"""Optionaler Browser-Test für den fertigen HTML-Export, lokal oder in CI."""

import os
from pathlib import Path
import sys
import tempfile

from playwright.sync_api import sync_playwright


def teste(browser, pfad, mobil):
    fehler = []
    p = browser.new_page(
        viewport={"width": 390 if mobil else 1360, "height": 870}, reduced_motion="reduce"
    )
    p.on("pageerror", lambda e: fehler.append(str(e)))
    p.on("request", lambda r: fehler.append(r.url) if r.url.startswith("http") else None)
    p.set_default_timeout(12000)
    p.goto(pfad.as_uri())
    assert p.locator("#places button").count() == 9
    assert "3.567" in p.inner_text("#facts")
    assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
    p.click("#coast")
    p.click("#in")
    assert p.locator("#coastline").is_visible()
    p.click("#home")
    assert p.locator("#coastline").is_hidden()
    p.locator("#places button").nth(7).click()
    assert "Moscarter" in p.inner_text("#heading")
    p.click("#home")
    p.click("#prev")
    assert p.locator("#layer").input_value() == "18"
    p.click("#next")
    p.click("#build summary")
    p.wait_for_selector("#materials button")
    assert p.locator("#materials button").count() == 16
    p.click("#forward")
    assert "2 / 233" in p.inner_text("#stepNo")
    p.locator("#materials button").first.click()
    p.click("#backward")
    # Sämtliche Schritte und gezeichnete Materiallisten in der Benutzeroberfläche durchlaufen.
    if not mobil:
        assert (
            p.evaluate("""() => {
            let count=0;
            const slider=document.getElementById('step');
            for(let s=1;s<=233;s++){
                slider.value=s;slider.dispatchEvent(new Event('input'));
                const n=document.querySelectorAll('#materials button').length;
                if(n<1||n>16)return -1;
                count+=n;
            }
            return count;
        }""")
            == 3567
        )
        assert p.locator("#forward").is_disabled()
    p.click("#build summary")
    p.wait_for_selector("#layer")
    assert p.locator("#layer").input_value() == "19"
    p.click("#about")
    with tempfile.TemporaryDirectory() as d:
        for id, name in [("csv", "pick-a-brick.csv"), ("ldr", "ibiza.ldr")]:
            with p.expect_download() as ev:
                p.click("#" + id)
            ziel = Path(d) / name
            ev.value.save_as(ziel)
            assert ziel.read_bytes() == (pfad.parent / name).read_bytes()
    p.click("#close")
    assert not fehler, fehler
    print("Breite", p.viewport_size["width"], "Pixel · WebGL2", p.evaluate("!!gl"), "· OK")
    p.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        for mobil in [True, False]:
            args = ["--disable-webgl"] if mobil else ["--enable-unsafe-swiftshader"]
            browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"), args=args)
            teste(browser, Path(sys.argv[1]).resolve(), mobil)
            browser.close()
