---
title: "Knowledge Graph or Relational Database? Start With Your Question"
description: "Knowledge graph vs relational database: a clear comparison, the same question in SQL and SPARQL, a real example from my research, and a scorecard to help you decide."
seoTitle: "Knowledge Graph vs Relational Database"
publishedAt: 2026-09-27
updatedAt: 2026-12-30
tags: ["Knowledge Graph", "RDF", "PostgreSQL", "Data Modeling", "Semantic Web"]
category: "Knowledge Graphs"
draft: false
downloads:
  - file: "knowledge-graph-vs-relational-product-data/graph-or-tables-scorecard.xlsx"
    label: "Excel scorecard: ten questions to decide with your team"
---

Take tables, unless you can name the problem that they don't solve.

I say that as somebody who does [a PhD about knowledge graphs](/research/). A relational database such as PostgreSQL is easier to run, more people know it, and it handles relationships very well. That your data has connections is not a reason for a graph. All data has connections.

There is one situation where I would think about a graph early: **when several sources describe the same things in different words, and the meaning matters.**

## The short comparison

| Your situation | Better start |
| --- | --- |
| Orders, payments, user accounts | Relational |
| The structure is known and stable | Relational |
| Your team knows SQL | Relational |
| Many sources, each with its own words | Knowledge graph |
| Other organisations should understand your data | Knowledge graph |
| Sources disagree and you must keep both statements | Both can do it, a graph has a standard way |
| New kinds of relationships appear all the time | Knowledge graph |

## The same question, twice

"Which products are from a Swiss brand?"

In SQL, you know the tables and how they fit together:

```sql
SELECT p.name
FROM products p
JOIN brands b ON b.id = p.brand_id
WHERE b.country = 'CH';
```

In SPARQL, you describe the path through the data:

```sparql
SELECT ?name WHERE {
  ?product ex:name ?name ;
           ex:brand ?brand .
  ?brand ex:country "CH" .
}
```

They are about equally long. If this is your kind of question, a graph gives you nothing except a new language to learn.

The difference comes when a second source calls it `manufacturer` and a third one `madeBy`. In tables, you translate them in your import code, and the knowledge about what is the same stays hidden in that code. In a graph, you can write it down as data: *these two mean the same*. Others can read it, question it and use it again.

## Why names are not enough: an example from my research

In 2024 I compared how two large scientific graphs, OpenAlex and OpenAIRE, sort the same research papers into categories. There were more than 100,000 papers that both of them contain.

One case shows the whole problem. OpenAIRE has the category *lasso (statistics)*. OpenAlex has *lasso (programming language)*. By name, these are clearly two different things. But when we read the papers, the ones in the second category were about statistics too. The label was wrong.

We found it because we didn't only compare the names. We also looked at which papers the two categories share. The picture above shows the same check on a small invented example. It also shows the opposite case: both sources say *python*, and not a single paper is the same.

**A knowledge graph would not have solved this for us.** Both sources *are* knowledge graphs. A graph gives you a good place to write down what things mean. Somebody still has to find out if it's true. The details are in [the paper](/publications/assessing-skg-overlap/).

## What a graph costs you

- Your team learns RDF, SPARQL and how to model meaning.
- You run one more system, with its own backups and its own problems.
- You need rules, because a graph accepts almost everything. [SHACL](/blog/shacl-validation-python-rdf-data/) can check them.
- Somebody has to own the vocabulary and decide when two words mean the same.

The last point is not a technical one, and I'd settle it first.

## You can have both

You don't have to choose for the whole system. A sensible way is to keep orders, users and prices in PostgreSQL, and to build a small graph only for the meaning: which categories match, which names belong to the same thing, who said so.

Make one of them the boss. If you can change the same fact in both places, they will soon disagree. The simplest rule is that the graph is built from the tables and can be deleted and built again at any time.

## "Graph database" and "knowledge graph" are not the same

A graph **database**, such as Neo4j, is a way to store data as points and lines. It is good at following long chains of connections. A **knowledge graph** is about shared meaning: things have global names, and the relationships are defined so that others understand them. You can build one in a graph database, in an RDF store, or partly in PostgreSQL.

If your question is "who is connected to whom over five steps?", look at graph databases. If it is "do we mean the same thing?", look at knowledge graphs.

## Test it in a week

Take one real question that is painful today. Answer it once with tables and once with a small graph, using the same data. Then compare how long it took, who in your team could change it, and what happens when a new source arrives.

The scorecard below has ten questions to answer with your team before that. It tells you where to start, and the discussion is worth more than the result.

If your sources don't agree with each other, [give me one example of two words that should mean the same](/contact/#project-request). It's my favourite kind of problem.
