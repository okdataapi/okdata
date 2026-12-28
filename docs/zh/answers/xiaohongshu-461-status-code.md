网页版：https://okdata.online/zh/answers/xiaohongshu-461-status-code/

# 小红书爬虫返回 461 是什么原因？还能怎么拿到数据？

> 小红书接口返回 461 对 MediaCrawler 等爬虫意味着什么，为什么换 Cookie、换代理只能拖一阵，以及不用账号拿公开笔记的办法。

**简短回答：**461 是小红书风控拒绝了它判定为机器的请求，通常和你登录的账号、IP 绑定在一起。同样的公开笔记可以通过 okdata 获取，完全不需要小红书账号：搜索每页约 20 篇，$0.045 一次；笔记详情每篇 $0.045。

用 MediaCrawler 或者自己写的脚本按关键词抓小红书，跑了二十分钟还好好的，接着每个请求都返回 HTTP 461，有时还弹滑块验证码。这就是小红书的风控。它会给每个请求打分，看签名、账号 Cookie、IP 和请求节奏，分数一低就不再给这个账号返回数据。等几个小时、放慢速度或者换个号，能恢复一阵子，但量一上来很快又会被拦。对公开笔记来说，长久的解决办法是不再用自己的账号发请求。

## 不用自己的账号拿笔记

如果你要的是公开笔记，不涉及登录后才能看的内容，可以交给 API 去取。用 okdata 时，你的代码根本不直接访问小红书，所以没有要刷新的 Cookie，没有要重新逆向的 x-s 签名，也没有会被风控的个人账号。

- [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)：输入关键词，每页约 20 篇，带点赞、收藏、评论数和作者。
- [小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)：按笔记 ID 或链接取一篇笔记的全文、全部图片和各项数据。

## 一个常见任务要花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一个关键词抓 200 篇 | 搜索 10 页 | $0.45 |
| 其中 50 篇取全文 | 详情 50 次 | $2.25 |
| 合计 | 60 次 | $2.70 |

平台哪天不稳定，请求到了平台的失败调用也照常计费，每次重试又是一次新的调用，所以别无限重试。

## 调用示例

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营 装备' \
  --data-urlencode 'sort=latest'
```

翻下一页时，把返回里的 `page.next_cursor` 作为 `cursor` 传回去。调用太快会收到 429 和 `retry_after_seconds`，不会出现 461；所有错误码见[错误码说明](/zh/docs/errors/)。

## 需要知道的限制

- 只有公开数据。私密或已删除的笔记返回 `not_found`，这次调用照常计费。
- 小红书前台不展示浏览量，所以 `metrics.views` 是 null，`meta.unavailable` 里会注明是平台不提供。
- 搜索结果里有作者，但没有作者粉丝数。要粉丝数请调[博主信息](/zh/apis/xiaohongshu/users/get/)接口。

## 什么时候继续用爬虫更合适

MediaCrawler 免费开源。如果一周只抓几百篇，在自己电脑上跑，能接受扫码登录、偶尔手动过滑块、遇到 461 就停一停，那它更划算。如果任务要每天无人值守地跑，按次付费通常比花时间养号、换代理便宜。完整的关键词调研流程可以看[内容调研方案](/zh/solutions/content-research/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次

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

- https://github.com/cv-cat/Spider_XHS/issues/99
- https://github.com/ReaJason/xhs/issues/105

更新于 2026-11-12
