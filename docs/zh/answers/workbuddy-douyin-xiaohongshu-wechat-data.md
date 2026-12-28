网页版：https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/

# WorkBuddy 里怎么接抖音、小红书、公众号的数据？

> WorkBuddy 的内置连接器里没有抖音、小红书和公众号。把 okdata 写进 mcp.json，它就能读竞品的视频、笔记、评论和公众号文章，再用定时任务每周出一份竞品周报。

**简短回答：**WorkBuddy 官方文档列出的内置连接器里没有抖音、小红书和公众号，要靠 MCP 接进来。把 okdata 的 MCP 服务写进 ~/.workbuddy/mcp.json，它就能按账号列出抖音作品（每页 $0.0025）、小红书笔记（每页 $0.035）和公众号历史文章（每页 $0.028），再接着读评论和文章全文。盯 3 个竞品、三个平台的一次周扫描共 27 次调用，$0.7035。

周报已经交给 WorkBuddy 写了，竞品那一节还得自己去刷：三家竞品这周在抖音、小红书发了什么，评论区在说什么，公众号推了哪几篇。WorkBuddy 是腾讯出的 AI 工作台，接外部数据靠连接器和 MCP。它的连接器文档列出的内置连接器是 QQ 邮箱、腾讯文档、腾讯乐享、腾讯会议、TAPD、腾讯网盘这些，没有抖音、小红书，也没有公众号。所以要做的就一件事：给它加一个能取这三个平台数据的 MCP 服务。

## 三步接上

完整步骤和排查办法在 [WorkBuddy 接入页](/zh/integrations/workbuddy/)，这里只列要点。

1. 在[控制台](/zh/console/)拿一个 API Key。新注册的账户一般自带 $0.20 试用额度。
2. WorkBuddy 侧边栏点「插件」，右上角「MCP 服务器」，再点「配置 MCP」，会打开 `~/.workbuddy/mcp.json`。在 `mcpServers` 里加上这一段：

```json
{
  "mcpServers": {
    "okdata": {
      "type": "http",
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer okd_…" }
    }
  }
}
```

3. 保存。服务旁边的圆点变绿就是连上了。再问一句「我的 okdata 余额还剩多少？」，能报出数字说明 key 生效，这一步不花钱。

WorkBuddy 的 MCP 文档只演示了本地服务。远程写法它是支持的：权限说明页写到了 HTTP 类 MCP（http、remote、SSE），更新日志里也写了支持静态请求头配置，直接编辑 mcp.json 即时生效。圆点一直是红的，先查 JSON 括号引号；如果你在安全中心给 MCP 开了沙箱管控，还要把 MCP 地址的域名放进允许规则。

在 WorkBuddy 的连接器页面能搜到 okdata 的话，也可以点 + 直接连：会跳到 okdata 的授权页，用邮箱验证码或 Google 登录后点同意，WorkBuddy 拿到一把自己的 key，默认每月最多花 $5，可以在控制台改。这个版本要求 WorkBuddy 4.24.0 以上；另有一个自己填 key 的版本，要求 4.23.0 以上。搜不到就用上面的 mcp.json，效果一样。

连上以后 WorkBuddy 会看到六个工具：`find` 和 `describe` 查接口和价格，`read_more` 读被截断的长结果，`account` 查余额，这四个都免费；`call` 取一页数据，按接口单价扣费；`collect_items` 替你连续翻页，每页按接口单价扣费。

## 竞品周扫描用哪几个接口

| 平台 | 先列出这周发了什么 | 再往下读 |
|---|---|---|
| 抖音 | [账号作品列表](/zh/apis/douyin/users/videos/list/)，从新到旧，每页约 20 条 | [视频评论](/zh/apis/douyin/videos/comments/list/)，按最热排，每页约 20 条 |
| 小红书 | [博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)，每页约 20 篇 | [笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)，每页约 10 条 |
| 公众号 | [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)，不用扫码登录，每页约 10 篇 | [文章详情](/zh/apis/wechat_mp/articles/get/)，纯文本全文 |

账号 ID 先备好，备一次就行。抖音主页链接里 `/user/` 后面那串就是 sec_uid，手上只有 v.douyin.com 分享短链的话，用[抖音账号信息](/zh/apis/douyin/users/get/)换一次，见[抖音 sec_uid 怎么拿](/zh/answers/douyin-sec-uid/)。小红书主页链接里 `/user/profile/` 后面那 24 位就是用户 ID。公众号要原始 ID（gh_ 开头）或微信号，用[公众号实时查找](/zh/apis/wechat/accounts/search/)按名字搜一次，3 个号 $0.066。

## 一周花多少

例子：一个咖啡机品牌盯 3 家竞品，每家都有抖音号、小红书号和公众号。每周一早上要一份周报。

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 抖音：3 个账号各取最新一页作品 | 3 | $0.0075 |
| 抖音：每家点赞最高的 2 条视频，各读一页评论 | 6 | $0.015 |
| 小红书：3 个账号各取最新一页笔记 | 3 | $0.105 |
| 小红书：每家点赞最高的 2 篇笔记，各读一页评论 | 6 | $0.36 |
| 公众号：3 个号各取最新一页文章 | 3 | $0.084 |
| 公众号：每家最新 2 篇读全文 | 6 | $0.132 |
| 每周合计 | 27 | $0.7035 |
| 一个月按 4 周 | 108 | $2.814 |

钱主要花在小红书和公众号上，抖音那 9 次调用加起来才 $0.0225。想多看评论，先在抖音上加页数最划算。

每翻一页都是一次单独的调用。请求到了平台，返回为空、找不到或者失败，都照常计费；参数错误、余额不足这类提前被拦下的调用不扣费。余额是预充值的，支付宝、微信支付都能付。

