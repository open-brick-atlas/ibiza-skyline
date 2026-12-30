"""Navigation wie unter dem GitHub-Pages-Unterpfad, mit den echten erzeugten Dateien."""

import json
import os
import sys
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright


def teste(browser, ziel, breite):
    p = browser.new_page(viewport={"width": breite, "height": 870}, reduced_motion="reduce")
    basis = "https://example.test/ibiza-skyline/"
    fehler = []
    p.on("pageerror", lambda e: fehler.append(str(e)))

    def lokal(route):
        url = route.request.url
        if url.startswith(basis):
            datei = ziel / urlsplit(url[len(basis):]).path
            if datei.is_dir():
                datei /= "index.html"
            if datei.resolve().is_relative_to(ziel) and datei.is_file():
                route.fulfill(path=datei)
                return
        fehler.append(url)
        route.abort()

    p.route("**/*", lokal)
    infos = json.loads((ziel / "varianten.json").read_bytes())
    p.goto(basis)
    assert p.locator("#factors button").all_text_contents() == ["1×", "2,5×", "5×"]
    for v in infos:
        slug = v["slug"]
        p.click(f'#factors [data-slug="{slug}"]')
        p.click('#zoom [data-mode="detail"]')
        assert p.url == basis + "#" + slug + "/detail"
        assert p.get_attribute("#openGuide", "href") == f"bauhilfe/{slug}/"
        assert p.get_attribute("#openModel", "href") == f"modell/{slug}/"
        assert p.inner_text("#peak") == f'{v["sa_talaia"]} Platten'
        p.wait_for_function("[...document.querySelectorAll('#pics img')].every(i => i.naturalWidth>0)")
        assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
        p.click("#openModel")
        p.wait_for_selector("#facts")
        assert p.url == basis + f"modell/{slug}/"
        assert p.evaluate("M.stufe") == v["stufe"]
        p.click("#weakest")
        p.wait_for_selector('[data-weak="true"][aria-pressed="true"]')
        assert p.url.startswith(basis + f"bauhilfe/{slug}/#schritt-")
        assert p.evaluate("pages.length") == v["seiten"]
        assert p.evaluate("plan") == json.loads((ziel / "modell" / slug / "plan.json").read_bytes())
        assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
        p.click("#next")
        assert not p.locator("[data-weak]").count()
        p.click("#risk")
        p.wait_for_selector('[data-weak="true"][aria-pressed="true"]')
        p.get_by_role("link", name="Höhenvergleich", exact=True).click()
        p.wait_for_selector("#factors button")
        assert p.url == basis + "#" + slug
        assert p.inner_text('#factors [aria-pressed="true"]') == v["label"]
    assert not fehler, fehler
    p.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"), args=["--disable-webgl"])
        for breite in [390, 1360]:
            teste(browser, Path(sys.argv[1]).resolve(), breite)
        browser.close()
