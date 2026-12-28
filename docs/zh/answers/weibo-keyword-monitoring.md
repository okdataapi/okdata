网页版：https://okdata.online/zh/answers/weibo-keyword-monitoring/

# 怎么监控微博上提到我们品牌的新微博？

> 监控微博上提到品牌的新微博：按关键词搜索、按最新排序、只留没见过的、翻到旧内容就停。每天的费用和可以直接跑的监控脚本。

**简短回答：**每小时对每个品牌词跑一次 okdata 的微博搜索，sort=latest，翻到已经存过的微博就停。每页约 10 条，$0.0025；3 个关键词、每小时各翻 2 页，一天 144 次调用，共 $0.36。

假设你负责一个护肤品牌的社媒。每天早上，你希望在一张表里看到前一天所有提到品牌名或两款主打产品的新微博，带转发和点赞数，团队好去感谢用户、回应吐槽，问题刚冒头就能看见。落到技术上，就是一个按最新排序的关键词搜索，定时跑，并且记得哪些已经看过。

## 用哪个接口

[微博搜索](/zh/apis/weibo/posts/search/)有两个主要参数：`query` 和 `sort`。`sort=latest` 时最新的微博排在前面，每页约 10 条，每条带正文、发布时间、作者（ID、昵称、粉丝数、是否认证）、点赞、评论、转发、图片和话题。下一页把 `page.next_cursor` 作为 `cursor` 传回去，每一页单独计费。

## 一天要花多少

| 品牌声量 | 每词每小时翻几页 | 每天调用（3 个词） | 每天费用 |
|---|---|---|---|
| 平时很安静 | 1 | 72 | $0.18 |
| 一般 | 2 | 144 | $0.36 |
| 新品发布周 | 5 | 360 | $0.90 |

大部分时候翻完第一页就停了，因为第二页已经是看过的内容。省钱主要就靠这个提前停。

## 监控脚本

```python
import json, os, requests

URL = "https://api.okdata.online/v1/weibo/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
KEYWORDS = ["山野护肤", "山野精华", "山野防晒"]
MAX_PAGES = 5

seen = set(open("seen.txt").read().split()) if os.path.exists("seen.txt") else set()
new = []
for kw in KEYWORDS:
    cursor = None
    for _ in range(MAX_PAGES):
        params = {"query": kw, "sort": "latest", **({"cursor": cursor} if cursor else {})}
        r = requests.get(URL, headers=H, params=params, timeout=30).json()
        if r["code"] != "ok":
            print(kw, r["code"], r["message"]); break
        fresh = [p for p in r["data"]["items"] if p["id"] not in seen]
        new += fresh
        seen.update(p["id"] for p in fresh)
        if len(fresh) < len(r["data"]["items"]) or not r["page"]["has_more"]:
            break  # 已经翻到存过的微博
        cursor = r["page"]["next_cursor"]

with open("mentions.jsonl", "a", encoding="utf-8") as f:
    for p in new:
        f.write(json.dumps(p, ensure_ascii=False) + "\n")
open("seen.txt", "w").write("\n".join(seen))
```

## 需要心里有数的地方

- 搜索结果是微博搜索愿意展示的那部分。受限账号发的、被微博从搜索里隐藏的微博都不会出现，所以把它当成一份质量很高的样本，别当成全量。
- 中文里短的品牌名很容易匹配到不相干的词。查询词里加上产品词，或者在给人看之前先过滤一遍。
- 长微博在搜索结果里可能被截断，加 `view=full` 后 `ext.is_long_text` 会标出来。要看全文，用[微博详情](/zh/apis/weibo/posts/get/)再查一次，每条 $0.0025。
- 投诉下面的回复用[微博评论](/zh/apis/weibo/posts/comments/list/)取，按热度排，每页 $0.0025；某个用户自己发的微博用[用户微博列表](/zh/apis/weibo/users/posts/list/)。

## 其他办法

商业舆情平台把这件事和情感分析看板打包在一起，适合要报表、不想维护脚本的团队。如果是一次性深挖、还要连评论一起抓，用 MediaCrawler 这类开源爬虫配上你自己的微博登录态能拿到更多，代价是要一直维护 Cookie。每天提及不到十条的话，在微博搜索的实时标签下手动看就够了。完整思路见[口碑监测方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [微博详情](https://okdata.online/zh/apis/weibo/posts/get/) `weibo.posts.get`：$0.0025/次
- [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/) `weibo.posts.comments.list`：$0.0025/次 · 每页约 20 条评论
- [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/) `weibo.users.posts.list`：$0.0025/次 · 每页约 20 条帖子

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [不登录、不用 Cookie，怎么按关键词搜微博？](https://okdata.online/zh/answers/weibo-search-without-cookie/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)
- [怎么找某个领域的微博博主（KOL）？](https://okdata.online/zh/answers/weibo-find-kols-in-niche/)
- [品牌词上了微博热搜，怎么第一时间收到提醒？](https://okdata.online/zh/answers/weibo-hot-search-brand-alert/)
- [怎么把微博搜索结果导出成 Excel？](https://okdata.online/zh/answers/weibo-search-export-excel/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/dataabc/weibo-crawler/issues/603

更新于 2026-12-12
