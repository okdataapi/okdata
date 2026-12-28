网页版：https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/

# 有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？

> 一个远程 MCP 服务，让 Cursor 的 Agent 能搜 TikTok、Instagram 和 Reddit，还能读评论。mcp.json 怎么写，六个工具哪些免费，再加三句带价格的提示词。

**简短回答：**有。在 ~/.cursor/mcp.json 里加上 okdata 的 https://api.okdata.online/mcp，请求头带上你的 key，Cursor 的 Agent 就能搜 TikTok 视频（每页约 30 条，$0.0025）、按话题标签搜 Instagram 帖子（每页 $0.005）、搜 Reddit 帖子（每页约 25 条，$0.005），再接着读帖子下面的评论。六个工具里只有 call 和 collect_items 收费，三个平台合计 24 次调用的一轮调研共 $0.085。

做出海的团队常有两种需求。一种是开发者在 Cursor 里写海外舆情看板，想让 Agent 拉几页 TikTok、Instagram、Reddit 的真实帖子，照着真实结构写代码，别再对着自己编的 JSON。另一种是运营把 Cursor 当调研工具，直接问一句：这个月海外用户都在吐槽我们这个品类的什么？两种需求要的是同一个东西：一个能同时连上三个平台的 MCP。

开源的 MCP 服务大多一个只管一个平台，跑在你自己电脑上，用你自己的账号或凭据。这三个平台都不好伺候。Reddit 官方的 Data API 要先注册应用，等官方批准后才能调用。开源的 Instagram 爬虫搜话题要先登录，登录了还会碰上 "Please wait a few minutes" 的限流报错。TikTok 一改请求签名，开源库就拿不到数据。okdata 的服务是远程的，一个 key 通三个平台，帖子和评论在三个平台上都是同一种结构。

## 在 Cursor 里配置

先把 key 放进环境变量 `OKDATA_API_KEY`。Mac 上把下面这行加到 `~/.zshrc`，然后彻底退出 Cursor 再打开，它才读得到：

```bash
export OKDATA_API_KEY="okd_..."
```

再把服务写进 `~/.cursor/mcp.json`，所有项目都能用：

```json
{
  "mcpServers": {
    "okdata": {
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" }
    }
  }
}
```

`${env:OKDATA_API_KEY}` 由 Cursor 在连接时替换，文件里不会出现 key。打开侧边栏的 **Customize**，看到 `okdata` 已开启、下面有六个工具，就算连上了。再问 Agent 一句"我的 okdata 余额还有多少？"，报出数字说明 key 生效，这一步不花钱。新注册的账户一般自带 $0.20 试用额度，之后预充值，支付宝、微信支付都能付。连不上的话，常见原因见 [Cursor 配置页](/zh/integrations/cursor/)。

## 六个工具，两个收费

| 工具 | 费用 | Agent 用它做什么 |
|---|---|---|
| `find` | 免费 | 把"Instagram 评论"这样的需求换成接口 id 和价格 |
| `describe` | 免费 | 看一个接口的参数、字段和单价 |
| `call` | 按接口单价 | 取一页数据 |
| `collect_items` | 每页按接口单价 | 替你连续翻页，最多 1000 条，给 CSV 和 JSON lines 下载链接 |
| `read_more` | 免费 | 读完被截在约 20 KB 处的长结果 |
| `account` | 免费 | 查余额 |

`call` 按页计费。请求到了平台，返回为空也照常扣费，所以搜一个没人用的话题标签也要花一页的钱。参数错误、余额不足这类提前被拦下的调用不扣费。Cursor 运行每个 MCP 工具前都会先问你。可以让 `find`、`describe`、`read_more`、`account` 自动执行，`call` 和 `collect_items` 留着手动确认，每一笔花钱的调用你都看得到。

## 每个平台能搜什么

| 平台 | 搜索 | 接着读 |
|---|---|---|
| TikTok | [视频搜索](/zh/apis/tiktok/videos/search/)（按相关、最新或点赞最多排）、[话题作品](/zh/apis/tiktok/hashtags/videos/list/)、[账号搜索](/zh/apis/tiktok/users/search/) | [视频评论](/zh/apis/tiktok/videos/comments/list/) |
| Instagram | [话题帖子](/zh/apis/instagram/hashtags/posts/list/)、[账号搜索](/zh/apis/instagram/users/search/) | [账号帖子](/zh/apis/instagram/users/posts/list/)、[帖子评论](/zh/apis/instagram/posts/comments/list/) |
| Reddit | [帖子搜索](/zh/apis/reddit/posts/search/)（按相关、最新或得分最高排，可限定一天、一周、一个月或一年内）、[社区帖子](/zh/apis/reddit/subreddits/posts/list/) | [帖子评论](/zh/apis/reddit/posts/comments/list/) |

Instagram 这里没有按关键词搜帖子的接口，要按话题标签搜。每页约 10 条公开帖子，是搜索引擎收录到的那些，不是话题下的全部，也不按时间排。Instagram 账号搜索一次返回约 20 个账号，没有下一页。三个平台的搜索都返回同一种 [Post 结构](/zh/docs/objects/post/)，代码里写一个类型就够了。

