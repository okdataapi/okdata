# arXiv API

> The open preprint server for research papers: paper search, paper details with the abstract, authors and categories, and the newest papers in a subject category.

Canonical page: https://okdata.online/apis/arxiv/

3 endpoints, $0.0025 to $0.045 per call. Region: Global. No arXiv login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [arXiv paper search](https://okdata.online/apis/arxiv/papers/search/) | `arxiv.search.papers` | Post[] | $0.045 per call · about 20 posts per page |
| [arXiv paper details](https://okdata.online/apis/arxiv/papers/get/) | `arxiv.get.paper` | Post | $0.0025 per call |
| [arXiv new papers in a category](https://okdata.online/apis/arxiv/categories/papers/list/) | `arxiv.list.category_papers` | Post[] | $0.045 per call · about 20 posts per page |

## Good for

- Content research: `arxiv.search.papers`, `arxiv.get.paper`, `arxiv.list.category_papers`
- Trend research: `arxiv.search.papers`, `arxiv.list.category_papers`
