网页版：https://okdata.online/zh/answers/weibo-bilibili-ip-location-data/

# 微博和 B 站评论的 IP 属地，能通过接口拿到吗？

> 拿到微博和 B 站页面上显示的 IP 属地：每条微博、每个微博账号、每条 B 站评论分别在哪个接口、哪个字段，费用、统计代码和解读时的注意事项。

**简短回答：**能。B 站视频评论接口返回的每条评论都带 ip_location，每页约 20 条，$0.0025。微博要加 view=full：okdata 的微博搜索会把每条微博的发布地放在 ext.region（每页 $0.0025），账号信息会把账号的 IP 属地放在 ext.ip_location（每个 $0.0025）。

一家成都的火锅连锁在上海开出第一批门店，在 B 站发了一条开业视频。市场部想知道评论区的热闹，到底是上海本地人在期待，还是散在各地、想家的四川人在起哄。两个平台都会在公开内容上显示 IP 属地，这个字段可以成批拿来统计。

## 字段在哪里

| 平台 | 接口 | 字段 | 粒度 |
|---|---|---|---|
| B 站 | [B站视频评论](/zh/apis/bilibili/videos/comments/list/) | 每条评论的 `ip_location` | 每条评论 |
| 微博 | [微博搜索](/zh/apis/weibo/posts/search/)，加 `view=full` | 每条微博的 `ext.region` | 每条微博 |
| 微博 | [微博账号信息](/zh/apis/weibo/users/get/)，加 `view=full` | `ext.ip_location` | 每个账号 |

取值就是平台页面上显示的地名，一般到省，比如上海、四川；海外用户显示国家。IP属地、发布于这类前缀已经去掉了。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 1,000 条 B 站评论 | 50 | $0.125 |
| 1,000 条微博 | 100 | $0.25 |
| 200 个微博账号资料 | 200 | $0.50 |

## 按省份计数

```python
import os, requests
from collections import Counter

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def pages(path, n, **p):
    cursor = None
    for _ in range(n):
        r = requests.get(API + path, headers=H, timeout=30,
                         params={**p, **({"cursor": cursor} if cursor else {})}).json()
        if r["code"] != "ok":
            print(path, r["code"]); return
        yield from r["data"]["items"]
        if not r["page"]["has_more"]:
            return
        cursor = r["page"]["next_cursor"]

bili = Counter(c["ip_location"] for c in pages("/v1/bilibili/list/video_comments", 25,
               id="BV1xx411c7mD", sort="latest", fields="ip_location"))
weibo = Counter(p["ext"].get("region") for p in pages("/v1/weibo/search/posts", 50,
                query="成都火锅 上海", view="full", fields="ext.region"))
print("B站", bili.most_common(10))
print("微博", weibo.most_common(10))
```

## 解读时要小心

- 它反映的是发言时 IP 所在的地方，不等于这个人住在哪。出差、旅行、VPN、手机漫游都会让它变。
- 平台开始显示属地之前的老微博、老评论没有这个字段。缺失时返回 null，并写在 `meta.unavailable` 里。
- 只做汇总统计。1,000 条评论的省份分布是市场研究；盯着某一个人的位置不是该做的事。
- 微博评论不在接口目录里，所以微博这边能拿到的是微博本身和账号的属地，拿不到回复的属地。

## 其他办法

如果是自己的视频，B 站创作中心能看到观众的地域分布，微博的账号数据分析也能看粉丝地域。这些数字连不评论的观众也算进去，看自己的账号时更准。看竞品的内容，就只能靠上面这些公开字段。更多读懂公众反应的方法，见[口碑监测方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) `weibo.users.get`：$0.0025/次

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)
- [怎么找某个领域的微博博主（KOL）？](https://okdata.online/zh/answers/weibo-find-kols-in-niche/)
- [怎么把微博搜索结果导出成 Excel？](https://okdata.online/zh/answers/weibo-search-export-excel/)
- [知道微博 UID，怎么拿到粉丝数和账号资料？](https://okdata.online/zh/answers/weibo-user-profile-by-uid/)
- [MediaCrawler 有 MCP 或 API 版吗？想直接给 AI 智能体用](https://okdata.online/zh/answers/mediacrawler-mcp-for-ai-agents/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/dataabc/weibo-crawler/issues/298
- https://github.com/dataabc/weibo-crawler/issues/431

更新于 2026-11-12
