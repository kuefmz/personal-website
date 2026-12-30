---
title: "Knowledge Graph oder relationale Datenbank? Beginne mit deiner Frage"
description: "Knowledge Graph oder relationale Datenbank: ein klarer Vergleich, dieselbe Frage in SQL und SPARQL, ein echtes Beispiel aus meiner Forschung und ein Fragebogen, der bei der Entscheidung hilft."
seoTitle: "Knowledge Graph oder relationale Datenbank?"
downloads:
  - file: "knowledge-graph-vs-relational-product-data/de/graph-or-tables-scorecard.xlsx"
    label: "Excel-Fragebogen: zehn Fragen, um im Team zu entscheiden"
---

Nimm Tabellen, ausser du kannst das Problem benennen, das sie nicht lösen.

Das sage ich als jemand mit [einer Doktorarbeit über Knowledge Graphs](/de/research/) in Arbeit. Eine relationale Datenbank wie PostgreSQL ist einfacher zu betreiben, mehr Leute kennen sie, und sie kommt mit Beziehungen sehr gut zurecht. Dass deine Daten Verbindungen haben, ist kein Grund für einen Graphen. Alle Daten haben Verbindungen.

In einer Situation würde ich früh an einen Graphen denken: **wenn mehrere Quellen dieselben Dinge mit verschiedenen Worten beschreiben und es auf die Bedeutung ankommt.**

## Der kurze Vergleich

| Deine Situation | Besserer Anfang |
| --- | --- |
| Bestellungen, Zahlungen, Benutzerkonten | Relational |
| Die Struktur ist bekannt und stabil | Relational |
| Dein Team kann SQL | Relational |
| Viele Quellen, jede mit eigenen Worten | Knowledge Graph |
| Andere Organisationen sollen deine Daten verstehen | Knowledge Graph |
| Quellen widersprechen sich, und du musst beide Aussagen behalten | Beide können es, ein Graph hat dafür einen Standard |
| Ständig kommen neue Arten von Beziehungen dazu | Knowledge Graph |

## Zweimal dieselbe Frage

«Welche Produkte sind von einer Schweizer Marke?»

In SQL kennst du die Tabellen und weisst, wie sie zusammenhängen:

```sql
SELECT p.name
FROM products p
JOIN brands b ON b.id = p.brand_id
WHERE b.country = 'CH';
```

In SPARQL beschreibst du den Weg durch die Daten:

```sparql
SELECT ?name WHERE {
  ?product ex:name ?name ;
           ex:brand ?brand .
  ?brand ex:country "CH" .
}
```

Beide sind etwa gleich lang. Wenn deine Fragen so aussehen, bringt dir ein Graph nichts ausser einer neuen Sprache zum Lernen.

Der Unterschied kommt, wenn eine zweite Quelle es `manufacturer` nennt und eine dritte `madeBy`. Bei Tabellen übersetzt du das im Import-Code, und das Wissen darüber, was dasselbe ist, bleibt in diesem Code versteckt. In einem Graphen kannst du es als Daten aufschreiben: *Diese zwei bedeuten dasselbe*. Andere können das lesen, hinterfragen und wiederverwenden.

## Warum Namen nicht reichen: ein Beispiel aus meiner Forschung

2024 habe ich verglichen, wie zwei grosse Wissenschaftsgraphen, OpenAlex und OpenAIRE, dieselben Forschungsarbeiten in Kategorien einteilen. Mehr als 100 000 Arbeiten kamen in beiden vor.

Ein Fall zeigt das ganze Problem. OpenAIRE hat die Kategorie *lasso (statistics)*. OpenAlex hat *lasso (programming language)*. Dem Namen nach sind das klar zwei verschiedene Dinge. Als wir die Arbeiten lasen, ging es in der zweiten Kategorie aber auch um Statistik. Die Bezeichnung war falsch.

Gefunden haben wir das, weil wir nicht nur die Namen verglichen haben. Wir haben auch geschaut, welche Arbeiten die zwei Kategorien gemeinsam haben. Das Bild oben zeigt dieselbe Prüfung an einem kleinen erfundenen Beispiel. Es zeigt auch den umgekehrten Fall: Beide Quellen sagen *python*, und keine einzige Arbeit ist dieselbe.

**Ein Knowledge Graph hätte uns das nicht gelöst.** Beide Quellen *sind* Knowledge Graphs. Ein Graph gibt dir einen guten Ort, um aufzuschreiben, was Dinge bedeuten. Herausfinden, ob es stimmt, muss immer noch jemand. Die Einzelheiten stehen in [der Publikation](/de/publications/assessing-skg-overlap/).

## Was dich ein Graph kostet

- Dein Team lernt RDF, SPARQL und wie man Bedeutung modelliert.
- Du betreibst ein System mehr, mit eigenen Backups und eigenen Problemen.
- Du brauchst Regeln, weil ein Graph fast alles annimmt. [SHACL](/de/blog/shacl-validation-python-rdf-data/) kann sie prüfen.
- Jemand muss für das Vokabular verantwortlich sein und entscheiden, wann zwei Wörter dasselbe bedeuten.

Der letzte Punkt ist kein technischer, und ich würde ihn zuerst klären.

## Du kannst beides haben

Du musst dich nicht für das ganze System entscheiden. Ein vernünftiger Weg: Bestellungen, Benutzer und Preise bleiben in PostgreSQL, und ein kleiner Graph hält nur die Bedeutung fest. Welche Kategorien passen zusammen, welche Namen gehören zum selben Ding, und wer hat das gesagt?

Mach eines von beiden zum Chef. Wenn man dieselbe Tatsache an beiden Orten ändern kann, widersprechen sie sich bald. Die einfachste Regel: Der Graph wird aus den Tabellen gebaut und kann jederzeit gelöscht und neu gebaut werden.

## «Graphdatenbank» und «Knowledge Graph» sind nicht dasselbe

Eine **Graphdatenbank** wie Neo4j ist eine Art, Daten als Punkte und Linien zu speichern. Sie ist gut darin, langen Ketten von Verbindungen zu folgen. Bei einem **Knowledge Graph** geht es um gemeinsame Bedeutung: Dinge haben weltweit eindeutige Namen, und die Beziehungen sind so definiert, dass andere sie verstehen. Bauen kannst du einen in einer Graphdatenbank, in einem RDF-Store oder teilweise in PostgreSQL.

Lautet deine Frage «Wer ist über fünf Schritte mit wem verbunden?», dann schau dir Graphdatenbanken an. Lautet sie «Meinen wir dasselbe?», dann schau dir Knowledge Graphs an.

## Teste es in einer Woche

Nimm eine echte Frage, die heute mühsam ist. Beantworte sie einmal mit Tabellen und einmal mit einem kleinen Graphen, mit denselben Daten. Dann vergleiche, wie lange es gedauert hat, wer in deinem Team es ändern könnte und was passiert, wenn eine neue Quelle dazukommt.

Der Fragebogen unten hat zehn Fragen, die ihr vorher im Team beantworten könnt. Er sagt euch, wo ihr anfangen könnt, und das Gespräch ist mehr wert als das Ergebnis.

Wenn sich deine Quellen nicht einig sind, [gib mir ein Beispiel für zwei Wörter, die dasselbe bedeuten sollten](/de/contact/#project-request). Das ist meine liebste Art von Problem.
