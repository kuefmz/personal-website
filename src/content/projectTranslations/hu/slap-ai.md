---
title: "Slap AI"
description: "Statikus Astro-weboldal egy különleges termék piacra lépése előtt: a kereslet felmérése, feliratkozások gyűjtése és a bevezetés mérése."
status: "Indulás előtt"
previewImageAlt: "Képernyőkép a Slap AI termékoldaláról"
---

A Slap AI szándékosan egyszerű, indulás előtti weboldal egy vicces asztali termékhez, amelyet a bosszantó vagy magabiztosan téves MI-válaszok ihlettek. Az oldal célja, hogy előbb az érdeklődés derüljön ki, és csak utána épüljön bonyolultabb háttérrendszer.

## Háttér

Egy induló fizikai terméknél a weboldalnak más a dolga, mint egy kiforrott alkalmazásnál: gyorsan elmagyarázni az ötletet, emlékezetessé tenni a terméket, összegyűjteni az érdeklődőket, és mérhető célt adni a marketingkísérleteknek.

## Az én szerepem

Én terveztem és fejlesztettem az oldalt, a feliratkozás folyamatát, az analitikát, a feliratkozások bekötését, az üzembe helyezést és az induláshoz szükséges tartalmat.

## Technikai kihívások

- Statikus oldal, amely mégis támogatja a feliratkozást és az előrendelést.
- Külső végpont bekötése teljes háttéralkalmazás nélkül.
- Analitika és hozzájáruláskezelés az oldal lassítása nélkül.
- A GitHub Pages és a saját domain megbízható beállítása.
- Elég egyszerű termékbemutató a közösségi médiából és hirdetésekből érkezőknek.

## Architektúra

Az oldal Astróval, HTML-lel, CSS-sel és kevés böngészőoldali JavaScripttel készült. A feliratkozásokat külső végpont kezeli, nem külön adatbázis. Így a rendszer kicsi marad, a keresletet mégis fel lehet mérni.

## Kapcsolódó cikkek (angolul)

- [A Slap AI készítése: Astro-oldal indulás előtt a GitHub Pagesen](/blog/slap-ai-astro-github-pages-prelaunch/)
- [Saját domain és HTTPS a GitHub Pagesen](/blog/github-pages-custom-domain-https-slap-ai/)
- [Statikus űrlapból Google Táblázat Apps Scripttel](/blog/static-form-google-sheets-apps-script/)
