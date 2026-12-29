"""Neun maßstäblich überzeichnete Mikroarchitekturen. Nordzeile zuerst.

Lagen als (Wiederholung, Zeilen) von unten nach oben. Der Punkt lässt frei.
Der Ursprung jeder Form liegt relativ zur Noppe mit der Objektkoordinate.
"""

# H dunkler Stein, A heller Stein, F dunkler Sand, T Sand, W Weiß,
# R Dachrot, B Schwarz, L Gelb. Der Schiffseinsatz ist farblich angedeutet.
BAUTEN = {
    "dalt-vila": (
        -4,
        -2,
        [
            (1, "FTTTT. TTTTTT TTTTT."),
            (1, "TTTTT. TWWTTT TTTTT."),
            (1, "TWWWT. TWWTTT TFTTT."),
            (1, ".WWWT. TWTTTT T.TTT."),
            (1, ".WRWT. .WTTT. ..TTT."),
            (2, "...... ..TTT. ..TTT."),
            (1, "...... ..RRT. ..RRT."),
            (1, "...... ....T. ....T."),
            (1, "...... ....H. ....H."),
            (1, "...... ....T. ....T."),
            (1, "...... ....R. ....R."),
            (1, "...... ...... ....R."),
        ],
    ),
    "sant-josep": (
        -2,
        -1,
        [
            (1, "TTTTT WWWWW WWWWW"),
            (2, ".WWW. WWWWW WBWBW"),
            (1, ".WWW. WWWWW WWWWW"),
            (1, ".WWW. .WWW. .WWW."),
            (1, "..W.. ..W.. ..W.."),
            (1, "..... ..... ..B.."),
            (1, "..... ..... ..W.."),
        ],
    ),
    "sant-miquel": (
        -2,
        -1,
        [
            (1, "TTTTT .TTT. .TTT."),
            (3, "WWWWW .WWW. .WWW."),
            (1, "WWWWW ..W.. .WWW."),
            (1, "..W.. ..W.. .WWW."),
            (1, "..... ..... .W.W."),
            (1, "..... ..... ...W."),
        ],
    ),
    "puig-de-missa": (
        -3,
        -1,
        [
            (1, "TTTTT TTTTT TTTT."),
            (3, "WWTTT WWWTT WWWW."),
            (1, "WWTTT WWWTT WWWW."),
            (1, "WW.FF .WWFF .W..."),
            (1, ".W... .WW.. .W..."),
            (1, "..... .W... .B..."),
            (1, "..... ..... .W..."),
        ],
    ),
    "sant-antoni": (
        -1,
        0,
        [
            (1, "AAA"),
            (1, "WWW"),
            (1, "WHW"),
            (1, "WLW"),
            (2, "WBW"),
            (1, "WWW"),
            (2, ".W."),
        ],
    ),
    "moscarter": (
        0,
        0,
        [
            (1, "AA AA"),
            (1, "WW WW"),
            (1, "BW WW"),
            (1, "BB WW"),
            (1, "WB WB"),
            (1, "WW BB"),
            (1, "BW BW"),
            (1, "BB WW"),
            (1, "WB WB"),
            (1, "WW BB"),
            (1, "WW WW"),
            (1, "BB BB"),
            (1, "L. .."),
            (1, "B. .."),
        ],
    ),
    "portinatx": (
        0,
        0,
        [
            (1, "F. FF"),
            (2, "T. TT"),
            (1, "T. T."),
            (1, "T. .."),
            (1, "F. .."),
        ],
    ),
    "ses-portes": (
        -1,
        -1,
        [
            (1, "FF .F"),
            (2, "TT .T"),
            (1, ".T .T"),
            (1, ".. .T"),
            (1, ".. .F"),
        ],
    ),
    "savinar": (
        0,
        -1,
        [
            (1, "FF FF"),
            (2, "TT TT"),
            (1, "TT TT"),
            (1, "T. T."),
            (1, ".. F."),
        ],
    ),
}
