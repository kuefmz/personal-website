---
title: "88% helyes, a számlák fele mégis használhatatlan: a PDF-kinyerés mérése"
description: "Hogyan mérd Pythonban a PDF-kinyerés pontosságát: számold meg a hibás, kihagyott és kitalált értékeket, majd azt, hány dokumentumhoz nem kell ember. Kóddal és Excel-kiértékeléssel."
seoTitle: "A PDF-kinyerés pontosságának mérése Pythonnal"
downloads:
  - file: "evaluate-pdf-extraction-accuracy-python/hu/pdf-extraction-scorecard.xlsx"
    label: "Excel-kiértékelés: illeszd be az értékeket, és kiderül, melyik mező hibás"
---

Képzelj el egy eszközt, amely elolvassa a számláidat, és az értékek 88%-át eltalálja. Hagynád egyedül dolgozni?

A fenti példában a 88% azt jelenti, hogy a számlák **felében** van hiba. 32 értékből négy hiba ártalmatlannak hangzik, de ezek nyolcból négy különböző dokumentumban vannak, és valakinek ki kell derítenie, melyik négyben.

Ezért sosem ítélnék meg egy ilyen eszközt egyetlen szám alapján. Itt van, mit mérj helyette, futtatható kóddal.

## Kezdd 20 valódi dokumentummal és egy emberrel

Nem tudsz pontosságot mérni, ha nem ismered a helyes válaszokat. Ezért előbb egy ember gépeli be őket, **mielőtt** látná, mit talált az eszköz. Különben túl könnyen egyetért vele.

Úgy válaszd ki a dokumentumokat, hogy különbözzenek:

- egy minden fontos beszállítótól vagy űrlaptípusból;
- néhány szkennelt, ferdén is;
- pár olyan, amelyből hiányzik egy érték;
- azok, amelyekre a csapatod már most panaszkodik.

Húsz ilyen többet elárul, mint 200 számla ugyanattól a beszállítótól.

## Háromféle hiba

| | Helyes érték | Az eszköz szerint | Mibe kerül neked |
| --- | --- | --- | --- |
| Hibás | 20.00 | 21.00 | Rossz összeget fizetsz ki, és senki nem veszi észre |
| Kihagyott | 20.00 | semmi | Valakinek be kell gépelnie |
| Kitalált | semmi | 2026-01-10 | Olyan érték kerül a rendszeredbe, amely sosem volt az oldalon |

A kihagyott érték bosszantó. A hibás és a kitalált veszélyes, mert pont úgy néz ki, mint a helyes. Egy eszköz, amely bevallja, hogy nem talált semmit, jobb lehet annál, amelyik mindig válaszol.

Ezt írja le a két szokásos mérőszám is. A **precision** azt kérdezi: ha az eszköz ad egy értéket, megbízhatok benne? A **recall** azt: az értékek mekkora részét találta meg?

## Döntsd el, mi számít egyenlőnek

Ugyanaz a `12.5` és a `12.50`? Összegnél igen. Ugyanaz a `001` és az `1`? Számlaszámnál nem.

Írd le ezeket a szabályokat minden mezőhöz, és maradj szigorú. Ha összehasonlítás előtt minden pontot, kötőjelet és nullát kiveszel, az eszközöd jobb pontszámot kap, de nem lesz jobb. Számoknál pedig sose használd azt, hogy „90%-ban hasonló”: az 1200 és a 7200 nagyon hasonlít.

## A kiértékelő program

Ez a program mezőnként egy értéket hasonlít össze. A hibás érték kétszer számít, mert rossz válasz született, **és** a jó kimaradt. Mentsd el `score_fields.py` néven, és indítsd el így: `python score_fields.py`.

