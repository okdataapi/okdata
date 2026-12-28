网页版：https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/

# OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？

> 从 ClawHub 装好 okdata 的小红书、抖音、公众号 Skill，把 Key 放进 ~/.openclaw/.env，之后一句话就能让龙虾搜笔记、拉评论、看热搜，不用平台账号，也不用扫码。

**简短回答：**在 OpenClaw 里运行 `openclaw skills install @conn-ho/okdata-xiaohongshu`，抖音和公众号把名字换成 okdata-douyin、okdata-wechat-mp；再把 okdata 的 Key 以 OKDATA_API_KEY 写进 ~/.openclaw/.env，重启 Gateway。之后直接说「用 okdata 搜小红书露营装备，取一页最热笔记」：搜一页笔记 $0.045，约 20 篇；抖音热搜一次 $0.0025。一个小团队第一周 46 次调用，约 $1.406。

有位用户在 OpenClaw 的 GitHub 上提过一个需求：龙虾收到抖音、小红书链接，默认是开浏览器去读，他每次都得补一句「用 Skill 处理」。前提是手上得有一个靠得住的数据 Skill。okdata 在 ClawHub 上给小红书、抖音、公众号各发了一个，走接口取公开数据，不用平台账号和 Cookie，也不用扫码登录。装好以后，提问时点一下 Skill 的名字就行。

## 三步装好

### 1. 从 ClawHub 装 Skill

OpenClaw 官方文档给的命令是 `openclaw skills install @作者/名字`。okdata 的 Skill 都在作者 conn-ho 名下：

```bash
openclaw skills install @conn-ho/okdata-xiaohongshu
openclaw skills install @conn-ho/okdata-douyin
openclaw skills install @conn-ho/okdata-wechat-mp
openclaw skills install @conn-ho/okdata
```

最后一个是总入口，龙虾可以拿它在全部 148 个平台、1412 个接口里自己找；只用这三个平台的话可以不装。默认装进当前工作区的 `skills/` 目录，加 `--global` 会装到 `~/.openclaw/skills`，这台电脑上的智能体都能用。如果命令不认 `@conn-ho/` 这个前缀，去掉它，写成 `openclaw skills install okdata-xiaohongshu`。

抖音和公众号这两个在 ClawHub 上显示为「抖音数据助手 okdata」「公众号数据助手 okdata」，用中文搜「抖音」「公众号」，前几条就能看到。小红书那个用中文搜排得靠后，按名字直接装更快。装之前可以在 ClawHub 页面上看说明、版本和安全扫描结果。我们 11 月 18 日用 `clawhub inspect` 查过，本文提到的几个，扫描结论都是 clean。

### 2. 放 Key

在[控制台](/zh/console/)拿一个 Key，新注册的账户一般自带 $0.20 试用额度。把下面这行加进 `~/.openclaw/.env`，没有这个文件就新建：

```bash
OKDATA_API_KEY=okd_...
```

OpenClaw 启动时会读这个文件，已经设过的同名变量不会被它覆盖。改完运行一次 `openclaw gateway restart`。Key 不要写进工作区里的文件，也别直接贴进对话。给龙虾开了沙箱的，先确认沙箱里读得到这个变量，官方 Skills 文档写明：Skill 配置注入的密钥只进主机进程，不进沙箱。

### 3. 一句话验证

重启后开一个新会话，发这句：

```text
按 https://okdata.online/zh/agents.md 的步骤检查 okdata 接好了没有，Key 在环境变量 OKDATA_API_KEY 里。
不要发付费调用，告诉我余额和第一次调用大概多少钱。
```

[agents.md](/zh/agents.md) 是写给智能体的一份四步清单。龙虾照着做：确认能连上，读出余额，再告诉你是走 MCP 还是直接调 HTTP 接口。哪一步不成，它会停下来说是哪一步。别的智能体怎么用这句话，见[一句话接入](/zh/integrations/one-sentence/)。

