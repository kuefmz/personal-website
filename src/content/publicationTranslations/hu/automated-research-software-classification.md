---
abstract: "A kutatási szoftverek kulcsszerepet játszanak a számítógépes tudományokban, mégis rosszul kategorizáltak, nehéz megtalálni és újra felhasználni őket. Ez a kutatás azt vizsgálja, hogyan lehet szöveges adatokból és metaadatokból skálázható és értelmezhető osztályozási módszereket fejleszteni. A meglévő taxonómiákat tudományos tudásgráfokhoz illesztve értékeli, hogy feltárja az ismétlődéseket és a szerkezeti hiányokat. A címkézett adathalmazok publikációk és szoftverrepositoryk összekapcsolásával készülnek, a szoftverek jellemzőit, például a README-fájlokat, absztraktokat és a forráskód jellemzőit pedig több gépi tanulási modell és beágyazási stratégia méri össze. A javasolt módszertan a szemantikus gazdagítást transzformer alapú modellekkel köti össze. Az előzetes eredmények szerint az absztraktok sokat segítenek az osztályozásban, és láthatóvá válnak a mai közösségi taxonómiák korlátai."
---

## Milyen problémáról szól

A kutatási szoftverek nélkülözhetetlenek a számítógépes tudományokban, de a szoftverrepositorykat gyakran nehéz megtalálni, összehasonlítani és újra felhasználni, mert nincs egységes osztályozási rendszerük. Ez a munka azt vizsgálja, hogyan lehet a kutatási szoftvereket olyan jelek alapján kategorizálni, amelyek a repositorykban és a hozzájuk tartozó publikációkban már megvannak.

## A vizsgált jelek

A tanulmány több információforrást vizsgál a kutatási szoftverek automatikus osztályozásához:

- szoftverrepositorykhoz kapcsolódó publikációk absztraktjai;
- README-fájlok tartalma és a repositoryk metaadatai;
- a forráskódból származó jellemzők;
- szoftveres és tudományos kategóriák leírásai.

Ezeket több gépi tanulási modell és beágyazási stratégia méri össze, hogy kiderüljön, melyik ábrázolás a leghasznosabb az osztályozáshoz.

## Taxonómiák és tudományos tudásgráfok

A munka második része a kutatási szoftverek leírására használt taxonómiákat vizsgálja. A meglévő kategóriarendszereket tudományos tudásgráfokhoz illeszti, hogy megtalálja az átfedéseket, az ismétlődéseket és a szerkezeti hiányokat.

Ez azért fontos, mert az osztályozás minősége nem csak a modellen múlik, hanem azon is, hogy a taxonómia elég világosan írja-e le a tudományos szoftverek világát.

## Módszertani irány

A javasolt módszertan a szemantikus gazdagítást transzformer alapú modellekkel köti össze. A címkézett adathalmazok publikációk és szoftverrepositoryk összekapcsolásával készülnek, így a publikációk szövege és a repositoryk jelei ugyanabban a folyamatban értékelhetők ki.

## Előzetes eredmények

A cikkben közölt előzetes eredmények szerint az absztraktok különösen sokat segítenek a kutatási szoftverek osztályozásában. Az elemzés a meglévő közösségi taxonómiák korlátait is megmutatja, ami további munkát indokol a taxonómiák kialakításán és a szemantikus illesztésen.

## Kapcsolódó munkák ezen az oldalon

A tágabb kutatási hátteret a [kutatási szoftverek osztályozásáról szóló projekt](/hu/projects/research-software-classification/) és a [kutatási szoftverek taxonómiájáról szóló cikkem (angolul)](/blog/software-taxonomy-for-research-software/) mutatja be. A [kutatási áttekintő](/hu/research/) köti össze ezt a munkát a tudásgráfokról és szoftvermetaadatokról szóló többi kutatásommal.

Ez az oldal a [kutatási szoftverek osztályozásáról szóló 2025-ös ISWC-cikk](/assets/iswc25-research-software-classification.pdf) összefoglalója. A módszertan és az előzetes eredmények a cikkben olvashatók, az összefoglaló nem állít többet annál.

Érdekel egy együttműködés kutatási szoftverek metaadatairól vagy osztályozásáról? [Írj nekem](/hu/contact/#project-request).
