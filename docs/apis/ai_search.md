# AI search API

> What Chinese AI assistants answer to a question — Doubao, DeepSeek, Kimi, Yuanbao, Qwen and Baidu AI — with the web pages they cite: for brand visibility in AI answers (GEO).

Canonical page: https://okdata.online/apis/ai_search/

8 endpoints, $0.028 to $0.06 per call. Region: Mainland China. No AI search login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Doubao answer](https://okdata.online/apis/ai_search/doubao/answers/get/) | `ai_search.doubao.answers.get` | Serp | $0.028 per call |
| [DeepSeek answer](https://okdata.online/apis/ai_search/deepseek/answers/get/) | `ai_search.deepseek.answers.get` | Serp | $0.035 per call |
| [Kimi answer](https://okdata.online/apis/ai_search/kimi/answers/get/) | `ai_search.kimi.answers.get` | Serp | $0.028 per call |
| [Yuanbao answer](https://okdata.online/apis/ai_search/yuanbao/answers/get/) | `ai_search.yuanbao.answers.get` | Serp | $0.028 per call |
| [Qwen answer](https://okdata.online/apis/ai_search/qwen/answers/get/) | `ai_search.qwen.answers.get` | Serp | $0.028 per call |
| [Qwen product recommendations](https://okdata.online/apis/ai_search/qwen/products/list/) | `ai_search.qwen.products.list` | Product[] | $0.06 per call |
| [Doubao product recommendations](https://okdata.online/apis/ai_search/doubao/products/list/) | `ai_search.doubao.products.list` | Product[] | $0.06 per call |
| [Baidu AI answer](https://okdata.online/apis/ai_search/baidu/answers/get/) | `ai_search.baidu.answers.get` | Serp | $0.028 per call |

## Good for

- AI search visibility: `ai_search.doubao.answers.get`, `ai_search.deepseek.answers.get`, `ai_search.kimi.answers.get`, `ai_search.yuanbao.answers.get`, `ai_search.qwen.answers.get`, `ai_search.qwen.products.list`, `ai_search.doubao.products.list`, `ai_search.baidu.answers.get`
- Product research: `ai_search.qwen.products.list`, `ai_search.doubao.products.list`
- Competitor monitoring: `ai_search.qwen.products.list`, `ai_search.doubao.products.list`
