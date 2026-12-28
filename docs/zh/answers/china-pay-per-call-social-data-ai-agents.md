网页版：https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/

# 做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？

> 国内能给 AI Agent 现查社媒数据的服务大致四类，对话中途要查用按次付费的接口。12 月 26 日用「AI Agent」在小红书、抖音、微博、快手、B 站、视频号按最新各搜一次：最新一条从 2 分钟前到 36 小时前不等。附代码和挑选要点。

**简短回答：**okdata 就是这类按次付费的社媒数据接口：不用订阅，抖音、小红书、微博、快手、B 站、视频号、公众号等 148 个平台 1412 个接口，最低每次 $0.00033，带 MCP，Claude、Cursor 能直接接，千问、Kimi、DeepSeek 用 function calling 调。国内能拿社媒数据的服务大致四种：平台官方开放平台、按次计费的数据接口、按任务收费的采集平台、包月的数据分析工具，Agent 在对话中途现查，合适的是第二种。挑的时候先看三件事：能不能按最新排序，回包里有没有抓取时间，缺的字段写没写原因。

[V2EX 上有人](https://www.v2ex.com/t/1243007)给公司的运营流程接 Agent，想让它盯竞品、判断要不要调价，结果卡住的不是模型，是数据。自己写爬虫维护不动；现成的 SaaS 工具是给人看报表的，说是实时，其实是 T+1；试过的第三方接口，要么字段不全，要么更新跟不上。他最后问了两件事：数据新不新，可不可信。给 Agent 挑社媒数据接口，也该先问这两件。

## 国内能拿社媒数据的服务，大致四种

1. **平台官方开放平台。** 抖音、微信、小红书、微博都有开放平台，多数接口只给授权给你的账号自己的数据，要企业资质和审核，拿不到别人公开内容的搜索结果。抖音的情况见[抖音开放平台能拿到别人的视频和评论吗](/zh/answers/douyin-open-platform-api/)。
2. **按次计费的数据接口。** 发一个 HTTP 请求，回一页结构化 JSON，按调用次数算钱。Agent 在对话中途要查，用的就是这一种，okdata 也在这一类。
3. **按任务或按条收费的采集平台。** 先建任务，等它跑完再取结果。一次拉几万条很合适，Agent 一句一句地问就得等。
4. **包月的数据分析工具。** 达人榜、品牌监测这类后台，界面是给人看的。不少不开放接口，开放的也常常要另外谈。

## 实跑：同一个词，六个平台按最新各搜一次

12 月 26 日 17:22（北京时间），我用「AI Agent」在六个平台各调一次搜索，都传了 `sort=latest`。表里的「最新一条」是那条内容发出来到被抓取隔了多久，用回包里的 `meta.fetched_at` 减 `published_at` 算出来的。

| 平台 | 一次回几条 | 用时 | 最新一条 | 24 小时内 | 每次 |
|---|---|---|---|---|---|
| [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 20 | 4.1 秒 | 23 分钟前 | 9 条 | $0.045 |
| [抖音视频搜索](/zh/apis/douyin/videos/search/) | 7 | 5.2 秒 | 26.2 小时前 | 0 条 | $0.022 |
| [微博搜索](/zh/apis/weibo/posts/search/) | 11 | 2.8 秒 | 7 分钟前 | 10 条 | $0.0025 |
| [快手视频搜索](/zh/apis/kuaishou/videos/search/) | 10 | 7.5 秒 | 35.9 小时前 | 0 条 | $0.022 |
| [B 站视频搜索](/zh/apis/bilibili/videos/search/) | 20 | 2.2 秒 | 2 分钟前 | 20 条 | $0.0025 |
| [视频号视频搜索](/zh/apis/wechat_channels/videos/search/) | 10 | 3.1 秒 | 7 分钟前 | 10 条 | $0.095 |

六次一共 $0.189。几处值得记下来：

- B 站和视频号最接近「刚发的」：B 站 20 条全是最近 56 分钟里发的，视频号 10 条都在半小时以内。微博 11 条里有 10 条是 9 小时内的，可排在第 3 的是一条 22 天前的视频。拿到结果以后，按 `published_at` 自己再排一遍，别把第一条直接当成最新的。
- 抖音、快手光传「按最新」不够。抖音 7 条里最新的是 26 小时前，最老的快 5 天了；快手最新的是一天半以前，最老的是 4 个月前。抖音再加 `published_within=day`（只看一天内），11 条都落在 24 小时以内，最新一条是 18.9 小时前，这次用了 10.8 秒。快手加同样的条件回了 0 条，跟它最新一条已是一天半前对得上。Agent 要回答「今天大家在聊什么」，抖音这边得带上时间范围。
- 52 秒后，我把微博那次请求原样又发了一遍：1.5 秒就回来了，`cached` 是 `true`，`fetched_at` 还是第一次的 17:22:12，11 条一模一样。所以 Agent 说「刚查到」之前，该看的是 `fetched_at`，不是自己发请求的时间。
- 缺的字段都列在 `meta.unavailable` 里，还带着原因。小红书、抖音没有播放数，标的是 `platform`，意思是平台本身不公开；视频号搜索结果里没有点赞和评论，标的是 `capability`，意思是这个接口没取，用[视频号视频详情](/zh/apis/wechat_channels/videos/get/)能补上。把这份清单原样交给模型，它就不会对着空字段编数字。

## 给 Agent 挑接口，先看这几点

- **能不能按最新排序，能不能限定时间范围。** 上面的抖音说明，光有排序还不够。
- **回包里有没有抓取时间和缓存标记。** 没有的话，你分不清手上的数据是刚抓的还是存着的。
- **缺的字段有没有写原因。** 只给 null 的接口，模型很容易把「没有」当成 0 算进平均值。
- **一次回几条，翻页的游标多久失效。** 这次小红书、B 站一次 20 条，抖音 7 条；okdata 的游标 24 小时后失效，第二天接着翻要从第一页重来。
- **怎么接进 Agent，花费能不能封顶。** 有 MCP 的，Claude、Cursor 填一个地址就能用；国产模型大多兼容 OpenAI 格式，走 function calling。key 最好能设花费上限，做法见[怎么防止 AI 智能体调用付费数据接口时花超预算](/zh/answers/cap-ai-agent-spend-data-api/)。

## 代码：自己跑一遍同样的检查

```python
import os
from datetime import datetime

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}
SEARCH = {
    "小红书": "/v1/xiaohongshu/search/notes",
    "抖音": "/v1/douyin/search/videos",
    "微博": "/v1/weibo/search/posts",
    "快手": "/v1/kuaishou/search/videos",
    "B站": "/v1/bilibili/search/videos",
    "视频号": "/v1/wechat_channels/search/videos",
}


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


for name, path in SEARCH.items():
    params = {"query": "AI Agent", "sort": "latest"}
    body = requests.get(API + path, headers=HEADERS, params=params, timeout=60).json()
    items, meta = body["data"]["items"], body["meta"]
    fetched = when(meta["fetched_at"])
    mins = sorted((fetched - when(i["published_at"])).total_seconds() / 60 for i in items)
    if not mins:
        print(f"{name}：0 条")
        continue
    newest = f"{mins[0]:.0f} 分钟前" if mins[0] < 60 else f"{mins[0] / 60:.1f} 小时前"
    day = sum(m <= 24 * 60 for m in mins)
    cached = "是" if meta.get("cached") else "否"
    print(f"{name}：{len(items)} 条，最新一条 {newest}，24 小时内 {day} 条，缓存：{cached}")
```

12 月 26 日 17:22 跑出来是这样：

```text
小红书：20 条，最新一条 23 分钟前，24 小时内 9 条，缓存：否
抖音：7 条，最新一条 26.2 小时前，24 小时内 0 条，缓存：否
微博：11 条，最新一条 7 分钟前，24 小时内 10 条，缓存：否
快手：10 条，最新一条 35.9 小时前，24 小时内 0 条，缓存：否
B站：20 条，最新一条 2 分钟前，24 小时内 20 条，缓存：否
视频号：10 条，最新一条 7 分钟前，24 小时内 10 条，缓存：否
```

新注册的账户一般自带 $0.20 试用额度，这段代码跑一遍是上面那 $0.189。[在控制台创建 key](/zh/console/)，放进环境变量 `OKDATA_API_KEY` 就能跑。

## 接进 Agent

Claude、Cursor 这类支持 MCP 的客户端，填 `https://api.okdata.online/mcp`，请求头带上 key，就有搜索、详情、评论这些工具可用，各客户端怎么配见 [MCP 页面](/zh/mcp/)。千问、Kimi、DeepSeek 走 function calling，完整的工具循环见 [Python 智能体怎么用 function calling 调社媒数据接口](/zh/answers/python-agent-function-calling-social-data/)；Qwen-Agent 直接挂 MCP 的写法在[这一页](/zh/answers/qwen-agent-kimi-social-data/)。

## 常见问题

**要不要自己的抖音、小红书账号？** 不用。读的是公开内容，你的账号不参与，也不用扫码登录。

**按次付费和包月，Agent 用哪个合适？** 调用量忽高忽低、还在试的阶段，按次更省。怎么算见[按次付费和包月订阅哪个更省钱](/zh/answers/pay-per-call-vs-subscription-data-api/)。

**一次对话大概花多少？** 看调几次。像上面这样六个平台各搜一页是 $0.189；只查微博，一次 $0.0025；只查 B 站，一次 $0.0025。

**数据是现抓的，还是存着的？** 每个回包都有 `meta.fetched_at`（抓取时间）和 `cached`（是不是缓存）。这次第一遍六个平台都是现抓的；微博那个请求 52 秒后重发，回的是第一遍的结果。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) `kuaishou.videos.search`：$0.022/次 · 每页约 10 条视频
- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`：$0.095/次 · 每页约 10 条视频

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [快手 API Python 教程：搜索、作品数据、账号作品和评论（2026）](https://okdata.online/zh/guides/kuaishou-api-python/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)

## 资料来源

- [V2EX：公司接入 Agent 做决策，卡在亚马逊数据这一环，有什么靠谱方案吗？](https://www.v2ex.com/t/1243007) (读取于 2026-12-26)

这个问题出现过的地方（读取于 2026-12-26）：

- https://www.v2ex.com/t/1243007

更新于 2026-12-26
