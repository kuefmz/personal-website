---
abstract: "Forschungssoftware spielt in den rechnergestützten Wissenschaften eine zentrale Rolle, ist aber schlecht kategorisiert und schwer zu finden oder wiederzuverwenden. Diese Arbeit untersucht, wie sich Texte und Metadaten für skalierbare und nachvollziehbare Klassifizierungsmethoden nutzen lassen. Bestehende Taxonomien werden mit wissenschaftlichen Knowledge Graphs abgeglichen, um Doppelungen und strukturelle Lücken zu finden. Annotierte Datensätze entstehen, indem Publikationen mit Software-Repositories verknüpft werden; Merkmale wie README-Dateien, Abstracts und Quellcode werden mit mehreren Modellen des Machine Learning und Embedding-Strategien verglichen. Vorgeschlagen wird eine Methodik, die semantische Anreicherung und Transformer-Modelle verbindet. Erste Ergebnisse zeigen, wie aussagekräftig Abstracts für die Klassifizierung sind, und machen Grenzen heutiger Taxonomien aus der Community sichtbar."
---

## Worum es geht

Forschungssoftware ist für die rechnergestützten Wissenschaften unverzichtbar. Software-Repositories sind aber oft schwer zu finden, zu vergleichen und wiederzuverwenden, weil ihnen ein einheitliches Klassifizierungssystem fehlt. Diese Arbeit untersucht, wie sich Forschungssoftware mit Signalen einordnen lässt, die in Repositories und zugehörigen Publikationen schon vorhanden sind.

## Untersuchte Signale

Die Studie betrachtet mehrere Informationsquellen für die automatische Klassifizierung von Forschungssoftware:

- Abstracts von Publikationen, die mit Software-Repositories verknüpft sind;
- Inhalte von README-Dateien und Metadaten der Repositories;
- Merkmale aus dem Quellcode;
- Beschreibungen von Software-Kategorien und wissenschaftlichen Kategorien.

Diese Signale werden mit mehreren Modellen des Machine Learning und Embedding-Strategien verglichen, um zu verstehen, welche Darstellungen für die Klassifizierung am nützlichsten sind.

## Taxonomien und wissenschaftliche Knowledge Graphs

Ein zweiter Teil untersucht die Taxonomien, mit denen Forschungssoftware beschrieben wird. Bestehende Kategoriensysteme werden mit wissenschaftlichen Knowledge Graphs abgeglichen, um Überschneidungen, Doppelungen und strukturelle Lücken zu finden.

Das ist wichtig, weil die Qualität der Klassifizierung nicht nur vom Modell abhängt, sondern auch davon, ob die Taxonomie die wissenschaftliche Software klar genug abbildet.

## Methodische Richtung

Die vorgeschlagene Methodik verbindet semantische Anreicherung mit Transformer-Modellen. Annotierte Datensätze entstehen durch die Verknüpfung von Publikationen mit Software-Repositories. So lassen sich Publikationstexte und Signale aus Repositories im selben Ablauf auswerten.

## Erste Ergebnisse

Die im Artikel berichteten ersten Ergebnisse deuten darauf hin, dass Abstracts für die Klassifizierung von Forschungssoftware besonders aussagekräftig sind. Die Analyse zeigt ausserdem Grenzen bestehender Taxonomien aus der Community. Das motiviert weitere Arbeit am Entwurf von Taxonomien und am semantischen Abgleich.

## Verwandte Arbeiten auf dieser Website

Den grösseren Zusammenhang zeigt das [Projekt zur Klassifizierung von Forschungssoftware](/de/projects/research-software-classification/) und mein Artikel über den [Entwurf von Taxonomien für Forschungssoftware (englisch)](/blog/software-taxonomy-for-research-software/). Die [Forschungsübersicht](/de/research/) verbindet diese Arbeit mit meiner übrigen Forschung zu Knowledge Graphs und Software-Metadaten.

Diese Seite fasst den [ISWC-Artikel von 2025 zur Klassifizierung von Forschungssoftware](/assets/iswc25-research-software-classification.pdf) zusammen. Methodik und erste Ergebnisse stehen im Artikel; die Zusammenfassung behauptet nichts, was darüber hinausgeht.

Interesse an einer Zusammenarbeit zu Metadaten oder Klassifizierung von Forschungssoftware? [Schreib mir eine Anfrage](/de/contact/#project-request).