## 装好以后，一句话要数据

提问时带上 Skill 名，或者说「用 okdata」。开头那条 GitHub 需求说的就是这事：不点名，龙虾有时会先去开浏览器。每个 Skill 也都要求它先报这次调哪些接口、最多花多少，再动手。

| 你说 | 它调的接口 | 花多少 |
|---|---|---|
| 「用 okdata-xiaohongshu 搜“露营 装备”，按最热取一页，列出点赞最高的 5 篇和链接」 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)，每页约 20 篇 | $0.045 |
| 「这篇笔记底下大家在说什么？<笔记链接>。用 okdata 读两页评论，归纳成五条」 | [小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)，每页约 10 条 | $0.12 |
| 「用 okdata-douyin 看今天抖音热搜前 20」 | [抖音热搜榜](/zh/apis/douyin/trends/list/)，一次约 50 条 | $0.0025 |
| 「用 okdata 搜抖音“露营 装备”，挑点赞最高的 3 条，各读一页评论」 | [抖音视频搜索](/zh/apis/douyin/videos/search/)，再调 3 次[抖音视频评论](/zh/apis/douyin/videos/comments/list/) | $0.0295 |
| 「用 okdata-wechat-mp 列出公众号 gh_xxxx 最新一页文章，挑两篇读全文」 | [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)，再调 2 次[文章详情](/zh/apis/wechat_mp/articles/get/) | $0.072 |

公众号要给原始 ID（gh_ 开头）或者微信号。只知道名字的，让它先用[公众号实时查找](/zh/apis/wechat/accounts/search/)按名字查一次，$0.022。

## 第一周花多少

例子：一个卖露营用品的小团队。龙虾每天早上看一眼抖音热搜；这周在小红书和抖音各搜几个词、读评论；再盯 3 个同行的公众号。

| 做什么 | 调用次数 | 费用 |
|---|---|---|
| 抖音热搜，每天一次 | 7 | $0.0175 |
| 小红书：5 个关键词，各搜 2 页 | 10 | $0.45 |
| 小红书：挑 10 篇，各读一页评论 | 10 | $0.60 |
| 抖音：3 个关键词，各搜 1 页 | 3 | $0.066 |
| 抖音：点赞最高的 5 条，各读一页评论 | 5 | $0.0125 |
| 公众号：按名字查 3 个号的 ID，只做一次 | 3 | $0.066 |
| 公众号：3 个号各取最新一页文章 | 3 | $0.084 |
| 公众号：挑 5 篇读全文 | 5 | $0.11 |
| 第一周合计 | 46 | $1.406 |

钱主要花在小红书和公众号上。抖音热搜看一整周才 $0.0175，评论也便宜，想多看评论，先在抖音上加页数。按次付费，没有月费，每个接口单价不同，见[价格页](/zh/pricing/)。这张表只算 okdata 的数据费，龙虾背后的大模型按你自己配的另算。

## 想先在龙虾外面跑一遍

下面这段 Python 调的是同一套接口：看一次抖音热搜，在小红书按最热搜一页，再读点赞最高那篇的一页评论，最后打印花了多少。

```python
import os, requests
from decimal import Decimal

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
spent = Decimal("0")

def get(path, **params):
    global spent
    # 公众号实时查找最慢，最长要等 190 秒
    body = requests.get(API + path, headers=H, params=params, timeout=190).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{path}: {body['code']} {body['message']}")
    spent += Decimal(body["meta"]["billing"]["amount"])
    return body["data"]

for t in get("/v1/douyin/list/trends", fields="rank,name,heat")["items"][:10]:
    print(f"{t['rank']}. {t['name']}  热度 {t['heat']}")

notes = get("/v1/xiaohongshu/search/notes", query="露营 装备", sort="popular",
            fields="id,url,title,metrics.likes")["items"]
top = max(notes, key=lambda n: n["metrics"]["likes"] or 0)
print(top["title"], top["url"])
for c in get("/v1/xiaohongshu/list/note_comments", id=top["id"], fields="text,likes")["items"]:
    print("  ", c["likes"], c["text"])

print(f"本次花费 {spent} 美元")
```

