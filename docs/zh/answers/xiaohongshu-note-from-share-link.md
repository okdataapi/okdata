网页版：https://okdata.online/zh/answers/xiaohongshu-note-from-share-link/

# 小红书分享链接（xhslink.com）怎么解析成笔记数据？

> xhslink.com（也有 xhslink.cn）是小红书 App 分享笔记、主页时生成的短链接，打开会跳到 xiaohongshu.com 上对应的页面；只跳到首页，多半是短链抄错了或已失效。想要数据，把短链传进去，拿回笔记 ID、全文、点赞、收藏和评论数。

**简短回答：**xhslink.com 是小红书 App 分享笔记或主页时生成的短链接（也有 xhslink.cn），本身没有内容，打开后跳到 xiaohongshu.com 上对应的笔记页或主页；只跳到小红书首页的，多半是短链复制不全、抄错了，或者已经失效。要把它变成数据，把链接作为 url 传给 okdata 的小红书笔记详情接口，短链会自动解析，每篇 $0.045，返回笔记 ID、标题、全文、图片、点赞、收藏和评论数。

博主交稿时发来的往往是 App 里的分享口令：一段文字，带标题、表情，中间夹着一个 `http://xhslink.com/...` 链接。你想把每篇整理成一行，有笔记 ID，也有当天的数据。短链要经过小红书跳转，很多下载工具在这一步就失败了，尤其是新的 `xhslink.com/o/...` 移动端链接，或者跳转时 Cookie 没带过去。笔记详情接口直接接受短链，返回笔记 ID 和各项数据。

## xhslink.com 是什么

xhslink.com 是小红书 App 分享时用的短链域名，也有用 xhslink.cn 的，路径常见 `/a/`、`/m/`、`/o/` 几种，后面那段字母和数字是分享码，不是笔记 ID。在 App 里分享一篇笔记或一个主页，复制出来的是一段带标题的文字，里面夹着一个 `http://xhslink.com/...` 链接，打开后会跳转到 `xiaohongshu.com` 上对应的笔记页或主页。这个域名本身没有内容，跳转后网址里 `/discovery/item/` 或 `/explore/` 后面那串 24 位的 ID 才是各种工具要用的，后面通常还跟着一个 `xsec_token` 参数。

在电脑浏览器里打开短链，看到的是小红书网页版，有时要先登录才能看全；地址栏里的笔记 ID 照样能用。

## 打开后只跳到小红书首页？

短链没有跳到某篇笔记，而是落在 `www.xiaohongshu.com` 首页，说明小红书没认出这个短链。我们 12 月 10 日对比过：能用的短链，不管用电脑还是手机打开，都直接跳到 `/discovery/item/<笔记ID>?…&xsec_token=…`，十月底分享的一条 xhslink.cn 短链也照样能跳；把其中一条的最后一个字母改掉、删掉最后一位、改成小写，或者在后面带上「，复制」几个字，都只到首页。所以先查两处：

1. **短链是不是完整、原样**：从分享口令里复制时，最容易少掉最后一两位，或者把后面的中文、标点一起带上。`/o/` 后面那段分享码区分大小写，要原样保留。用代码提取时，只匹配字母、数字和网址里的符号，别把后面的中文和标点算进去，下面示例里的正则就是这么写的。
2. **笔记还在不在**：笔记被删除、设成仅自己可见，或者这个分享链接本身已经失效，打开也只到首页。

这种短链跳不到笔记上，也就拿不到笔记 ID，工具和接口都取不到这篇笔记，过一会儿再试也一样。只能请对方重新分享一次，或者直接要笔记的完整链接（`xiaohongshu.com/explore/` 加 24 位 ID）。

## 一个链接一次调用

[小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)的 `url` 参数可以是：

- xhslink.com 短链，路径不限；
- `xiaohongshu.com/explore/<id>` 或 `/discovery/item/<id>` 网页链接，带不带后面的查询参数都行。

短链由我们这边解析。返回里有笔记 `id`（存下来，之后可以直接用 ID 调）、标题、全文、图片链接、发布时间、点赞、收藏、评论和分享数、话题标签和作者。

12 月 10 日实测：一篇前一天发布的图文笔记，传它的 `xhslink.com/o/` 短链，一次调用拿回 24 位笔记 ID、`type: image`、发布时间，以及点赞 14、收藏 3、评论 1；`metrics.views` 为 null。

## 费用

| 链接数 | 调用次数 | 费用 |
|---|---|---|
| 1 | 1 | $0.045 |
| 40 篇投放笔记 | 40 | $1.80 |
| 40 篇，每周查一次，查 8 周 | 320 | $14.40 |

## 从分享口令到数据

```python
import os, re, requests

share = "【某品牌新品】超好用！ http://xhslink.com/a/AbCdEf 复制本条信息，打开小红书App查看"
link = re.search(r"https?://[A-Za-z0-9./?=&%_+-]+", share).group(0)

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/note",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": link, "fields": "id,title,published_at,metrics"},
    timeout=60,
)
print(r.json()["data"]["item"])
```

如果传入的 xiaohongshu.com 链接不是笔记页，会返回 `invalid_params`，并用一句话说明原因。

## 容易踩的坑

- `id` 和 `url` 只传一个，别同时传。
- 博主主页的分享链接不是笔记。主页链接请交给[博主信息](/zh/apis/xiaohongshu/users/get/)接口，它同样接受 xhslink.com 短链。
- 已删除或设为私密的笔记返回 `not_found`。投放笔记被博主悄悄下掉，往往就是这样发现的。
- 小红书不公开浏览量，`metrics.views` 为 null。

## 其他办法

如果你要的是把图片、视频文件存到本地，XHS-Downloader 一类工具配合自己的浏览器登录态就能做得很好。只有几个链接的话，在 App 里打开记一下数字也行。要在几周里持续跟踪大量投放笔记，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)，用的是同一个接口，只是定时去跑。

## 用到的接口

- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [小红书低粉爆文怎么找？有没有每天更新的榜单？](https://okdata.online/zh/answers/xiaohongshu-low-follower-viral-notes/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [怎么导出一个小红书博主主页的全部笔记？](https://okdata.online/zh/answers/xiaohongshu-export-creator-notes/)
- [投放结束后，怎么批量收集小红书笔记的点赞、收藏和评论数？](https://okdata.online/zh/answers/xiaohongshu-note-metrics-after-campaign/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-10）：

- https://github.com/JoeanAmier/XHS-Downloader/issues/449
- https://github.com/JoeanAmier/XHS-Downloader/issues/495
- https://github.com/JoeanAmier/XHS-Downloader/issues/174
- https://github.com/Gniy7Ga/dsh-reverie/issues/1

更新于 2026-12-10
