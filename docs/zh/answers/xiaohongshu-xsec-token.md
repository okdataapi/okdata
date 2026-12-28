网页版：https://okdata.online/zh/answers/xiaohongshu-xsec-token/

# 获取小红书笔记一定要 xsec_token 吗？只有笔记 ID 怎么办？

> 为什么小红书笔记链接和网页接口现在要带 xsec_token，为什么它没法从笔记 ID 算出来，以及只用笔记 ID 或链接就能取到笔记详情的办法。

**简短回答：**走小红书自己的网页接口，基本需要：不带搜索或推荐流里那个 xsec_token 去打开笔记，经常被拒，而且 token 没法从笔记 ID 推算。通过 okdata 只要传笔记 ID 或分享链接，每篇 $0.045 就能拿到笔记详情，token 由我们这边处理。

手上有一张表，是上个月投放的笔记 ID，想刷新一下点赞和收藏数。脚本里直接打开 `xiaohongshu.com/explore/<id>`，要么是空页面，要么提示笔记暂时无法浏览，要么返回 461；可同一篇笔记从 App 里复制出来的链接却能打开。区别就在链接后面的 `xsec_token` 参数。小红书在搜索结果、推荐流和主页里展示每篇笔记时都会附上它，打开笔记时再做校验。它由服务端下发，和你从哪里看到这篇笔记有关，还会过期。没有公式能把笔记 ID 变成有效的 token，所以“怎么通过 note_id 获取 xsec_token”才会在各个爬虫项目的 issue 里反复出现。

## 改成按 ID 或链接取

[小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)接口接受 `id`（24 位笔记 ID）或 `url`（笔记网页链接或 xhslink.com 分享短链），二选一，不需要传 token。返回标题、全文、全部图片或视频、点赞、收藏、评论数、分享数、话题标签和发布时间。

如果你是从关键词出发，[笔记搜索](/zh/apis/xiaohongshu/notes/search/)返回的结果里就有笔记 ID，可以直接拿去调详情。

## 费用

| 要刷新的笔记数 | 调用次数 | 费用 |
|---|---|---|
| 1 | 1 | $0.045 |
| 100 | 100 | $4.50 |
| 1,000 | 1,000 | $45.00 |

如果你只关心某个关键词下排得上的笔记的数据，搜索结果本身就带点赞、收藏和评论数，一次能看约 20 篇。

## Python 示例

```python
import os, requests

ids = ["6650a1b2000000001e00abcd"]
for note_id in ids:
    r = requests.get(
        "https://api.okdata.online/v1/xiaohongshu/get/note",
        headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        params={"id": note_id, "fields": "id,title,metrics.likes,metrics.favorites,metrics.comments"},
        timeout=60,
    )
    print(r.json()["data"]["item"])
```

加上 `view=full` 时，如果小红书给这篇笔记附带了 token，会放在 `ext.xsec_token` 里返回，想拼一个能在浏览器里打开的链接时用得上。

## 注意事项

- 已删除或私密的笔记返回 `not_found`，这次调用照常计费。
- `metrics.views` 为 null，小红书不公开浏览量。
- 笔记详情没有批量接口，每篇一次调用、一次扣费。

## 其他做法

XHS-Downloader、Spider_XHS 这类开源工具接受带 token 的完整链接，用自己的浏览器登录态偶尔下载几篇很好用；但 token 缺失或过期就会失败。如果你手上只有 ID，或者每周都要刷新同一批笔记，按 ID 调用更省事。每周定时刷新的做法见[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [小红书 MCP 部署到云服务器上总是超时，能不能不开浏览器？](https://okdata.online/zh/answers/xiaohongshu-mcp-docker-server-timeout/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/ReaJason/xhs/issues/128
- https://github.com/JoeanAmier/XHS-Downloader/issues/186
- https://github.com/cv-cat/Spider_XHS/issues/97

更新于 2026-11-12