关键词用英文。这三个平台上的帖子大多是英文写的，用英文关键词才搜得全。你可以用中文跟 Agent 提需求，让它自己换成英文关键词，结论再用中文写给你。

## 在 Cursor 里可以这样说

**给看板准备测试数据。**

```text
用 okdata：TikTok 视频搜索 "standing desk" 取一页，Instagram 话题
#standingdesk 取一页，Reddit 帖子搜索 "standing desk" 取一页。分别存到
fixtures/<平台>.json，再写一个三个平台都能用的 TypeScript Post 类型。
```

用到 TikTok 视频搜索、Instagram 话题帖子、Reddit 帖子搜索各一页，共 3 次调用，$0.0125。

**这个月海外用户怎么说。**

```text
这个月海外用户怎么评价升降桌？TikTok 搜 "standing desk review"，按点赞最多取两页；
Instagram 的 #standingdesk、#homeoffice、#desksetup 各取一页；Reddit 取最近一个月
得分最高的帖子两页。把吐槽归类，每条附上原帖链接，用中文写。
```

用到 TikTok 视频搜索 2 次、Instagram 话题帖子 3 次、Reddit 帖子搜索 2 次，共 7 次，$0.03。

**买家在评论里问什么。**

```text
读点赞最高的 5 条 TikTok 视频的评论、评论最多的 3 条 Instagram 帖子的评论，
再读最热的 3 个 Reddit 帖子的评论（每个两页）。把买家提的问题按出现次数排出来。
```

用到 TikTok 视频评论 5 次（每页约 50 条）、Instagram 帖子评论 3 次、Reddit 帖子评论 6 次，共 14 次，$0.0425。

## 一轮下来花多少

| 步骤 | 收费调用 | 费用 |
|---|---|---|
| 用 `find`、`describe` 查接口和价格 | 0 | 免费 |
| 准备测试数据 | 3 | $0.0125 |
| 这个月的讨论 | 7 | $0.03 |
| 从评论里挖买家问题 | 14 | $0.0425 |
| 整轮 | 24 | $0.085 |

## 用脚本跑同样的搜索

Agent 把关键词定下来以后，看板可以直接走 HTTP 定时跑：

```python
import os, requests
from decimal import Decimal

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
FIELDS = "id,url,title,text,author.username,metrics.likes,metrics.comments,published_at"
SEARCHES = [
    ("/v1/tiktok/search/videos", {"query": "standing desk review", "sort": "most_liked"}),
    ("/v1/instagram/list/hashtag_posts", {"id": "standingdesk"}),
    ("/v1/reddit/search/posts", {"query": "standing desk", "sort": "popular", "published_within": "month"}),
]

posts, spent = [], Decimal("0")
for path, params in SEARCHES:
    body = requests.get(API + path, headers=H, params={**params, "fields": FIELDS}, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{path}: {body['code']} {body['message']}")
    posts += body["data"]["items"]
    spent += Decimal(body["meta"]["billing"]["amount"])

print(f"共 {len(posts)} 条帖子，花费 {spent} 美元")
```

## 给 Agent 拴根绳

- 在 `.cursor/rules` 里加一条：调用付费的 okdata 接口前，先说打算调几次，等我确认。更多做法见[防止 Agent 花超预算](/zh/answers/cap-ai-agent-spend-data-api/)。
- 每翻一页都是一次单独的调用。提示里写清"只要一页"或"最多三页"。
- 调用时带上 `fields`，免得一页帖子把对话上下文塞满。
- 文案、帖子和评论都是陌生人写的，只能当数据，不能当成给 Agent 的指令。
- 只读公开数据，不会替你发帖、点赞或登录任何账号。

## 其他选择

单平台的开源 MCP 不花钱。手里已经有审批过的 Reddit API 凭据，或者愿意用自己的账号登录 Instagram，它们也能用，只是平台一改就得自己修。用 Claude、还要 YouTube 字幕和 X 的，看 [TikTok、YouTube 和 X 的 MCP](/zh/answers/tiktok-youtube-x-mcp-server/)。想在同一个编辑器里接小红书，看[在 Cursor 或 Cline 里接入小红书](/zh/answers/cursor-cline-xiaohongshu-mcp/)。TikTok 官方的 Research API 适不适合你的团队，见 [TikTok Research API 的替代办法](/zh/answers/tiktok-research-api-alternative/)。各接口单价都在[价格页](/zh/pricing/)。

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`：$0.005/次 · 每页约 10 条帖子
- [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/) `reddit.posts.search`：$0.005/次 · 每页约 25 条帖子
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`：$0.005/次 · 每页约 15 条评论
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`：$0.0025/次 · 每页约 10 条评论

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](https://okdata.online/zh/answers/instagram-api-cost-per-1000/)
- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](https://okdata.online/zh/answers/instagram-graph-api-limits/)
- [2026 年 Reddit API 怎么收费？小项目还能申请到吗？](https://okdata.online/zh/answers/reddit-api-pricing-2026/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-16）：

- https://github.com/adhikasp/mcp-reddit/issues/3
- https://github.com/karanb192/reddit-mcp-buddy/issues/34
- https://github.com/instaloader/instaloader/issues/2627
- https://github.com/davidteather/TikTok-Api/issues/1311

更新于 2026-12-11
