# Lexical and semantic retrieval

**SCS 3546 ? Deep Learning ? Jessie Cortes**

The coursework compared TF-IDF, GloVe embeddings, and BERT on topic-based retrieval. It also inspected how text cleaning affected the TF-IDF ranking. The three approaches ask different questions: exact lexical overlap, similarity between learned word vectors, and context-dependent similarity.

[Baseline notebook](Baseline.ipynb) recreates the lexical part on newly written documents and queries. It prints rankings for a query with literal term overlap and for a related query with none. The corpus and checks are portfolio examples, so their outputs do not measure the historical GloVe or BERT experiments. A future comparison needs a shared judged query set and a ranking metric such as mean reciprocal rank.
