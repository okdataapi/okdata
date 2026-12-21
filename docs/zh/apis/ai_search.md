# AI 搜索 API

> 豆包、DeepSeek、Kimi、元宝、千问和百度 AI 的回答及引用网页，看品牌在 AI 回答里的露出（GEO）。

网页版：https://okdata.online/zh/apis/ai_search/

8 个接口，每次 $0.028 到 $0.06。地区：中国大陆。不需要AI 搜索账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [豆包回答](https://okdata.online/zh/apis/ai_search/doubao/answers/get/) | `ai_search.doubao.answers.get` | Serp | $0.028/次 |
| [DeepSeek 回答](https://okdata.online/zh/apis/ai_search/deepseek/answers/get/) | `ai_search.deepseek.answers.get` | Serp | $0.035/次 |
| [Kimi 回答](https://okdata.online/zh/apis/ai_search/kimi/answers/get/) | `ai_search.kimi.answers.get` | Serp | $0.028/次 |
| [元宝回答](https://okdata.online/zh/apis/ai_search/yuanbao/answers/get/) | `ai_search.yuanbao.answers.get` | Serp | $0.028/次 |
| [千问回答](https://okdata.online/zh/apis/ai_search/qwen/answers/get/) | `ai_search.qwen.answers.get` | Serp | $0.028/次 |
| [千问推荐商品](https://okdata.online/zh/apis/ai_search/qwen/products/list/) | `ai_search.qwen.products.list` | Product[] | $0.06/次 |
| [豆包推荐商品](https://okdata.online/zh/apis/ai_search/doubao/products/list/) | `ai_search.doubao.products.list` | Product[] | $0.06/次 |
| [百度 AI 回答](https://okdata.online/zh/apis/ai_search/baidu/answers/get/) | `ai_search.baidu.answers.get` | Serp | $0.028/次 |

## 适合做什么

- AI 搜索露出: `ai_search.doubao.answers.get`, `ai_search.deepseek.answers.get`, `ai_search.kimi.answers.get`, `ai_search.yuanbao.answers.get`, `ai_search.qwen.answers.get`, `ai_search.qwen.products.list`, `ai_search.doubao.products.list`, `ai_search.baidu.answers.get`
- 选品定价: `ai_search.qwen.products.list`, `ai_search.doubao.products.list`
- 竞品监控: `ai_search.qwen.products.list`, `ai_search.doubao.products.list`
