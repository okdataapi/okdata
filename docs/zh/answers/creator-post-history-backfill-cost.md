网页版：https://okdata.online/zh/answers/creator-post-history-backfill-cost/

# 把一个博主的全部历史作品拉下来要多少钱？

> 抖音、小红书、X、微信公众号一个账号全量回溯的费用：每页多少条、每页多少钱，附一段边拉边存、中断后重跑不重复扣费的脚本。

**简短回答：**在 okdata 上回溯一个账号，按作品列表的页数计费。600 条视频的抖音博主是 30 页，$0.075；600 篇小红书笔记 $1.05；600 条 X 帖子 $0.075。有 600 篇文章的公众号每页 10 篇，要 60 页，$1.68。

做竞品复盘，第一步往往是把对方账号从开号到现在发过的东西全拉一遍，看哪几条爆了。做法就是沿着账号的作品列表从新往旧翻，一页一次调用。费用等于页数乘以每页价格，页数等于作品数除以每页条数。

## 按账号规模算

| 平台 | 接口 | 每页条数 | 600 条 | 3000 条 |
|---|---|---|---|---|
| 抖音 | [抖音账号作品列表](/zh/apis/douyin/users/videos/list/) | 20 | $0.075 | $0.375 |
| 小红书 | [小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/) | 20 | $1.05 | $5.25 |
| X | [X 账号帖子列表](/zh/apis/x/users/posts/list/) | 20 | $0.075 | $0.375 |
| 微信公众号 | [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/) | 10 | $1.68 | $8.40 |

列表里每一条已经带正文、发布时间和互动数据，回溯时基本不用再逐条查详情。公众号要先拿到原始 ID，用一次[公众号搜索](/zh/apis/wechat_mp/accounts/search/)，按返回的账号数计费，每个 $0.064。

## 中断了也不白花钱

每拉到一页就落盘，并且用账号和 cursor 算出这一页的 `Idempotency-Key`。脚本中途挂了，24 小时内重跑，已经付过钱的页会从存档直接返回，不再扣费。

```python
import hashlib, json, os, requests

URL = "https://api.okdata.online/v1/douyin/list/user_videos"
KEY = os.environ["OKDATA_API_KEY"]

def backfill(sec_uid, path):
    cursor = None
    with open(path, "w", encoding="utf-8") as out:
        while True:
            page_key = hashlib.sha256(f"{sec_uid}|{cursor}".encode()).hexdigest()
            h = {"Authorization": f"Bearer {KEY}", "Idempotency-Key": page_key}
            params = {"id": sec_uid, **({"cursor": cursor} if cursor else {})}
            body = requests.get(URL, headers=h, params=params, timeout=60).json()
            if body["code"] != "ok":
                raise RuntimeError(f"{body['code']}: {body['message']}")
            for post in body["data"]["items"]:
                out.write(json.dumps(post, ensure_ascii=False) + "\n")
            if not body["page"]["has_more"]:
                return
            cursor = body["page"]["next_cursor"]
```

重跑时还是从第一页开始，但重放的那些页 `meta.replayed` 为 true，扣费为 0。

## 提前知道的限制

- 拿到的是平台公开展示的内容。隐藏或删除的作品不在列表里，`page.has_more` 变成 false 就说明公开可见的已经到底了。
- 返回的是作品数据和媒体链接，不替你下载视频文件；下载视频用 yt-dlp 这类工具更合适。
- 如果是你自己的账号，平台的创作者后台有曝光、粉丝画像这些公开接口拿不到的数据。

回溯完之后的日常跟踪更省钱，做法见[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.users.posts.list`：$0.0025/次 · 每页约 20 条帖子
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [每天盯 50 个竞品账号的更新，要花多少钱？](https://okdata.online/zh/answers/competitor-accounts-tracking-cost/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://stackoverflow.com/questions/59690743/scraping-all-videos-from-a-tiktok-profile
- https://stackoverflow.com/questions/50614117/how-to-get-public-user-all-posts-from-instagram-without-instagram-api

更新于 2026-11-12
