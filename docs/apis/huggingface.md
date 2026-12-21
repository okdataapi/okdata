# Hugging Face API

> The hub of open AI models: model, dataset and Spaces search with downloads and likes, model and dataset details, and the papers on Daily Papers.

Canonical page: https://okdata.online/apis/huggingface/

6 endpoints, $0.0025 to $0.06 per call. Region: Global. No Hugging Face login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Hugging Face model search](https://okdata.online/apis/huggingface/models/search/) | `huggingface.search.models` | Post[] | $0.016 per call · about 20 posts per page |
| [Hugging Face model details](https://okdata.online/apis/huggingface/models/get/) | `huggingface.get.model` | Post | $0.0025 per call |
| [Hugging Face dataset search](https://okdata.online/apis/huggingface/datasets/search/) | `huggingface.search.datasets` | Post[] | $0.016 per call · about 20 posts per page |
| [Hugging Face dataset details](https://okdata.online/apis/huggingface/datasets/get/) | `huggingface.get.dataset` | Post | $0.0025 per call |
| [Hugging Face Spaces search](https://okdata.online/apis/huggingface/spaces/search/) | `huggingface.search.spaces` | Post[] | $0.016 per call · about 20 posts per page |
| [Hugging Face Daily Papers](https://okdata.online/apis/huggingface/papers/daily/list/) | `huggingface.list.daily_papers` | Post[] | $0.06 per call · about 20 posts per page |

## Good for

- Trend research: `huggingface.search.models`, `huggingface.get.model`, `huggingface.search.datasets`, `huggingface.search.spaces`, `huggingface.list.daily_papers`
- Competitor monitoring: `huggingface.search.models`, `huggingface.get.model`, `huggingface.search.spaces`
- Content research: `huggingface.search.datasets`, `huggingface.get.dataset`, `huggingface.list.daily_papers`
