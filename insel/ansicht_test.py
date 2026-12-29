"""Optionaler Browser-Test für den fertigen HTML-Export, lokal oder in CI."""

import json
import os
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright


def bauwerke(p, seiten):
    orte = p.evaluate("M.orte")
    assert p.locator("#chapter option").count() == len(orte) + 1
    assert {s for ort in orte for s in range(ort["start"], ort["ende"] + 1)} == set(
        range(min(o["start"] for o in orte), len(seiten) + 1)
    )
    # Auch in der dichten Altstadt muss der Mittelpunkt jeder Marke anklickbar sein.
    p.wait_for_function("""() => [...document.querySelectorAll('#pins button')].every(b=>{
        const r=b.getBoundingClientRect();
        return !b.hidden && b.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2));
    })""")
    dalt, puig = [
        next(i for i, o in enumerate(orte) if o["id"] == name)
        for name in ("dalt-vila", "puig-des-molins")
    ]
    for i in [dalt, puig]:
        p.locator("#pins button").nth(i).click()
        assert p.inner_text("#heading") == orte[i]["name"]
        if i == dalt:
            p.click("#home")
    p.click("#solo")
    p.wait_for_selector("#pins button", state="hidden")
    assert p.locator("#scale").is_hidden() and p.locator("#coast").is_hidden()
    assert p.locator("#layers").is_hidden() and p.locator("#backToMap").is_visible()
    p.click("#top")
    p.click("#out")
    p.wait_for_function("projection.u===1 && view.zoom<1")
    # Ein leerer Bildpunkt mit ausgeblendeter Sockelplatte darf kein Teil liefern.
    assert p.evaluate("""() => {
        for(const [x,y,z,w,d] of parts){
            if(z!==0)continue;
            for(let j=y;j<y+d;j++)for(let i=x;i<x+w;i++){
                if(surface[j*W+i]!==-1)continue;
                const [u,v]=projection.at(i+.5,j+.5,0);
                if(u>0&&u<projection.w&&v>0&&v<projection.h){
                    inspect(u,v);return $('detail').hidden;
                }
            }
        }
        return false;
    }""")
    p.click("#backToMap")
    assert p.locator("#solo").get_attribute("aria-pressed") == "false"
    assert p.locator("#scale").is_visible()
    # Alle Einzelansichten prüfen, auch bei seitlich versetzten Fundamenten.
    assert p.evaluate("""() => places.every((place,i)=>{
        select(i);soloMode(true);
        const wanted=M.schritte.flatMap((s,k)=>s>=place.start&&s<=place.ende?[k]:[]);
        const v=project();
        return visible.length===wanted.length && visible.every((k,n)=>k===wanted[n]) &&
          surface.every(k=>k===-1||wanted.includes(k)) && wanted.every(k=>{
            const [x,y,z,w,d,h]=parts[k];
            for(const a of [x,x+w])for(const b of [y,y+d])
              for(const c of [z*elevation,(z+h)*elevation+.22]){
                const [u,t]=v.at(a,b,c);
                if(u<0||u>v.w||t<0||t>v.h)return false;
              }
            return true;
          });
    })""")
    p.click("#joints summary")
    p.wait_for_selector("#risks")
    assert p.locator("#backToMap").is_hidden()
    p.click("#home")
    p.locator("#places button").nth(dalt).click()
    p.click("#solo")
    p.click("#begin")
    p.wait_for_selector("#materials button")
    assert p.locator("#step").input_value() == str(orte[dalt]["start"])
    assert orte[dalt]["name"] in p.inner_text("#buildhint")
    assert p.locator("#backToMap").is_hidden() and p.locator("#coast").is_hidden()
    # Die hohe Kathedrale ist bereits fertig, wenn die nächste Gründung beginnt.
    s = orte[puig]["start"]
    p.select_option("#chapter", str(s))
    assert orte[puig]["name"] in p.inner_text("#buildhint")
    assert p.locator("#step").input_value() == str(s)
    assert p.evaluate("visible.length") == sum(
        len(seite["items"]) for seite in seiten if seite["s"] <= s
    )
    assert p.evaluate("""() => visible.some(i=>parts[i][2]+parts[i][5]>levels[layer.value-1])""")
    assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
    p.click("#backward")
    assert orte[dalt]["name"] in p.inner_text("#buildhint")
    p.select_option("#chapter", "1")
    p.click("#build summary")
    p.wait_for_selector("#layer")
    assert p.locator("#coast").is_visible()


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
    bauwerke(p, seiten)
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
    assert p.locator("#risks circle").count() == len(kritisch) > 0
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
    assert p.locator('#info > p > a[href="https://whc.unesco.org/en/list/417/maps/"]').is_visible()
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
