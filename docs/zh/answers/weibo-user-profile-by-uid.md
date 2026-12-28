网页版：https://okdata.online/zh/answers/weibo-user-profile-by-uid/

# 知道微博 UID，怎么拿到粉丝数和账号资料？

> 用数字 UID 查任意公开微博账号：粉丝、关注、微博数、认证、简介和 IP 属地。每个账号多少钱、批量查询代码和几个容易忽略的地方。

**简短回答：**把数字 UID 传给 okdata 的微博账号信息接口（/v1/weibo/get/user），就能拿到粉丝数、关注数、微博数、认证、昵称和简介，每个账号 $0.0025。500 个账号刷新一遍共 $1.25；加 view=full 还能拿到认证说明和主页上显示的 IP 属地。

代理商甩过来一张表，里面是去年合作过的 500 个微博博主，每人一个 UID。客户要求续约之前先看一眼现在的粉丝数。一个个点开主页，得花一整天；用[微博账号信息](/zh/apis/weibo/users/get/)写个循环，几分钟跑完，留下一份干净的 CSV。

## 返回哪些字段

| 字段 | 含义 |
|---|---|
| `name`、`bio` | 昵称和简介 |
| `followers`、`following` | 粉丝数和关注数，以微博给出的为准 |
| `posts` | 账号的微博总数 |
| `verified` | 有没有认证标识 |
| `ext.verified_reason` | 认证说明，比如职位或公司名（需要 `view=full`） |
| `ext.ip_location` | 主页上显示的 IP 属地（需要 `view=full`） |
| `ext.location`、`ext.gender` | 主页上填写的所在地和性别（需要 `view=full`） |

累计获赞数拿不到，返回 null，并写在 `meta.unavailable` 里。

## UID 从哪来

这个接口只认数字 UID，不认链接，也不认昵称。主页地址形如 `weibo.com/u/1234567890` 的，那串数字就是 UID。用了个性域名的账号要多一步：用[微博搜索](/zh/apis/weibo/posts/search/)搜一条他发过的微博，读结果里的 `author.id`。

## 费用

| 账号数 | 调用次数 | 费用 |
|---|---|---|
| 1 | 1 | $0.0025 |
| 50 | 50 | $0.125 |
| 500 个，每月刷新一次，持续一年 | 6,000 | $15.00 |

已注销或被封的账号返回 `not_found`，这次调用照常计费。

## 批量查询

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/weibo/get/user"
KEY = os.environ["OKDATA_API_KEY"]
MONTH = "2026-11"

with open("uids.txt") as f, open("profiles.csv", "w", newline="", encoding="utf-8") as out:
    w = csv.writer(out)
    w.writerow(["uid", "name", "followers", "following", "posts", "verified", "reason", "ip"])
    for uid in (line.strip() for line in f if line.strip()):
        r = requests.get(URL, params={"id": uid, "view": "full"}, timeout=30, headers={
            "Authorization": f"Bearer {KEY}",
            "Idempotency-Key": f"wb-profile-{uid}-{MONTH}",
        }).json()
        if r["code"] != "ok":
            w.writerow([uid, r["code"]]); continue
        a = r["data"]["item"]
        w.writerow([uid, a["name"], a["followers"], a["following"], a["posts"],
                    a["verified"], a["ext"].get("verified_reason"), a["ext"].get("ip_location")])
```

幂等键里带了月份，脚本中途崩了重跑，已经成功查过的账号直接回放结果，不会重复扣费。

## 容易忽略的地方

- 博主最近发了什么，用同一个用户 ID 调[用户微博列表](/zh/apis/weibo/users/posts/list/)，按时间倒序，每页 $0.0025。长微博在这里会被截断，`ext.text_truncated` 会标出来。
- 粉丝数里包含不活跃的粉丝和买来的粉丝。花钱买曝光之前，拿它和博主微博的点赞、转发对比一下。
- 只返回公开的主页数据，需要登录才能看的内容一概没有。

## 其他选择

微博官方的广告投放平台能看到接商单博主的粉丝画像，这是这个接口做不到的；代理商的达人数据库也能看，按订阅收费。账号不到 20 个的话，直接点开主页看比写代码快。从找博主到筛博主的完整流程，见[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) `weibo.users.get`：$0.0025/次
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/) `weibo.users.posts.list`：$0.0025/次 · 每页约 20 条帖子

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [怎么找某个领域的微博博主（KOL）？](https://okdata.online/zh/answers/weibo-find-kols-in-niche/)
- [怎么监控微博上提到我们品牌的新微博？](https://okdata.online/zh/answers/weibo-keyword-monitoring/)
- [怎么把微博搜索结果导出成 Excel？](https://okdata.online/zh/answers/weibo-search-export-excel/)
- [不登录、不用 Cookie，怎么按关键词搜微博？](https://okdata.online/zh/answers/weibo-search-without-cookie/)
- [微博和 B 站评论的 IP 属地，能通过接口拿到吗？](https://okdata.online/zh/answers/weibo-bilibili-ip-location-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/dataabc/weibo-crawler/issues/20
- https://github.com/dataabc/weibo-crawler/issues/222

更新于 2026-12-12
