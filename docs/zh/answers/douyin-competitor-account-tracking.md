网页版：https://okdata.online/zh/answers/douyin-competitor-account-tracking/

# 怎么每天跟踪竞品的抖音账号？

> 每天检查一次抖音竞品账号：新视频一发出来就知道、每条视频第一周的表现、粉丝变化。几个账号的配置、代码和费用。

**简短回答：**每天从 okdata 取一次每个竞品的作品列表第一页和账号信息：没见过的视频 ID 就是新发布的，同一页还会刷新最近 20 条视频的点赞和评论。每个账号每天 $0.005，10 个竞品跑 30 天共 $1.50。

市场负责人希望每周一早上，就十个竞品品牌的抖音账号回答三个问题：他们发了什么，哪条爆了，粉丝涨得是不是比我们快？手动看十个主页，会漏掉发了又删的视频，也拿不到可以逐周对比的数字。每天存一次快照，三个问题都能回答。每天取一次每个竞品的最新作品和账号信息，就足够攒出这份快照。

## 每天的流程

1. 对每个竞品调[账号作品列表](/zh/apis/douyin/users/videos/list/)，只取第一页（`id` 用对方的 sec_uid）。返回最新 20 条视频，带点赞、评论、分享和收藏。
2. 之前没存过的视频 ID 就是新发布的，记下第一次看到它的时间。
3. 已经存过的视频，同一页给出了今天的数字。每条视频每天存一行，第一周的增长曲线就自然有了。
4. 每天调一次[账号信息](/zh/apis/douyin/users/get/)，记录粉丝数、获赞总数和作品数。

如果某个竞品一天发的视频超过 20 条，只给它多取一页，其他账号不需要。

## 费用

| 方案 | 每天调用 | 每天 | 30 天 |
|---|---|---|---|
| 1 个账号 | 2 | $0.005 | $0.15 |
| 10 个账号 | 20 | $0.05 | $1.50 |
| 另外给每条爆款取 2 页评论（假设每周 3 条） | — | — | $0.06 |

## 脚本

```python
import os, json, requests, datetime as dt

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
rivals = {"BrandA": "MS4wLjABAAAA...", "BrandB": "MS4wLjABAAAA..."}
today = dt.date.today().isoformat()

with open("douyin_rivals.jsonl", "a", encoding="utf-8") as out:
    for name, sec_uid in rivals.items():
        prof = requests.get(API + "/v1/douyin/get/user", headers=HEAD, params={"id": sec_uid}, timeout=60).json()["data"]["item"]
        vids = requests.get(API + "/v1/douyin/list/user_videos", headers=HEAD, params={"id": sec_uid}, timeout=60).json()["data"]["items"]
        out.write(json.dumps({"date": today, "brand": name, "followers": prof["followers"],
                              "videos": [{"id": v["id"], "at": v["published_at"], **v["metrics"]} for v in vids]}, ensure_ascii=False) + "\n")
```

把 JSONL 导进表格或 notebook，按日期做差就行。

## 要记住的几点

- 没有播放量：抖音不公开别的账号视频的播放数。用点赞、评论、分享和收藏来比。
- 两天之间从列表里消失的视频，是被删了或设成私密了。你的快照就是仅存的记录。
- 置顶视频可能一直排在最前面；判断新视频看 `published_at`，别看位置。
- 粉丝历史只能从你开始记录那天算起。

## 其他选择

付费的抖音数据分析平台能用看板跟踪竞品账号，历史数据也比你自己记录的久，适合想要现成视图的团队。只盯两三个账号的话，每周手动看一次也行。覆盖抖音、小红书等平台的完整做法，见[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/Ishning/astrbot_plugin_parserurl/pull/36
- https://github.com/linwenqiang/ai-workbench-3/issues/5

更新于 2026-11-12
