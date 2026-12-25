网页版：https://okdata.online/zh/answers/find-instagram-creators-by-niche/

# 怎么找到某个细分领域的 Instagram 博主，并按粉丝数排序？

> 为一个细分领域整理 Instagram 博主名单：从领域标签收集帖子，按作者归类，再查粉丝、简介和近期互动。步骤、费用和 Python 脚本。

**简短回答：**先用 okdata 的 Instagram 话题帖子接口收集这个领域几个标签下的帖子（每页约 10 条，$0.005），统计每个作者出现的次数，再用 Instagram 账号信息查排在前面的账号的粉丝、简介和链接（每个 $0.005）。10 个标签各翻 5 页、再查 150 个账号，整份名单共 $1.00。

柏林一家咖啡烘焙商想找 25 个在家做手冲的博主，粉丝 5,000 到 5 万，给每人寄一袋豆子。Instagram 没有公开的博主名录，官方 API 也搜不了人：Business Discovery 只有在你已经知道用户名的情况下，才能查到一个专业账号的粉丝和帖子。不过这些博主会出现在他们常用的标签下。开发者论坛上大家反复提的也是这个思路：拿一个标签，把在里面发过帖的账号收集起来，再按粉丝数排序。

## 做法

1. **把领域写成标签。** 选十个买家会关注的标签：#pourover、#homebarista、#v60、#specialtycoffee、#coffeeathome 之类。标签越小，找到的博主越垂直。
2. **收集帖子。** 用 [Instagram 话题帖子](/zh/apis/instagram/hashtags/posts/list/)，每个标签翻五页。每条帖子都带 `author.username`。
3. **按作者归类。** 统计每个账号发了几条、覆盖几个标签。在四个标签下都出现的人，基本就是这个领域的常驻博主；偶然发了一条的，只出现一次。
4. **查账号信息。** 对排在前面的 150 个用户名调用 [Instagram 账号信息](/zh/apis/instagram/users/get/)，拿到粉丝数、关注数、帖子数、简介、认证、是否私密，以及主页上的网站和链接。
5. **复核入围者的互动。** [Instagram 账号帖子](/zh/apis/instagram/users/posts/list/)返回最近 12 条帖子，带点赞、评论和播放。点赞中位数除以粉丝数，就能看出粉丝是不是真会互动。
6. **按名字补漏。** [Instagram 账号搜索](/zh/apis/instagram/users/search/)（$0.0025）按关键词（比如 home barista）一次返回约 20 个账号，有用户名、名称和认证，没有粉丝数。把这些用户名放回第 4 步去查。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 10 个标签 × 5 页 | 50 | $0.25 |
| 150 个账号 | 150 | $0.75 |
| 40 个入围账号的最近 12 条帖子 | 40 | $0.20 |
| 整份名单 | 240 | $1.20 |

## 脚本

```python
import os, statistics, requests
from collections import defaultdict

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

TAGS = ["pourover", "homebarista", "v60", "specialtycoffee", "coffeeathome"]
seen = defaultdict(lambda: {"posts": 0, "tags": set()})
for tag in TAGS:
    cursor = None
    for _ in range(5):
        body = get("/v1/instagram/list/hashtag_posts", id=tag, **({"cursor": cursor} if cursor else {}))
        for p in body["data"]["items"]:
            name = p["author"]["username"]
            if name:  # 偶尔某一页不带作者名
                seen[name]["posts"] += 1
                seen[name]["tags"].add(tag)
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

top = sorted(seen, key=lambda u: (len(seen[u]["tags"]), seen[u]["posts"]), reverse=True)[:150]
profiles = [get("/v1/instagram/get/user", username=u)["data"]["item"] for u in top]
fit = [p for p in profiles if 5_000 <= (p["followers"] or 0) <= 50_000]

for p in fit[:40]:
    try:
        recent = get("/v1/instagram/list/user_posts", username=p["username"])["data"]["items"]
    except RuntimeError:  # 私密账号能看到资料，看不到帖子
        continue
    likes = statistics.median([x["metrics"]["likes"] or 0 for x in recent]) if recent else 0
    print(p["username"], p["followers"], f"{likes / p['followers']:.1%}", (p["bio"] or "")[:60])
```

## 这套方法看不到的东西

- 粉丝的年龄、性别、国家分布不公开，这里也没有。
- 从不用你这些标签的博主，就找不到。标签下的结果本来就是抽样，能翻的页数也有限，与其往深处翻，不如把标签列得更宽一些。
- 没有单独的联系邮箱字段。很多博主会把邮箱或链接页写在简介里，账号信息会返回简介。
- 粉丝数可以买。第 5 步的互动复核就是用来识别这种情况的，准备付费合作的账号，这一步别省。

## 其他选择

Graph API 的 Business Discovery 按次不收费，用来查已知账号的粉丝数没问题，前提是你有专业账号和 App，对方也是专业账号。网红数据库按月收费，替你省掉找人这一步。如果只是先凑二十个名字，在 App 里翻翻这些标签也行。同样的方法用在 TikTok 上，见[怎么找某个细分领域的 TikTok 达人](/zh/answers/find-tiktok-creators-by-niche/)；跨平台的做法见[找博主](/zh/solutions/creator-discovery/)。

## 用到的接口

- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`：$0.005/次 · 每页约 10 条帖子
- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) `instagram.users.get`：$0.005/次
- [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/) `instagram.users.posts.list`：$0.005/次 · 每页约 12 条帖子
- [Instagram 账号搜索](https://okdata.online/zh/apis/instagram/users/search/) `instagram.users.search`：$0.0025/次 · 每页约 20 个账号

## 更多Instagram内容

- [Instagram API](https://okdata.online/zh/apis/instagram/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [有没有给 Claude 或 Cursor 用的 Instagram MCP 服务，能看主页、Reels、评论和话题？](https://okdata.online/zh/answers/instagram-mcp-server-claude/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](https://okdata.online/zh/answers/instagram-api-cost-per-1000/)
- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](https://okdata.online/zh/answers/instagram-graph-api-limits/)
- [怎么用 API 查一个 Instagram 账号的粉丝数？](https://okdata.online/zh/answers/instagram-follower-count-api/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [话题内容接口](https://okdata.online/zh/roles/topics-posts-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-15）：

- https://stackoverflow.com/questions/44627363
- https://stackoverflow.com/questions/44688090
- https://stackoverflow.com/questions/68302414

更新于 2026-11-15
