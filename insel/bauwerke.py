"""Maßstäblich überzeichnete Mikroarchitekturen. Nordzeile zuerst.

Lagen als (Wiederholung, Zeilen) von unten nach oben. Der Punkt lässt frei.
Der Ursprung jeder Form liegt relativ zur Noppe mit der Objektkoordinate.
"""

# H dunkler Stein, A heller Stein, F dunkler Sand, T Sand, W Weiß,
# R Dachrot, B Schwarz, L Gelb. S Blaugrau, D Dunkelgrün.
BAUTEN = {
    # Ringmauer mit vorspringenden Bastionen und gestaffelten weißen Häusern.
    # Der Turm wächst am Ostende des Schiffes über zwei Fensterreihen zum Helm.
    "dalt-vila": (
        -6,
        -6,
        [
            (
                1,
                "....TTT... ..TTTTTT.. .TTTTTTTTT .TTTTTTTT. TTTTTTT... ..TTTTTT.. ......T...",
            ),
            (
                1,
                "....WWW... ..WWWWWW.. .TTTTTTTTT .TTTTTTTT. TTTTTTT... ..TTTTTT.. ......T...",
            ),
            (
                1,
                "....WSW... ..WWWWWW.. .WWWWWWWWF .TTTTTTTT. FTTTTTT... ..TTTTTF.. ......F...",
            ),
            (
                1,
                "....WWW... ..WWWWWW.. .WWWWWWWW. .TTTTTTTT. TTTTTTT... ..WWTTTT.. ......T...",
            ),
            (
                1,
                ".....WW... ..WSWWWW.. .WWWWWWSW. .FTTTTTFF. .FFFFFF... ..WWFFF... ..........",
            ),
            (
                1,
                ".......... ..WWWWWW.. ..WWWWWWW. .TTTTTT... .TTTTTT... ..WSTTT... ..........",
            ),
            (
                1,
                ".......... ....WW.W.. ..WWSWWW.. .TTTTTT... .TFTTTT... ..WWTTT... ..........",
            ),
            (
                1,
                ".......... ....WW.... ..WWWWWW.. .TTTTTT... .TFTTTT... ...WTTT... ..........",
            ),
            (
                1,
                ".......... .......... ...R..WW.. .TTTTTT... .TTTTTT... ....TTT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .RRRFFT... .RRRFTT... ....TAT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .RRR...... ....TTT... ....TTT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... ....THT... ....THT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... ....TTT... ....TTT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... ....THT... ....THT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... ....TTT... ....TTT... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... ....FFF... ....FFF... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... .....F.... .....F.... ..........",
            ),
            (
                1,
                ".......... .......... .......... .......... .....F.... .......... ..........",
            ),
        ],
    ),
    # Felsstufen, zwei versenkte Schächte und ein Olivenbaum am Westrand.
    "puig-des-molins": (
        -6,
        -1,
        [
            (1, "TTT.... FTFHFTT TTTT... TTTT..."),
            (1, "TTT.... THT.TT. THTT... TFTT..."),
            (1, "FTT.... T.T.T.. T.TT... .TT...."),
            (1, "D...... D...... ....... ......."),
            (1, "D...... ....... ....... ......."),
        ],
    ),
    # Dreiteilige Vorhalle vor der hochgezogenen weißen Fassade.
    # Sonnenuhr, Okulus und die kleine Glocke liegen auf getrennten Ebenen.
    "sant-josep": (
        -2,
        -4,
        [
            (1, "..TTT.. .TTTTT. .TTTTT. TTTTTTT TTTTTTT"),
            (2, "..WWW.. .WWWWW. .WWWWW. WWWWWWW WHWBWHW"),
            (1, "..WWW.. .WWWWW. .WWWWW. WWWWWWW WWWBWWW"),
            (1, "..WWW.. .WWWWW. .WWWWW. WWWWWWW WWWWWWW"),
            (2, "..WWW.. .WWWWW. .WWWWW. .WWWWW. ......."),
            (1, "..WWW.. .WWWWW. .WWWWW. .WWWLW. ......."),
            (1, "..WWW.. .WWWWW. .WWWWW. .WWSWW. ......."),
            (1, "..WWW.. .WWWWW. .WWWWW. .WWWWW. ......."),
            (1, "...W... ..WWW.. ..WWW.. ..WWW.. ......."),
            (1, "....... ....... ....... ..WBW.. ......."),
            (1, "....... ....... ....... ..WWW.. ......."),
            (1, "....... ....... ....... ...W... ......."),
        ],
    ),
    # Die Gasse trennt offene Kammern. Ockerfarbener Boden, Ofen in Dunkelrot.
    "sa-caleta": (
        -4,
        -2,
        [
            (1, "TTTTTT TTTTTT TTTTT."),
            (1, "FFFTFF FTFRTF FFTFF."),
            (1, "FFF.FF F.F..F FF.FF."),
        ],
    ),
    # Die sieben Küstenwachtürme folgen ihren jeweiligen Landzungen.
    # Steinbänder, dunkle Türen, flache Brüstungen und gestufte Verjüngungen.
    "ses-portes": (
        -1,
        -1,
        [
            (1, "FF .F"),
            (2, "TH .T"),
            (1, "TT .T"),
            (1, "FF .T"),
            (1, "TT .T"),
            (1, "TH .T"),
            (1, "TT .T"),
            (1, "FF .."),
        ],
    ),
    "savinar": (
        0,
        -2,
        [
            (1, "FF FF FF"),
            (2, "TT TT TT"),
            (1, "TT TF TT"),
            (1, "TT TT TT"),
            (1, "TT TT .T"),
            (2, "TT TH .."),
            (1, "TT TT .."),
            (1, "FF FF .."),
            (1, ".. .T .."),
        ],
    ),
    "rovira": (
        0,
        0,
        [
            (1, "F.. FFF FFF"),
            (2, "T.. TTT TTT"),
            (1, "F.. TTT TFT"),
            (1, "T.. TTT TTT"),
            (1, "... TTT TTT"),
            (2, "... TTT THT"),
            (1, "... TTT TTT"),
            (1, "... FFF FFF"),
            (1, "... TT. TT."),
        ],
    ),
    "molar": (
        -1,
        0,
        [
            (1, "FF FF .F"),
            (2, "TT TT .T"),
            (1, "TT TT .H"),
            (1, "FT TF .."),
            (1, "TT TT .."),
            (2, "TT TH .."),
            (1, "TT TT .."),
            (1, "FF FF .."),
            (1, ".T .. .."),
        ],
    ),
    "carregador": (
        -2,
        -1,
        [
            (1, "FFF FFF .FF"),
            (1, "TTT TTT .TT"),
            (2, "TTT HTT .TT"),
            (1, "TFT TTT .TT"),
            (1, "TTT TTT .TT"),
            (1, ".TT TTT .TT"),
            (1, ".TT .TT .TT"),
            (1, ".FF .FF .FF"),
            (1, ".TT .TT ..."),
        ],
    ),
    "valls": (
        -1,
        0,
        [
            (1, "FF FF"),
            (3, "TT TT"),
            (1, "FT TF"),
            (2, "TT HT"),
            (1, "TT TT"),
            (1, "FF FF"),
            (1, "T. .."),
        ],
    ),
    "portinatx": (
        0,
        0,
        [
            (1, "F. FF FF"),
            (2, "T. TT TT"),
            (1, "T. TT TF"),
            (1, "T. TT TT"),
            (2, ".. TT TH"),
            (1, ".. TT TT"),
            (1, ".. FF FF"),
            (1, ".. .T .."),
        ],
    ),
    # Leuchttürme mit Sockelbau, Laterne und Kappe. Gelb
    # bezeichnet die Optik der drei noch aktiven Leuchttürme.
    "coves-blanques": (
        0,
        -2,
        [
            (1, "FF FF T."),
            (1, "WW WW W."),
            (1, "WS WW H."),
            (1, "WW WW W."),
            (1, "TT WT W."),
            (2, ".. W. W."),
            (1, ".. .. H."),
            (1, ".. .. S."),
            (1, ".. .. R."),
        ],
    ),
    "botafoc": (
        0,
        -2,
        [
            (1, "A A A"),
            (1, "W W W"),
            (1, "S W H"),
            (2, "W W W"),
            (1, "S W S"),
            (1, "W W W"),
            (1, "T W W"),
            (3, ". W W"),
            (1, ". . B"),
            (1, ". . L"),
            (1, ". . H"),
        ],
    ),
    "tagomago": (
        -1,
        0,
        [
            (1, "AA"),
            (1, "WW"),
            (1, "SW"),
            (1, "WW"),
            (1, "TT"),
            (3, "WW"),
            (1, ".H"),
            (1, ".L"),
            (1, ".B"),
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
    # Die geknickte Gasse bleibt zwischen fünf gestaffelten weißen Kuben frei.
    # Zwei Türme aus ockerfarbenem Bruchstein ragen über die flachen Dächer.
    "balafia": (
        -1,
        -1,
        [
            (1, "TTTT TTTT TTTT TTTT TTTT TTTT .TTT"),
            (1, "WWFF WWFF WWTT TTTW FFWW FFWW .WWW"),
            (1, "WWFF WWFF WB.. ...W FFWH FFWW .WHW"),
            (1, "WWFF WWFF WW.. ...W FFWW FFWW .WWW"),
            (1, "WWFF WWFF .... ...W FFWW FFWW ...."),
            (1, "WWFF WWFF .... .... FF.. FFWW ...."),
            (1, "..FF ..FH .... .... FF.. FH.. ...."),
            (1, "..FF ..FF .... .... FF.. FF.. ...."),
            (1, "..FF ..FF .... .... .... .... ...."),
        ],
    ),
}
