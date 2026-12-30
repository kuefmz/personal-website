---
title: "Weboldal-audit: mit kell kapnod a végén? Példákkal"
description: "Mit adjon egy weboldal-audit: egyoldalas összefoglalót, bizonyítékkal alátámasztott hibákat, intézkedési tervet felelősökkel, és egy listát arról, amit nem ellenőriztek. Mintajelentéssel."
seoTitle: "Mit adjon egy weboldal-audit? Példákkal"
seoDescription: "Öt dolog, amit egy weboldal-auditnak tartalmaznia kell, egy teljes példával, egy mintajelentéssel és egy kitölthető Excel-tervvel."
downloads:
  - file: "website-audit-deliverables-action-plan/hu/website-action-plan.xlsx"
    label: "Intézkedési terv Excelben, amely kiszámolja, mivel érdemes kezdeni"
  - file: "website-audit-deliverables-action-plan/hu/sample-audit-report.pdf"
    label: "Kétoldalas mintajelentés"
---

Egy weboldal-audit akkor éri meg az árát, ha valaki még aznap nekiállhat a javításnak. Egy 73 pontos eredmény a 100-ból ebben nem segít. Az viszont igen, hogy „a három szolgáltatásoldaladon az ajánlatkérő gomb egy nem létező oldalra visz”.

Mielőtt tehát auditot rendelsz, vagy átadsz egyet az ügyfelednek, nézd meg, benne van-e ez az öt dolog.

| Rész | A kérdés, amire válaszol |
| --- | --- |
| Egyoldalas összefoglaló | Mit csináljunk először? |
| Hibák bizonyítékkal | Mi a baj, és honnan tudod? |
| Intézkedési terv | Ki javítja ki, és milyen sorrendben? |
| Az ellenőrzött oldalak listája | Mit néztél meg, és mit nem? |
| Utóellenőrzés | Tényleg kijavították? |

Készítettem egy mintajelentést egy kitalált pékségnek, és hozzá egy kitölthető intézkedési tervet Excelben. Mindkettőt [a cikk végén](#downloads-title) találod.

## 1. Összefoglaló, amely elfér egy oldalon

Aki egy kis céget vezet, egy oldalt fog elolvasni. A legsürgősebb hiba kerüljön az első mondatba, olyan szavakkal, amelyeket ő is használ:

> 13 oldalból 12-t ellenőriztem. Egy hibát még ma ki kell javítani: az ajánlatkérő gomb egy nem létező oldalra visz. Két másik egyenként egy óránál is kevesebb munka. Az új menü várhat.

Nincs benne pontszám, és nem is hiányzik. A tulajdonos tudja, mi a teendő, és azt is, hogy egy oldalt nem ellenőriztek.

## 2. Hibák, amelyeket más is ellenőrizni tud

Az, hogy „növeld a konverziót”, vélemény. Egy hibaleíráshoz kell egy oldal, egy bizonyíték és egy javítás. Íme egy teljes példa a mintajelentésből:

| Mező | Példa |
| --- | --- |
| Hiba | Az ajánlatkérő gomb egy nem létező oldalra visz |
| Hol | Mindhárom szolgáltatásoldalon, telefonon és számítógépen |
| Bizonyíték | A gomb a `/contact-us/` címre mutat, ott 404-es hiba jön. Az oldal címe most `/contact/` |
| Miért fontos | Aki rendelni szeretne, így nem ér el téged |
| Javítás | A gomb mutasson a `/contact/` címre, a régi cím pedig irányítson át oda |
| Akkor van kész, ha | mindkét cím a kapcsolat oldalt nyitja meg telefonon és számítógépen |

Az utolsó sor végzi a legtöbb munkát. Nélküle a „kész” csak annyit jelent, hogy valaki változtatott valamit. Vele viszont bárki ellenőrizheti.

Figyeld meg azt is, mit nem állít. Nem ígéri, hogy a javítás 20%-kal több rendelést hoz, mert ezt az audit nem tudhatja.

## 3. Intézkedési terv, sorrenddel és felelőssel

Harminc hiba egy listában teher. Ugyanaz a harminc hiba jó sorrendben már terv.

Egy egyszerű módszer: pontozd 1-től 5-ig a munkát és a hatást, aztán oszd el a hatást a munkával. A fenti képen a hibás gomb 5-öt kap, az új menü 0,8-at, pedig a menü hatása majdnem ugyanakkora. Csak éppen ötször annyi munka.

Pontozzatok együtt. A fejlesztő tudja, mennyi munka, a tulajdonos pedig azt, hogy melyik oldal hozza a vevőket. Utána minden sorba **egy** nevet írj. Ami „a csapat” feladata, az senkié.

A szám arra való, hogy elinduljon a beszélgetés, nem arra, hogy lezárja. Ha törvény ír elő egy változtatást, az kerül felülre, akármit mond a képlet.

## 4. Őszinte lista arról, amit nem ellenőriztek

Ez a rész marad ki a legkönnyebben, mert gyengébbnek tűnik tőle a jelentés. Pedig hasznosabb lesz.

Ha a foglalási oldal egy másik cég rendszerén fut, és nem volt hozzáférésed, írd le. Különben az olvasó nem lát hibát a foglalási oldalnál, és azt hiszi, hogy működik.

Ugyanez igaz az eszközökre. Egy crawler meg tudja mondani, hogy van kapcsolatfelvételi űrlap. Azt, hogy az üzenet meg is érkezik valakihez, csak egy tesztüzenet mutatja meg.

## 5. Még egy pillantás a javítás után

Ezt még a munka előtt beszéljétek meg: a jelentéssel véget ér az audit, vagy valaki utána is megnézi? Nyisd meg ugyanazokat az oldalakat, vedd elő az „Akkor van kész, ha” mondatot, és jelöld meg dátummal, melyik hiba javult ki, és melyik van még nyitva.

Ha havonta ellenőrzöd ugyanazt a weboldalt, a hibák tartsák meg a számukat. Így meg tudod különböztetni a visszatérő régi hibát az újtól. Arról, hogyan lehet ezt automatizálni, [az automatikus weboldal-jelentésekről szóló cikkemben](/blog/automated-website-audit-report-workflow/) írok (angolul).

## Öt kérdés, mielőtt auditot rendelsz

1. Láthatok egy hibaleírást egy korábbi jelentésből, az ügyfél neve nélkül?
2. Mely oldalakat ellenőrzöd, és melyeket nem?
3. Ki is próbálod az űrlapokat, vagy csak megnézed őket?
4. Ki állítja sorrendbe a hibákat, és beleszólhatok-e?
5. A javítás után újra megnézed?

Az első kérdés árulja el a legtöbbet. Ha a példa egy képernyőkép egy pontszámmal, akkor tudod, mit fogsz kapni.

Weboldalakat készítek, és olyan eszközöket is, amelyek ellenőrzik őket, például a [Websiteli](/hu/projects/websiteli/) számára. Ha van egy auditod, amellyel senki nem kezd semmit, vagy olyat szeretnél, amellyel lehet dolgozni, <a href="/hu/contact/#project-request" data-analytics-event="cta_click" data-analytics-cta-id="audit_sample_contact" data-analytics-location="article_sample">mesélj a weboldaladról</a>.
