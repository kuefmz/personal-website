// What the home page lists under "What I use". Each one is in the public CV, in the code of a
// public repository (github.com/kuefmz) or in the technologies of a project on this site.
export const technologies = [
  { group: "Languages", items: ["Python", "SQL", "TypeScript", "JavaScript", "SPARQL", "Erlang", "HTML", "CSS"] },
  { group: "AI and machine learning", items: ["scikit-learn", "PyTorch", "Transformers", "Sentence-BERT", "CLIP", "LlamaIndex", "LLaMA 2", "SOMEF"] },
  { group: "Data", items: ["PostgreSQL", "MongoDB", "SQLite", "pandas", "NumPy", "dbt", "Looker", "Excel", "Microsoft Access", "Beautiful Soup", "Playwright", "Matplotlib", "Plotly"] },
  { group: "Knowledge graphs", items: ["RDF", "OWL", "SHACL", "RDFLib", "Apache Jena Fuseki", "DBpedia Archivo"] },
  { group: "Cloud and operations", items: ["Google Cloud", "AWS", "Azure", "Docker", "Jenkins", "GitHub Actions", "Cloudflare", "Caddy", "Git", "Poetry", "pytest"] },
  { group: "Web", items: ["Astro", "React", "Next.js", "FastAPI", "Vite", "Drupal", "Jekyll", "SearXNG", "GitHub Pages", "Google Apps Script", "Google Analytics", "Google Tag Manager", "Search Console"] },
];

// Project pages also list methods and topics. Those are not something to build with.
export const notTools = new Set([
  "SEO", "Responsive Design", "Knowledge Graphs", "Machine Learning", "LLMs", "OCR", "Web Scraping", "JSONL", "DNS", "GitHub",
]);