这张表只算 okdata 的数据费。WorkBuddy 读数据、写周报用的是它自己的积分，它的连接器文档写的是：连接器本身的读写不耗积分，理解和汇总外部数据时耗积分。所以提示词里要它带上 `fields`，只取用得到的字段，两边都省。

## 交给 WorkBuddy 的提示词

```text
用 okdata 做本周竞品周报。竞品三家：
- 竞品A：抖音 https://www.douyin.com/user/MS4wLjABAAAA...，
  小红书 https://www.xiaohongshu.com/user/profile/5f1234567890abcdef123456，公众号 gh_xxxxxxxx
- 竞品B：……
- 竞品C：……
每个账号只取最新一页，只看最近 7 天发布的。抖音、小红书各挑点赞最高的 2 条读一页评论；
公众号挑最新 2 篇读全文。调用时带上 fields，只要标题、正文、点赞、评论数、发布时间和链接。
开始前先说一共几次调用、多少钱，超过 30 次就停下来问我。
最后给一张表，再写两段：各家这周在推什么；评论里大家集中在问什么、吐槽什么。
```

## 设成每周自动跑

WorkBuddy 左侧导航点「定时任务」，再点「新建」。名称随便起，提示词贴上面那段，「重复」选每周，定好时间。有几件事要先知道：

- 新建后先点「运行」试跑一次，看调用次数和结果对不对。WorkBuddy 自己的文档也是这么建议的。
- 本地定时任务在你电脑上的客户端里执行，到点时电脑要开着，客户端不能退出。云端定时任务不用电脑在线，但它能不能用你自己加的 MCP，官方文档没写，我们也没试过，先用本地任务。
- 权限选默认权限的话，遇到需要确认的操作，任务会停下来等你，人不在电脑前就卡住。定时任务文档推荐无人值守时用完全访问权限，可这个模式会把文件和命令操作一起放开，WorkBuddy 的权限说明只建议在可信、可恢复的任务里开。数据这边有余额兜底，余额花完调用就停，不会透支。
- 编辑窗口里打开「消息推送到企业微信」，周报跑完会推到企业微信。

## 想先在 WorkBuddy 外面跑一遍

下面这段 Python 走的是同一套接口，调用次数和上面的表一致。先跑一次，看清数据长什么样、一周实际扣多少：

```python
import os, requests
from decimal import Decimal
from datetime import datetime, timedelta, timezone

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
FIELDS = "id,url,title,text,metrics.likes,metrics.comments,published_at"
SINCE = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%S")
RIVALS = {"竞品A": {"douyin": "MS4wLjABAAAA...", "xiaohongshu": "5f1234567890abcdef123456", "wechat_mp": "gh_363b924965e9"}}
LIST = {"douyin": "/v1/douyin/list/user_videos", "xiaohongshu": "/v1/xiaohongshu/list/user_notes",
        "wechat_mp": "/v1/wechat_mp/list/account_articles"}
COMMENTS = {"douyin": "/v1/douyin/list/video_comments", "xiaohongshu": "/v1/xiaohongshu/list/note_comments"}
spent = Decimal("0")

def get(path, **params):
    global spent
    # 公众号实时查找最慢，最长要等 190 秒
    body = requests.get(API + path, headers=H, params=params, timeout=190).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{path}: {body['code']} {body['message']}")
    spent += Decimal(body["meta"]["billing"]["amount"])
    return body["data"]

for name, accounts in RIVALS.items():
    for platform, account in accounts.items():
        posts = [p for p in get(LIST[platform], id=account, fields=FIELDS)["items"] if p["published_at"] >= SINCE]
        if platform == "wechat_mp":  # 列表从新到旧，一般不带点赞：取最新两篇读全文
            for p in posts[:2]:
                p["text"] = get("/v1/wechat_mp/get/article", url=p["url"])["item"]["text"]
        else:  # 抖音、小红书：点赞最高的两条，各读一页评论
            for p in sorted(posts, key=lambda p: p["metrics"]["likes"] or 0, reverse=True)[:2]:
                p["comments"] = get(COMMENTS[platform], id=p["id"], fields="text,likes")["items"]
        print(name, platform, f"本周 {len(posts)} 条")

print(f"本次花费 {spent} 美元")
```

## 其他路子

WorkBuddy 能装浏览器类技能，官方文档介绍的 Agent Browser 可以打开网页、滚动、点击、读取内容。偶尔看一两个链接，这样就够了。每周固定扫几十个账号和帖子，还要比点赞和评论数，用接口拿结构化数据更省心。想把频率改成每天、只盯抖音和小红书的新发布，见[竞品发布日报](/zh/answers/ai-competitor-daily-report/)；怕 Agent 花超预算，见[怎么给智能体的数据调用设上限](/zh/answers/cap-ai-agent-spend-data-api/)。整套竞品监测的搭法在[竞品监测](/zh/solutions/competitor-monitoring/)，各接口单价在[价格页](/zh/pricing/)。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [微信公众号实时查找](https://okdata.online/zh/apis/wechat/accounts/search/) `wechat.accounts.search`：$0.022/次 · 每页约 12 个账号

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [每天盯 50 个竞品账号的更新，要花多少钱？](https://okdata.online/zh/answers/competitor-accounts-tracking-cost/)
- [把一个博主的全部历史作品拉下来要多少钱？](https://okdata.online/zh/answers/creator-post-history-backfill-cost/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Connector
- https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide
- https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Permission-Modes
- https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Automation-Guide
- https://www.codebuddy.cn/docs/workbuddy/Changelog
- https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/WorkBuddy-Zero-Cost-Skill-Top-10/Agent-Browser
- https://www.codebuddy.cn/docs/workbuddy/Overview

更新于 2026-12-11
