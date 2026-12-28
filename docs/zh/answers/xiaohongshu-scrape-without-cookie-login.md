网页版：https://okdata.online/zh/answers/xiaohongshu-scrape-without-cookie-login/

# 不想每天扫码、换 Cookie，怎么定时采集小红书数据？

> 小红书爬虫依赖会过期的登录 Cookie，续期还得扫码。怎样只靠一个 API key 在服务器上定时跑小红书采集任务。

**简短回答：**换成不依赖你登录态的 API。用 okdata 时，定时任务只带一个 API key，没有会过期的 Cookie，也不用扫码；每天按关键词拉 3 页搜索结果是 $0.135，博主最新笔记每页 $0.035。

大多数小红书采集工具的流程是：打开浏览器，用手机扫码登录，保存 Cookie，开跑。周二下午在自己电脑上跑一次没问题，可一旦要每天早上 7 点在服务器上自动跑，问题就来了：Cookie 过几天就失效，续期得有人拿手机扫码；有时扫码成功后工具还提示没有登录信息；有的账号搜几次就被踢下线。现在甚至专门有插件只为了帮你自动续 Cookie。让任务改用 API key 而不是登录态来跑，Cookie 和扫码就都不需要了。

## 改成用 key 跑

用 okdata 时，服务器上只要在环境变量里放一个 API key。key 不会自己过期，也不需要浏览器和手机，任务可以放在 cron、GitHub Actions 或者云函数里。

- [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)：某个关键词下的新笔记，用 `sort=latest`。
- [小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)：某个博主的笔记，从新到旧，每页约 20 篇。

## 每日任务的账单

| 每日任务 | 调用次数 | 每天 | 30 天 |
|---|---|---|---|
| 1 个关键词，翻 3 页 | 3 | $0.135 | $4.05 |
| 5 个博主，各取第一页 | 5 | $0.175 | $5.25 |

## 可以直接放进 cron 的脚本

```python
# 0 7 * * *  python3 xhs_daily.py >> xhs.csv
import csv, os, sys, requests

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/search/notes",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "露营 装备", "sort": "latest", "fields": "id,title,published_at,metrics.likes,url"},
    timeout=60,
)
r.raise_for_status()
out = csv.writer(sys.stdout)
for n in r.json()["data"]["items"]:
    out.writerow([n["id"], n["title"], n["published_at"], n["metrics"]["likes"], n["url"]])
```

调用失败时，返回里会说明是否扣费以及要不要重试：请求到了平台的失败照常计费，参数错误这类被拦下的不扣。响应头里的 `X-RateLimit-Remaining` 可以告诉循环什么时候该放慢。详见[错误码说明](/zh/docs/errors/)。

## 拿不到的部分

- 需要登录的数据：你自己的首页推荐、收藏、私密笔记和私信。
- 浏览量。小红书前台从不公开，`metrics.views` 为 null。
- 博主笔记列表里的博主昵称。列表对应的就是你传入的那个账号，需要昵称时调一次[博主信息](/zh/apis/xiaohongshu/users/get/)即可。

## 什么时候还是该登录

如果你运营的是自己的品牌号，想看它的私有数据分析，小红书创作中心和官方开放平台才是正路，这些本来就要你登录。定时采集公开笔记的话，管一个 key 比管 Cookie 省事得多。每天跑关键词的具体做法可以看[趋势研究方案](/zh/solutions/trend-research/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书开放平台有哪些接口？谁能申请？保证金和限流是多少？](https://okdata.online/zh/answers/xiaohongshu-open-platform-api/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [小红书笔记看点赞还是看收藏？哪个更能看出用户想买](https://okdata.online/zh/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/ReaJason/xhs/issues/150

更新于 2026-11-12