```python
from decimal import Decimal, InvalidOperation


def normalize(field, value):
    if value is None or str(value).strip() == "":
        return None
    text = " ".join(str(value).split())
    if field == "total":
        try:
            amount = Decimal(text)
        except InvalidOperation:
            return ("invalid_amount", text)
        if not amount.is_finite():
            return ("invalid_amount", text)
        return amount
    return text


def score(labels, predictions, fields):
    if set(predictions) - set(labels):
        raise ValueError("predictions contain unknown document IDs")
    results = {}
    for field in fields:
        tp = fp = fn = 0
        for doc_id, expected in labels.items():
            if field not in expected:
                raise ValueError("label must specify each field, including None")
            gold = normalize(field, expected[field])
            actual = normalize(field, predictions.get(doc_id, {}).get(field))
            if gold is not None and actual == gold:
                tp += 1
            else:
                fp += int(actual is not None)
                fn += int(gold is not None)
        results[field] = {
            "tp": tp, "fp": fp, "fn": fn,
            "precision": tp / (tp + fp) if tp + fp else None,
            "recall": tp / (tp + fn) if tp + fn else None,
        }
    return results


if __name__ == "__main__":
    labels = {
        "a": {"invoice_id": "001", "total": "12.50"},
        "b": {"invoice_id": "002", "total": "20.00"},
    }
    predictions = {
        "a": {"invoice_id": "001", "total": "12.5"},
        "b": {"invoice_id": "002", "total": "21.00"},
    }
    result = score(labels, predictions, ["invoice_id", "total"])
    assert result["total"]["precision"] == 0.5
    assert result["total"]["recall"] == 0.5
    assert result["invoice_id"]["recall"] == 1.0
    print(result)
```

Az összegekben már tizedespontnak kell lennie, ezres elválasztó nélkül. Az `1,234` az egyik országban ezerkétszázharmincnégy, a másikban egy egész és egy kicsi, ezt tehát az összehasonlítás előtt rendezd.

## A szám, amit a főnöködnek mutass

A mezőnkénti eredmény a fejlesztőnek mondja meg, mit javítson. Mindenki másnak egy kérdés számít: **hány dokumentum mehet át ember nélkül?**

Egy dokumentum csak akkor számít, ha minden mezője helyes. A példában a számlaszám mind a nyolcon jó, a végösszeg és a fizetési határidő nyolcból haton. Együtt a nyolc számlából csak négy teljes.

Ez a szám azt is megmutatja, mennyit ér az eszköz. Ha a dokumentumok feléhez még mindig ember kell, a munka felénél kevesebbet takarítasz meg, mert az ellenőrzés is időbe telik.

## Hadd mondja azt, hogy „nem vagyok biztos benne”

Ezen gyakran nem egy jobb modell segít a legtöbbet, hanem egy egyszerű ellenőrzés. Ha a számla sorai nem adják ki a végösszeget, küldd emberhez. Így két csoportod lesz: automatikusan elfogadott és emberhez küldött.

Az első csoportot mérd külön. Az ottani hibákat senki nem fogja látni. Az ilyen ellenőrzésekről [a PDF-ek feldolgozásáról szóló cikkben](/hu/blog/pdf-document-processing-python-pipeline/) olvashatsz.

## Tartsd meg a tesztet

Mentsd el a dokumentumokat, a helyes értékeket és az eredményeket. Ha változik az eszköz, a modell vagy a beállítás, futtasd le újra ugyanazt a tesztet. Tegyél félre néhány dokumentumot, amelyet fejlesztés közben sosem használsz. Különben olyan eszközöd lesz, amely pontosan ezt a húszat olvassa kiválóan.

## Próbáld ki kód nélkül

Az alábbi Excel-kiértékelés mindezt tudja. Beilleszted a helyes értékeket a kinyertek mellé, és megmutatja, melyik mező hibás, és hány dokumentum használható.

Szeretnéd tudni, mi lehetséges a saját dokumentumaiddal? [Írj le egyet, és hogy mely értékekre van szükséged](/hu/contact/#project-request). Bizalmas fájlt kérlek, ne küldj az űrlapon.
