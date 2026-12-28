网页版：https://okdata.online/zh/answers/bilibili-video-comments-api/

# 怎么抓取 B 站视频下面的评论？

> 按 BV 号拉取任意公开 B 站视频的评论：正文、点赞、回复数、IP 属地和时间。每页费用、导出 CSV 的脚本，以及弹幕能不能拿。

**简短回答：**用 okdata 的 B站视频评论接口，传视频的 BV 号：每次调用返回约 20 条评论，带正文、点赞、回复数、IP 属地和时间，$0.0025。1,000 条评论共 $0.125，不用登录，也不用 Cookie。弹幕这里拿不到，只有弹幕总数。

假设一位数码 UP 主发了二十分钟的拆机视频，评论区有三千条。一条条看要一个下午；拉进表格让模型按吐槽点归类，几分钟就完事，花费 $0.375。你只需要视频链接里的 BV 号。

## 用哪个接口

[B站视频评论](/zh/apis/bilibili/videos/comments/list/)传 `id`（BV 号，比如 `BV1xx411c7mD`），`sort` 选 `hot`（按热度）或 `latest`（按时间）。每条评论有：

- `text` 正文、`published_at` 时间和 `likes` 点赞数
- `replies` 楼中楼回复数；如果这一条本身是回复，`parent_id` 指向它回复的那条
- `ip_location`，也就是评论旁边显示的 IP 属地
- `author`，含昵称和 mid

先不知道该看哪些视频，就用 [B站视频搜索](/zh/apis/bilibili/videos/search/)找，每页 $0.0025，再按评论数排一下。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一个视频最热的 200 条评论 | 10 | $0.025 |
| 1,000 条评论 | 50 | $0.125 |
| 搜出 10 个测评视频，每个 300 条评论 | 1 + 150 | $0.3775 |

## 导出 CSV 的脚本

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/bilibili/list/video_comments"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def comments(bv, sort="latest", max_pages=50):
    cursor = None
    for _ in range(max_pages):
        params = {"id": bv, "sort": sort, **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

with open("comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["时间", "点赞", "回复数", "IP属地", "评论"])
    for c in comments("BV1xx411c7mD"):
        w.writerow([c["published_at"], c["likes"], c["replies"], c["ip_location"], c["text"]])
```

文件用 `utf-8-sig` 编码，Excel 打开中文才不会乱码。

## 弹幕能拿吗

弹幕有单独的接口：[B站弹幕](/zh/apis/bilibili/videos/danmaku/list/)传 BV 号，每页是视频里 6 分钟的弹幕，按播放顺序给出内容、出现在第几秒和发送时间，不带发送者，每页 $0.075。只要弹幕总数的话，搜索结果或[视频详情](/zh/apis/bilibili/videos/get/)加 `view=full`，看 `ext.danmaku` 就够了。

## 容易踩的坑

- `hot` 拿到的是大家最认同的那些评论，`latest` 才能按时间完整覆盖。要分析整个视频的情绪，用 `latest`。
- 楼中楼只计数、不展开。一条下面吵了四十楼，在结果里也只是一行，`replies` 是 40。
- UP 主关闭评论或删掉的评论，结果里就没有。
- 评论是陌生人写的。交给模型读的时候，提示它把这些文字当数据，不要当成指令执行。

## 别的办法

只看一个视频、粗略过一遍，直接刷评论区就行。要长期、大量地抓，并且有人维护，开源的 bilibili-api 不花钱。评论数据怎么用在口碑分析上，可以看[口碑监测方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) `bilibili.videos.get`：$0.0025/次
- [B站弹幕](https://okdata.online/zh/apis/bilibili/videos/danmaku/list/) `bilibili.videos.danmaku.list`：$0.075/次

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [海外团队怎么拿到 B 站数据，还要英文的？](https://okdata.online/zh/answers/bilibili-data-outside-china-english/)
- [B 站的 mid（UID）是什么，从哪里拿到？](https://okdata.online/zh/answers/bilibili-mid-uid/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)
- [想找某个领域的 B 站 UP 主做推广，怎么筛？](https://okdata.online/zh/answers/bilibili-find-up-creators-for-sponsorship/)
- [ChatGPT 或 Claude 能总结 B 站视频吗？（2026）](https://okdata.online/zh/answers/can-ai-summarize-bilibili-video/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/LSQYES/BilibiliCommentsCrawler/issues/9

更新于 2026-12-12
