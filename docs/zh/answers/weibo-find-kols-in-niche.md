网页版：https://okdata.online/zh/answers/weibo-find-kols-in-niche/

# 怎么找某个领域的微博博主（KOL）？

> 找到在某个领域持续发微博的博主：用领域关键词搜微博，按发帖频率和互动给作者排序，再查粉丝和认证。一次跑下来多少钱，以及完整代码。

**简短回答：**用 okdata 的微博搜索搜几个领域关键词，把结果按作者归组，按发帖次数和互动量给作者排序，再用微博账号信息接口查排名靠前的账号。20 页搜索加 50 个账号资料，共 $0.175。

一个户外装备品牌想在微博上找 30 个真正写露营、徒步的博主，而不是偶尔晒过一张帐篷照的明星。最有用的信号是行为：谁一直在这个话题下发内容，谁的微博有人转。搜索结果恰好能给出这些，因为每条微博都带着作者。

## 三步走

1. **搜领域词。** 用[微博搜索](/zh/apis/weibo/posts/search/)搜四五个关键词，比如露营装备、徒步路线、户外测评。`sort=hot` 找出已经有影响力的账号，`sort=latest` 能捞到规模小但很活跃的博主。
2. **给作者排序。** 按 `author.id` 归组，数每个作者出现了几条，再把转发和点赞加起来。搜索结果里本来就带着作者的粉丝数和认证状态。
3. **核实候选。** 对排名前 50 的账号调用[微博账号信息](/zh/apis/weibo/users/get/)，加 `view=full`，看简介、微博总数、认证说明（比如职业或者持证户外领队）和 IP 属地。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 5 个关键词 × 2 种排序 × 2 页 | 20 | $0.05 |
| 前 50 名的账号资料 | 50 | $0.125 |
| 整轮合计 | 70 | $0.175 |

## 代码

```python
import os, requests
from collections import defaultdict

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **p):
    r = requests.get(API + path, headers=H, params=p, timeout=30).json()
    if r["code"] != "ok":
        raise RuntimeError(f"{r['code']}: {r['message']}")
    return r["data"]

authors = defaultdict(lambda: {"posts": 0, "engagement": 0, "name": None, "followers": None})
for kw in ["露营装备", "徒步路线", "户外测评", "轻量化徒步", "露营地推荐"]:
    for sort in ("hot", "latest"):
        for p in call("/v1/weibo/search/posts", query=kw, sort=sort)["items"]:
            a = authors[p["author"]["id"]]
            a["posts"] += 1
            a["engagement"] += (p["metrics"]["reposts"] or 0) + (p["metrics"]["likes"] or 0)
            a["name"], a["followers"] = p["author"]["name"], p["author"]["followers"]

top = sorted(authors.items(), key=lambda kv: (kv[1]["posts"], kv[1]["engagement"]), reverse=True)[:50]
for uid, a in top:
    prof = call("/v1/weibo/get/user", id=uid, view="full")["item"]
    print(a["name"], a["posts"], a["engagement"], prof["followers"], prof["ext"].get("verified_reason"))
```

示例里每个关键词、每种排序只取一页；想挖得更深，加一个 cursor 翻页循环即可。

## 这套方法看不到的

- 粉丝画像、报价、过往合作品牌都不是公开数据，这里没有。
- 搜索只能看到博主命中关键词的那些微博，不是全部动态。入围博主的完整微博列表用[用户微博列表](/zh/apis/weibo/users/posts/list/)，每页 $0.0025。
- 粉丝很多、互动很少，往往意味着僵尸粉或买来的粉。按单条互动来筛更靠谱。

## 其他途径

微博官方的博主商单平台能看到粉丝画像，也负责签约和结算，适合已经准备好花钱投放的品牌。代理商手里有整理好的名单，收服务费。只要十来个人的话，在微博话题页里手动翻一翻也行。跨平台的版本见[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) `weibo.users.get`：$0.0025/次
- [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/) `weibo.users.posts.list`：$0.0025/次 · 每页约 20 条帖子

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [知道微博 UID，怎么拿到粉丝数和账号资料？](https://okdata.online/zh/answers/weibo-user-profile-by-uid/)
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

- https://github.com/dataabc/weibo-crawler/issues/574
- https://github.com/dataabc/weibo-crawler/issues/188

更新于 2026-12-12
