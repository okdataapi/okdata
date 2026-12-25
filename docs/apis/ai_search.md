# AI search API

> What AI assistants answer to a question — in China Doubao, DeepSeek, Kimi, Yuanbao, Qwen and Baidu AI; abroad ChatGPT, Gemini, Perplexity, Microsoft Copilot and Google's AI Mode and AI Overviews — with the web pages they cite: for brand visibility in AI answers (GEO).

Canonical page: https://okdata.online/apis/ai_search/

14 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No AI search login or cookies needed.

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
| [ChatGPT answer](https://okdata.online/apis/ai_search/chatgpt/answers/get/) | `ai_search.get.chatgpt_answer` | Serp | $0.0025 per call |
| [Gemini answer](https://okdata.online/apis/ai_search/gemini/answers/get/) | `ai_search.get.gemini_answer` | Serp | $0.0025 per call |
| [Perplexity answer](https://okdata.online/apis/ai_search/perplexity/answers/get/) | `ai_search.get.perplexity_answer` | Serp | $0.0025 per call |
| [Microsoft Copilot answer](https://okdata.online/apis/ai_search/copilot/answers/get/) | `ai_search.get.copilot_answer` | Serp | $0.0025 per call |
| [Google AI Mode answer](https://okdata.online/apis/ai_search/google_ai_mode/answers/get/) | `ai_search.get.google_ai_mode_answer` | Serp | $0.0025 per call |
| [Google AI Overview for a search](https://okdata.online/apis/ai_search/google_ai_overview/answers/get/) | `ai_search.get.google_ai_overview` | Serp | $0.0025 per call |

## Good for

- AI search visibility: `ai_search.doubao.answers.get`, `ai_search.deepseek.answers.get`, `ai_search.kimi.answers.get`, `ai_search.yuanbao.answers.get`, `ai_search.qwen.answers.get`, `ai_search.qwen.products.list`, `ai_search.doubao.products.list`, `ai_search.baidu.answers.get`, `ai_search.get.chatgpt_answer`, `ai_search.get.gemini_answer`, `ai_search.get.perplexity_answer`, `ai_search.get.copilot_answer`, `ai_search.get.google_ai_mode_answer`, `ai_search.get.google_ai_overview`
- Product research: `ai_search.qwen.products.list`, `ai_search.doubao.products.list`
- Competitor monitoring: `ai_search.qwen.products.list`, `ai_search.doubao.products.list`
