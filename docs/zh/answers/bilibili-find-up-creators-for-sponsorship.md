网页版：https://okdata.online/zh/answers/bilibili-find-up-creators-for-sponsorship/

# 想找某个领域的 B 站 UP 主做推广，怎么筛？

> 从 B 站搜索结果里筛出某个领域的 UP 主名单：按 UP 主归并视频，按常态播放和活跃度排序。费用、脚本，以及这种方法的局限。

**简短回答：**用 okdata 按领域关键词搜 B 站视频，攒几百条结果，按 UP 主归并，再按常态播放量和最近发片时间排序。五个关键词各翻十页是 $0.125，每页 $0.0025。搜索结果里没有粉丝数，入围名单可以用账号信息补上，每位 $0.0025；也可以读花火上的报价和粉丝画像，每位 $0.016。

一个机械键盘品牌要为新品找十位中腰部数码 UP 主：体量够带货，又小到私信有人回、报价在预算内。最快也最实在的办法，是让内容把人带出来。先搜你的用户常看的话题，看谁反复出现、视频有人看，再去研究这些人。

## 方法

1. **搜领域词。** 用 [B站视频搜索](/zh/apis/bilibili/videos/search/)搜五到十个用户会输入的词，比如客制化键盘、键盘测评、轴体推荐。`sort=most_viewed` 看谁占住了这个话题，`sort=latest` 看谁最近还在更。
2. **按 UP 主归并。** 每条结果都有 `author.id`（UP 主的 mid）和 `author.name`。统计每位 UP 主在结果里出现了几个视频，算播放量的中位数。
3. **排序。** 优先选领域内视频多、中位数稳定（而不是靠一条爆款撑着）、最近还在发片的 UP 主。
4. **看互动。** 对排名靠前的 30 个视频，用 [B站视频详情](/zh/apis/bilibili/videos/get/)加 `view=full` 补上投币和弹幕数。播放很高、投币和评论却少得可怜的，要多留个心眼。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 5 个关键词 × 10 页 | 50 | $0.125 |
| 同上，两种排序各一遍 | 100 | $0.25 |
| 再查 30 个头部视频的详情 | 100 + 30 | $0.325 |

## 脚本

```python
import os, statistics, collections, requests

URL = "https://api.okdata.online/v1/bilibili/search/videos"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
KEYWORDS = ["客制化键盘", "键盘测评", "轴体推荐"]

by_up = collections.defaultdict(list)
for kw in KEYWORDS:
    for sort in ("most_viewed", "latest"):
        cursor = None
        for _ in range(5):
            params = {"query": kw, "sort": sort, **({"cursor": cursor} if cursor else {})}
            body = requests.get(URL, headers=H, params=params, timeout=60).json()
            if body["code"] != "ok":
                break
            for v in body["data"]["items"]:
                by_up[(v["author"]["id"], v["author"]["name"])].append(v)
            if not body["page"]["has_more"]:
                break
            cursor = body["page"]["next_cursor"]

rows = []
for (mid, name), vids in by_up.items():
    unique = {v["id"]: v for v in vids}.values()
    views = [v["metrics"]["views"] or 0 for v in unique]
    rows.append((len(views), statistics.median(views), max(v["published_at"] for v in unique), name, mid))

for n, med, last, name, mid in sorted(rows, reverse=True)[:30]:
    print(f"{name}  视频数={n}  播放中位数={med:,.0f}  最近={last[:10]}  https://space.bilibili.com/{mid}")
```

## 光靠搜索看不到什么

- 搜索结果里 `author.followers` 是 null，`meta.unavailable` 里有说明。入围名单的粉丝数、投稿数和获赞，用[账号信息](/zh/apis/bilibili/users/get/)补，每位 $0.0025。
- 你看到的只是命中关键词的那部分作品，算是一个样本。想看入围 UP 主最近发的全部视频，用[UP 主投稿列表](/zh/apis/bilibili/users/videos/list/)往下翻，每页约 30 条，$0.0025。
- 搜索结果里的播放量是累计值。两年前的视频天然比上周的好看，比较 UP 主时尽量看近期作品。

## 官方渠道

B 站官方的商单平台花火（huahuo.bilibili.com）能看到经过核实的粉丝数、粉丝画像和报价，而且在 B 站接商单本来就要走花火。这些数据接口也能读：[花火达人搜索](/zh/apis/bilibili/huahuo/creators/search/)按关键词找 UP 主，带人民币报价；[花火达人详情](/zh/apis/bilibili/huahuo/creators/get/)再给平均播放和粉丝画像，每位 $0.016。没入驻花火的 UP 主，还是靠上面的搜索方法找。带真实报价的一次实跑，见[海外团队怎么拿到 B 站数据](/zh/answers/bilibili-data-outside-china-english/)；各分区报价大概多少，见[B 站 UP 主商单报价多少钱](/zh/answers/bilibili-creator-rates-2026/)。找代理公司或 MCN 也能直接拿到名单，只是要付服务费。想在抖音、小红书和 TikTok 上用同样的思路找达人，看[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) `bilibili.videos.get`：$0.0025/次
- [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/) `bilibili.users.get`：$0.0025/次
- [B站用户投稿](https://okdata.online/zh/apis/bilibili/users/videos/list/) `bilibili.users.videos.list`：$0.0025/次 · 每页约 30 条视频
- [B 站花火 UP 主搜索](https://okdata.online/zh/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`：$0.028/次 · 每页约 20 位达人
- [B 站花火 UP 主商业资料](https://okdata.online/zh/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`：$0.016/次

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [海外团队怎么拿到 B 站数据，还要英文的？](https://okdata.online/zh/answers/bilibili-data-outside-china-english/)
- [B 站 UP 主的粉丝是不是真认他，除了播放和点赞还能看什么？](https://okdata.online/zh/answers/bilibili-coins-vs-likes-engagement/)
- [B 站 UP 主商单报价多少钱？花火 7 个分区的植入、定制刊例价（2026 年 12 月）](https://okdata.online/zh/answers/bilibili-creator-rates-2026/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [怎么抓取 B 站视频下面的评论？](https://okdata.online/zh/answers/bilibili-video-comments-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.woshipm.com/it/5814972.html

更新于 2026-12-12
