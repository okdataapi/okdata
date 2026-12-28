网页版：https://okdata.online/zh/answers/ai-search-cant-find-douyin-xiaohongshu/

# 为什么 Perplexity、ChatGPT 联网搜索搜不到抖音和小红书的内容？

> 抖音、小红书的内容大多不进搜索引擎索引，AI 搜索自然也搜不到。给智能体接上两个平台自己的搜索：用哪个接口、多少钱、怎么写。

**简短回答：**抖音和小红书的内容大多留在 App 里，网页版有登录门槛、靠脚本渲染，搜索引擎收录得很少，建立在这些索引上的 AI 搜索也就很少引用它们。要把它们纳进来，就给智能体接上平台自己的搜索：okdata 的抖音视频搜索每次 $0.022，小红书笔记搜索每次 $0.045，每页都是约 7 条。

问 Perplexity 或 ChatGPT 联网搜索：今年夏天大家怎么评价某款防晒？回答里引用的是新闻、知乎和品牌官网。小红书上几千篇测评、抖音上的上脸实测，几乎一条都没有，可真正的讨论恰恰在那里。原因不复杂：两个平台的内容都留在 App 里，网页版先要登录，帖子靠脚本渲染，爬虫看到的东西很少，搜索引擎的索引自然很薄。AI 搜索大多从这些索引里取材，缺口就原样带进了答案。

## 给智能体接上平台自己的搜索

新闻、文章继续交给网页搜索，社媒这一块加两个工具：

- [抖音视频搜索](/zh/apis/douyin/videos/search/)：输入关键词，每页约 7 条视频，带点赞、评论、转发和作者，可按综合、最新或最多点赞排序。
- [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)：每页约 20 篇笔记，带正文、图片、点赞和收藏，可按综合、最新、最热排序，还能只看视频或图文。

接上 [MCP 服务](/zh/mcp/)后，智能体可以自己完成这一步。写代码的话，两边各搜一次，结果打上平台标签，方便模型区分来源：

```python
import os
import requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
FIELDS = "url,title,text,published_at,metrics.likes,metrics.comments,author.name"

def search(path, query, sort):
    body = requests.get(API + path, headers=H, timeout=60,
                        params={"query": query, "sort": sort, "fields": FIELDS}).json()
    if body["code"] != "ok":
        return []
    return body["data"]["items"]

query = "防晒霜 测评"
results = (
    [{"platform": "douyin", **p} for p in search("/v1/douyin/search/videos", query, "most_liked")]
    + [{"platform": "xiaohongshu", **p} for p in search("/v1/xiaohongshu/search/notes", query, "popular")]
)
print(len(results), "条社媒内容，可以和网页搜索结果放在一起")
```

## 一个调研问题要花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一个关键词，两个平台各搜一页 | 2 | $0.067 |
| 3 个关键词，每个各翻 2 页，两个平台 | 12 | $0.402 |
| 每周扫一遍 10 个关键词，两个平台 | 20 | $0.67 |

## 注意事项

- 用中文搜。绝大多数内容是中文写的，英文关键词只能搜到很小一部分。
- 抖音返回的文字是视频文案，不是视频里说的话。文案往往很短，判断热度看点赞和评论，想深挖就再拉评论。
- 小红书不公开浏览量，这个字段永远为空，收藏和点赞更有参考价值。
- 排序是平台自己的算法，会随时间变化。存结果时记下日期。
- 只能取公开内容。

## 什么时候换个做法

两个 App 里现在都有自带的 AI 搜索。手动问一个问题的话，直接在手机上的小红书或抖音里搜，不花钱，效果也不错。只想看图表、不想碰原始数据的团队，用国内的社媒数据分析平台更合适。智能体加平台搜索的价值在于：问题要反复问、要跨几个平台、或者要直接进报告。更多接口见[内容调研方案](/zh/solutions/content-research/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [能不能给 ChatGPT 接上抖音、小红书的数据？](https://okdata.online/zh/answers/chatgpt-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.ifanr.com/1594195
- https://www.woshipm.com/ai/6193727.html

更新于 2026-11-12
