网页版：https://okdata.online/zh/answers/xiaohongshu-pgy-creator-data-api/

# 小红书蒲公英的达人数据和报价有 API 吗？

> 小红书蒲公英达人广场对开发者开放了什么，以及怎么用接口读蒲公英达人的报价、粉丝数和阅读中位数。费用和代码。

**简短回答：**小红书没有公开的蒲公英找达人接口，官方途径是用品牌账号登录蒲公英后台。okdata 读的是蒲公英展示给品牌方的达人数据：搜索一次返回 20 个达人和图文、视频笔记报价，$0.045；查一个达人的蒲公英详情 $0.045。

一个护肤品牌的增长团队，把达人管线放在自己搭的内部系统里。每周五有人从蒲公英手动导出搜索结果，再把报价和阅读中位数贴进去，到下一次投放时一半数字已经过期。他们想要的其实不复杂：系统自己按话题搜蒲公英，有人把达人加进项目时，自动拉一份最新报价。

## 小红书官方提供什么

蒲公英是小红书给品牌方下单合作的达人广场。品牌用专业号登录后台，可以搜达人，按类目、报价、粉丝画像筛选，然后下单。小红书开放平台面向商家和认证合作伙伴，处理的是自己店铺和自己投放的数据，没有公开的「搜蒲公英达人」接口。所以数据要进自己的代码，要么从后台手动导，要么走第三方接口。

## 两个接口

- [小红书蒲公英达人搜索](/zh/apis/xiaohongshu/pgy/creators/search/)：按笔记内容（`search_by=notes`，默认）或昵称找达人。可以用 `followers_min`、`followers_max` 限定粉丝区间，用 `type` 只看以图文或以视频为主的达人，按粉丝、互动、阅读或报价排序（`lowest_rate`、`highest_rate`）。每条结果带粉丝数、日常笔记的阅读和互动中位数、内容类目，以及图文笔记和视频笔记的报价（元）。
- [小红书蒲公英达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)：一个达人的蒲公英资料，包括粉丝数、获赞与收藏、阅读和互动中位数、内容标签和特色标签、两种笔记的报价，以及是否开放接单。

蒲公英达人 ID 就是 24 位的小红书用户 ID。如果你已经从[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)里拿到了作者 ID，可以直接查这个人的蒲公英资料。

阅读中位数比看上去更有用。小红书公开笔记不显示浏览量，蒲公英给品牌方看的阅读中位数（返回在 `median_views` 字段）是能拿到的最接近曝光的数字。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 5 个话题各搜一页 | 5 | $0.225 |
| 30 个入围达人查详情 | 30 | $1.35 |
| 合计 | 35 | $1.575 |

搜索结果每多翻一页，就多一次同价调用；从搜索里看 1000 个达人，共 $2.25。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

found = get("/v1/xiaohongshu/search/pgy_creators", query="敏感肌",
            followers_min=10000, followers_max=100000, sort="lowest_rate")["items"]
for c in found[:5]:
    p = get("/v1/xiaohongshu/get/pgy_creator", id=c["id"])["item"]
    video = next((r for r in p["rates"] or [] if r["type"] == "video_note"), None)
    cpm = video and p["median_views"] and round(video["price"] / p["median_views"] * 1000)
    print(p["name"], p["followers"], video and video["price"], "每千次阅读成本:", cpm)
```

## 需要知道的限制

- **报价是刊例价。** 平台服务费和谈下来的折扣，都在蒲公英下单时结算。
- **只有入驻蒲公英的达人才有资料。** 没入驻的达人查不到，这次调用会失败，也照常计费。
- **另外几样各有接口。** 粉丝画像、历史合作笔记和蒲公英的 CPM、CPE 成本不在这两个接口的返回字段里，要单独查：[粉丝画像](/zh/apis/xiaohongshu/pgy/creators/audience/get/) $0.045；[达人笔记](/zh/apis/xiaohongshu/pgy/creators/notes/list/)可以只看合作笔记，带合作品牌，每页 $0.075；[合作成本概览](/zh/apis/xiaohongshu/pgy/creators/costs/metrics/)给预估 CPM、单次互动和单次阅读成本，$0.045。蒲公英对某个达人没展示的字段返回 null，并列在 `meta.unavailable` 里。
- **只读公开数据。** 不登录你的蒲公英账号，不能发消息，也不能下单。

## 其他做法

真正下单还是要在蒲公英后台，签约前要核对的粉丝画像也在那里。蒲公英的官方服务商可以帮你筛人、议价。会员制数据平台不用写代码就能看达人榜单和趋势。蒲公英的数字需要进自己的系统、表格或 Agent 时，接口更合适；通过 [MCP](/zh/mcp/)，Agent 也能直接跑同样的搜索。更多见[找博主](/zh/solutions/creator-discovery/)。

## 用到的接口

- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`：$0.045/次 · 每页约 20 位达人
- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`：$0.045/次
- [小红书蒲公英达人粉丝画像](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`：$0.045/次
- [小红书蒲公英达人笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/notes/list/) `xiaohongshu.pgy.creators.notes.list`：$0.075/次 · 每页约 8 篇笔记
- [小红书蒲公英达人合作成本概览](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/costs/metrics/) `xiaohongshu.pgy.creators.costs.metrics`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [怎么用 API 查小红书博主的粉丝数、获赞与收藏和笔记数？](https://okdata.online/zh/answers/xiaohongshu-creator-profile-followers/)
- [抖音星图还是小红书蒲公英：我需要哪边的达人数据？](https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/)
- [小红书蒲公英达人的图文报价和视频报价是怎么给出的？](https://okdata.online/zh/answers/pgy-creator-price-image-video/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [小红书蒲公英 (official site)](https://pgy.xiaohongshu.com/) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/qiutongxue/oba-live-tool/issues/173

更新于 2026-12-15
