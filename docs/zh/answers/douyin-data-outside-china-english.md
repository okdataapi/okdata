网页版：https://okdata.online/zh/answers/douyin-data-outside-china-english/

# 海外公司怎么拿到抖音数据，还要英文的？

> 给海外客户做抖音调研和达人筛选：搜视频、读评论、看热搜、查星图达人画像，客户在哪个国家都能直接调用。字段名是英文，内容是中文原文，翻译交给模型。

**简短回答：**让客户的系统直接调接口，不用抖音账号：okdata 在任何国家都能返回抖音公开视频、评论、热搜榜和星图达人数据。JSON 字段名是英文，文案和评论保留中文原文，交给模型翻成英文。按关键词搜一页 $0.022，约 7 条视频；一套 78 次调用的周度扫描共 $0.5445。

做出海服务的团队常接到这样的单子：一个英国护肤品牌想每周知道国内消费者在抖音上怎么聊防晒，再要一份能谈合作的达人名单，报告必须是英文。你自己天天刷抖音，这不难。难的是客户想要能反复跑、能交付的数据，最好让他们放在欧洲服务器上的调研智能体自己去取。

okdata 做的就是中间这一步。客户发请求，我们读取抖音公开数据，返回 JSON，调用方在哪个国家都行，也不需要抖音账号。字段名是英文，文案、评论和达人昵称保留中文，翻译和总结交给模型。

## 客户自己搭，为什么常卡住

- **TikTok 不是抖音。** 两个 App 完全分开，抖音只面向国内市场。Citizen Lab 2021 年从加拿大的网络测试，抖音里看到的仍然是国内内容。客户手上基于 TikTok 的工具和接口，拿不到抖音视频。
- **开源抓取工具过不了抖音的请求校验。** 一个常用的开源视频下载工具，从 2024 年 4 月起抖音下载就一直报「需要新的 Cookie」，美国、越南和国内的用户都报过，不少人的 Cookie 明明有效。到 2026 年 11 月，请求还没走到检查 Cookie 那一步就被 403 拒掉。国内用户一样报错，所以给客户挂个国内代理也解决不了。
- **官方开放平台管的是另一件事。** 它面向替授权账号办事的应用，不是用来读别人视频的，详见[抖音开放平台能拿到什么](/zh/answers/douyin-open-platform-api/)。

## 能取到什么

| 需求 | 接口 | 价格 |
|---|---|---|
| 按关键词找视频 | [视频搜索](/zh/apis/douyin/videos/search/) | 每页约 7 条，$0.022 |
| 客户甩来一个分享链接 | [视频详情](/zh/apis/douyin/videos/get/) | $0.0025 |
| 评论区在说什么 | [视频评论](/zh/apis/douyin/videos/comments/list/) | 每页约 20 条，$0.0025 |
| 国内此刻在搜什么 | [抖音热搜榜](/zh/apis/douyin/trends/list/) | 约 50 条，$0.0025 |
| 品牌号或达人的账号数据 | [账号信息](/zh/apis/douyin/users/get/) | $0.0025 |
| 按内容找达人 | [星图达人搜索](/zh/apis/douyin/xingtu/creators/search/) | 每页约 20 位，$0.005 |
| 达人的粉丝是谁 | [星图粉丝画像](/zh/apis/douyin/xingtu/creators/audience/get/) | $0.005 |

星图（巨量星图）是抖音官方的达人营销平台。达人搜索的每条结果带粉丝数、近 30 天互动率、播放中位数、内容类目，以及植入视频和定制视频的报价（元）。粉丝画像按性别、年龄、省份、城市等级、兴趣、手机品牌和消费能力分段，附星图最近一次统计的时间。只想让客户看一眼热搜，免费的[抖音热搜页](/zh/tools/hot-search/douyin/)打开就能看，不用写代码。

## 英文报告怎么出

所有接口返回同一套 JSON 结构，字段如 `text`、`author.name`、`metrics.likes`、`metrics.comments`、`published_at`、`followers`、`engagement_rate`。字段名和单位固定，都是英文，客户的工程师不懂中文也能写解析代码。字段里的值是抖音上的原样：文案、评论、话题、昵称、内容类目都是中文，星图报价是人民币，`currency` 为 `CNY`。

