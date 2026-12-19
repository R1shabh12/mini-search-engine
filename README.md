# Mini Search Engine

A small command-line search engine for local text and Markdown files. It ranks matching documents using TF-IDF and cosine similarity, with no network access or third-party packages.

## Try it

From the project folder, run:

```sh
python main.py "solar energy"
```

The included example collection produces:

```text
Indexed 5 documents
0.546  solar.txt
0.131  wind.txt
0.129  batteries.txt
```

Use `--folder path/to/notes` to index another folder, or `--limit 3` to limit the number of results.

## How it ranks

The program tokenizes each file and builds a word-count index. It gives less weight to words found in many documents, then compares each document's weighted word vector with the query. Ties are sorted by relative filename.

The index is rebuilt each run. Search uses exact token matches, not synonyms or meaning, and works on UTF-8 `.txt` and `.md` files. It does not crawl websites.

## Tests

```sh
python -m unittest discover -s tests
```