## 也可以把 MCP 接进龙虾

OpenClaw 能保存远程 MCP 服务。把 okdata 存进去，龙虾就能直接用 `find`、`call` 这几个工具：

```bash
openclaw mcp set okdata '{"url":"https://api.okdata.online/mcp","transport":"streamable-http","headers":{"Authorization":"Bearer ${OKDATA_API_KEY}"}}'
```

单引号别换成双引号，`${OKDATA_API_KEY}` 要原样存进配置，OpenClaw 运行时再从环境变量取值，Key 本身不落进配置文件。重启 Gateway 后，`openclaw mcp list` 里能看到它。Skill 和 MCP 可以一起用：Skill 告诉龙虾哪个问题用哪个接口、各多少钱，连上 MCP 就走 MCP 调用，没连就直接调 HTTP 接口。六个工具分别做什么，见 [MCP 页](/zh/mcp/)。

## 还有几个现成的任务 Skill

装法一样，换个名字：

- `okdata-viral-topic-finder`（找爆款选题）：小红书、抖音上粉丝不多却火了的内容，排成选题表。
- `okdata-comments-export`（评论导出）：一条内容下面的评论连同回复，导出成 CSV。
- `okdata-comment-analysis`（评论分析）：一条内容底下，大家在夸什么、吐槽什么。
- `okdata-viral-post-breakdown`（爆款拆解）：一条笔记或视频为什么能火。
- `okdata-account-videos-to-text`（账号视频批量转文字）：一个号最近的视频，一条条转成文字稿。
- `okdata-keyword-heat-compare`（关键词热度对比）：几个词在抖音、小红书上哪个更热，是涨是跌。
- `okdata-brand-mentions`（品牌舆情）：一个品牌或关键词，各平台上都在怎么说。
- `okdata-wechat-article-export`（公众号文章导出）：几个公众号这周发了什么，选中的文章能全文导出成 Markdown。

全部列表在 [Skills 广场](/zh/skills/)。ClawHub 上也有靠登录浏览器、或者本地扫码服务取小红书数据的 Skill，用你自己账号能看到的内容，不花数据费；代价是要扫码，登录过期了得有人在电脑前重新扫。

## 用的不是 OpenClaw

Claude Code、Codex 这类同样读 SKILL.md 的智能体，运行 `npx skills add okdataapi/skills` 一次装全套；也可以把 GitHub 仓库 okdataapi/skills 里的文件夹复制进智能体的 skills 目录。WorkBuddy 接 MCP 的做法见 [WorkBuddy 里怎么接抖音、小红书、公众号的数据](/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)，想自己写一个 Skill 见[怎么写能抓抖音评论的 Claude Code Skill](/zh/answers/agent-skill-social-media-data/)。用豆包、千问的，分别看[怎么让豆包读到抖音、小红书的数据](/zh/answers/doubao-douyin-xiaohongshu-data/)和[千问里怎么拿到抖音、小红书、公众号的数据](/zh/answers/qwen-douyin-xiaohongshu-data/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [微信公众号实时查找](https://okdata.online/zh/apis/wechat/accounts/search/) `wechat.accounts.search`：$0.022/次 · 每页约 12 个账号
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [腾讯元宝能读抖音、小红书的数据吗？](https://okdata.online/zh/answers/yuanbao-douyin-xiaohongshu-data/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-18）：

- https://github.com/openclaw/openclaw/issues/61819
- https://docs.openclaw.ai/zh-CN/tools/skills
- https://docs.openclaw.ai/zh-CN/clawhub/quickstart
- https://docs.openclaw.ai/zh-CN/help/environment
- https://docs.openclaw.ai/zh-CN/cli/mcp
- https://docs.openclaw.ai/cli/mcp/transports

更新于 2026-12-18