内容交给模型翻。提示词可以这样写：译成英文，每条引用旁边保留中文原句，品牌名和产品名不翻。先用 `fields` 只要需要的字段，筛完再翻，能省不少 token。

关键词要用中文。客户给的是英文需求，可以先让模型转成中文搜索词，比如搜「防晒霜」而不是 sunscreen。哪些词是国内用户真正会搜的，你比模型清楚，这份词表值得亲自定。

## 每周扫一次，花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 8 个中文关键词，按点赞排序，各翻 2 页 | 16 | $0.352 |
| 点赞最高的 20 条视频，各读 2 页评论 | 40 | $0.10 |
| 热搜榜，一周每天看一次 | 7 | $0.0175 |
| 星图达人搜索，5 个细分领域 | 5 | $0.025 |
| 入围的 10 位达人，各看一次粉丝画像 | 10 | $0.05 |
| 整个周度扫描 | 78 | $0.5445 |

价格以美元计，余额预充值。客户可以用海外银行卡自己充，你代充的话支付宝、微信支付也行；新 key 自带 $0.20 试用额度。请求到了抖音那一侧就计费，结果为空或失败也算；参数错误、余额不足这类在发出前就被拦下的请求不收费。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

videos, cursor = [], None
for _ in range(2):                                   # 一个关键词翻两页
    params = {"query": "防晒霜 测评", "sort": "most_liked",
              "fields": "id,url,text,author.name,metrics.likes,metrics.comments,published_at"}
    if cursor:
        params["cursor"] = cursor
    body = get("/v1/douyin/search/videos", **params)
    videos += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]

board = get("/v1/douyin/list/trends", fields="rank,name,heat")["data"]["items"]
print(len(videos), "条视频，", len(board), "条热搜；交给模型写英文总结，引用保留中文")
```

## 接到客户的 AI 工具里

客户用 Claude、Cursor 或别的 MCP 客户端的话，加一个服务地址 https://api.okdata.online/mcp，带上 key 就能用，然后直接用英文提问，比如：找出本周抖音上点赞最多的防晒视频，读前五条的评论，用英文总结并附中文原句。查接口和价格免费，每次真正调用和 HTTP 接口一样计费。各客户端的配置见 [MCP 页](/zh/mcp/)。

## 容易卡住的地方

- 搜索、详情和账号作品列表里 `metrics.views` 是 null，`meta.unavailable` 会说明原因。要播放量就用[抖音视频播放量](/zh/apis/douyin/videos/metrics/)逐条取，每条 $0.0025。
- 星图达人 ID 不是抖音账号 ID，要从星图达人搜索里拿。
- 没入驻星图的达人在星图里搜不到，改用[账号搜索](/zh/apis/douyin/users/search/)。
- 只返回公开数据，登录后才能看的内容和私信都拿不到。
- 数据在调用时实时读取，`meta.fetched_at` 记着读取时间，写进报告里客户会更放心。

## 其他路子

一次性的问题，你自己刷抖音、截图、翻译就够了。国内的会员制数据平台有现成的图表和达人榜，适合团队内部用，不过界面是中文、按月付费，也没法直接接进海外客户的系统。小红书的同类做法见[人在海外怎么读小红书](/zh/answers/xiaohongshu-data-for-agents-outside-china/)，达人筛选的更多做法见[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人
- [抖音星图达人粉丝画像](https://okdata.online/zh/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`：$0.005/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么通过 MCP 让 Claude 读取抖音数据？](https://okdata.online/zh/answers/claude-douyin-data-mcp/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-16）：

- https://github.com/yt-dlp/yt-dlp/issues/11825
- https://github.com/yt-dlp/yt-dlp/issues/16867
- https://github.com/yt-dlp/yt-dlp/issues/17981
- https://citizenlab.ca/2021/03/tiktok-and-douyin-explained/

更新于 2026-11-16
