"""Optionaler Browser-Test für den fertigen HTML-Export, lokal oder in CI."""

import json
import os
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright


def teste(browser, pfad, mobil):
    plan = json.loads((pfad.parent / "plan.json").read_text(encoding="utf-8"))
    seiten = plan["pages"]
    teile = [teil for seite in seiten for teil in seite["items"]]
    lagen = len({teil[-1] for teil in teile})
    breite = max(x + b for _, x, _, b, _, _ in teile) - min(teil[1] for teil in teile)
    tiefe = max(y + t for _, _, y, _, t, _ in teile) - min(teil[2] for teil in teile)
    fliesen = {nr for nr, daten in plan["parts"].items() if daten[0].startswith("Tile ")}
    schritt, fliese = next(
        (seite["s"], teil[0]) for seite in seiten for teil in seite["items"] if teil[0] in fliesen
    )
    fehler = []
    p = browser.new_page(
        viewport={"width": 390 if mobil else 1360, "height": 870}, reduced_motion="reduce"
    )
    p.on("pageerror", lambda e: fehler.append(str(e)))
    p.on("console", lambda m: fehler.append(m.text) if m.type == "error" else None)
    p.on("request", lambda r: fehler.append(r.url) if r.url.startswith("http") else None)
    p.goto(pfad.as_uri())
    assert p.locator("h1").is_visible() and p.inner_text("h1") == "Eivissa"
    assert "IBIZA" in p.inner_text(".eyebrow").upper()
    assert p.locator("#places button").count() == p.evaluate("M.orte.length")
    assert set(p.evaluate("M.fliesen")) == fliesen
    anzahl = f"{len(teile):,}".replace(",", ".")
    assert p.inner_text("#facts") == f"{anzahl} Teile · {breite} × {tiefe} Noppen"
    # Der Schatten folgt der belegten Fläche und lässt freie Ecken aus.
    assert p.eval_on_selector(
        "#shadow",
        """(path,[x,y]) => path.isPointInFill(new DOMPoint(x+.5,y+.5))
            && !path.isPointInFill(new DOMPoint(.5,.5))""",
        teile[0][1:3],
    )
    assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
    p.click("#coast")
    p.click("#in")
    assert p.locator("#coastline").is_visible()
    p.click("#home")
    assert p.locator("#coastline").is_hidden()
    p.locator("#places button").filter(has_text="Moscarter").click()
    assert "Moscarter" in p.inner_text("#heading")
    p.click("#home")
    p.click("#prev")
    assert p.locator("#layer").input_value() == str(lagen - 1)
    p.click("#next")
    p.click("#build summary")
    p.wait_for_selector("#materials button")
    assert p.locator("#materials button").count() == len(seiten[0]["items"])
    p.click("#forward")
    assert p.inner_text("#stepNo") == f"2 / {len(seiten)}"
    p.locator("#materials button").first.click()
    p.click("#backward")
    # Eine echte Fliese in der Liste auswählen und im Modell antippen.
    p.eval_on_selector(
        "#step", "(el,s)=>{el.value=s;el.dispatchEvent(new Event('input'))}", schritt
    )
    assert "EIVISSA" in p.inner_text("#buildhint")
    p.locator("#materials button").filter(has_text=fliese).first.click()
    p.click("#model")
    assert "Fliese" in p.inner_text("#piece") and fliese in p.inner_text("#piece")
    assert f"Schritt {schritt}" in p.inner_text("#dims")
    # Für jeden Schritt alle Elementnummern und Teilearten mit dem Bauplan vergleichen.
    if not mobil:
        listen = p.evaluate("""() => {
            const slider=document.getElementById('step');
            const lists=[];
            for(let s=1;s<=Number(slider.max);s++){
                slider.value=s;slider.dispatchEvent(new Event('input'));
                lists.push(Array.from(document.querySelectorAll('#materials button'),
                    b=>b.querySelector('span').firstChild.textContent));
            }
            return lists;
        }""")
        assert listen == [
            [
                f"{'Fliese' if nr in fliesen else 'Platte'} {b} × {t} · {nr}"
                for nr, _, _, b, t, _ in seite["items"]
            ]
            for seite in seiten
        ]
        assert p.locator("#forward").is_disabled()
    p.click("#build summary")
    p.wait_for_selector("#layer")
    assert p.locator("#layer").input_value() == str(lagen)
    p.click("#joints summary")
    p.wait_for_selector("#risks")
    assert p.locator("#layer").input_value() == "2"
    kritisch = p.evaluate("M.sockel.punkte")
    assert p.locator("#risks circle").count() == len(kritisch) == 29
    assert p.locator("#jointSelect option").count() == 1 + len(kritisch)
    for seite, id in (("unten", "lowerSeams"), ("oben", "upperSeams")):
        pfade = p.get_attribute("#" + id, "d")
        assert pfade.count("M") == p.evaluate("M.sockel." + seite + ".gesamt")
    p.click("#prev")
    p.wait_for_selector("#upperSeams", state="hidden")
    p.click("#next")
    p.wait_for_selector("#upperSeams", state="visible")
    for i, q in enumerate(kritisch):
        schritte = [
            str(seite["s"])
            for seite in seiten
            for _, x, y, b, t, z in seite["items"]
            if z <= 2 and x <= q["x"] < x + b and y <= q["y"] < y + t
        ]
        p.select_option("#jointSelect", str(i))
        assert " und ".join(schritte) in p.inner_text("#riskSpot")
        assert p.evaluate("[view.x,view.y]") == [q["x"] + 0.5, q["y"] + 0.5]
    assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
    p.click("#home")
    assert p.locator("#risks").is_hidden()
    assert p.locator("#layer").input_value() == str(lagen)
    p.click("#build summary")
    p.wait_for_selector("#materials button")
    p.click("#joints summary")
    p.wait_for_selector("#risks")
    assert p.locator("#materials").is_hidden()
    p.click("#joints summary")
    p.wait_for_selector("#risks", state="hidden")
    assert p.locator("#layer").input_value() == str(lagen)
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
