网页版：https://okdata.online/zh/answers/xiaohongshu-note-id/

# 小红书笔记 ID 是什么，在链接里哪一段？

> 小红书笔记 ID 是 24 位十六进制字符，在笔记链接 /explore/ 或 /discovery/item/ 后面。怎么认出它、常和什么搞混，ID 无法读取或链接打不开时先查哪几处，以及接口怎么用它。

**简短回答：**就是笔记链接里 /explore/ 或 /discovery/item/ 后面、?xsec_token 前面那串 24 位十六进制字符。okdata 的小红书笔记详情可以直接传这个 ID 或整条链接，每次 $0.045，返回的笔记 id 就是它；笔记搜索每次 $0.045，一页约 20 篇，都带 ID。

每篇小红书笔记都有一个正好 24 位的 ID，只由数字和 a 到 f 的字母组成，比如 `66f3c1a8000000002c03e5b7`。它是笔记链接里唯一不变的部分：问号后面的 `xsec_token` 每次访问都重新发放、会过期，xhslink.com 短链里的分享码要跳转后才有意义，而这 24 位只要笔记还在就一直不变。所以表格和数据库里应该存它；大家贴来的链接五花八门时，要提取的也是它。

## 在各种链接里的位置

| 链接 | 笔记 ID 是 |
|---|---|
| `xiaohongshu.com/explore/66f3c1a8000000002c03e5b7?xsec_token=AB…` | `/explore/` 后面那段 |
| `xiaohongshu.com/discovery/item/66f3c1a8000000002c03e5b7` | `/discovery/item/` 后面那段 |
| `xiaohongshu.com/user/profile/5f2b7c1e0000000001006a3d/66f3c1a8000000002c03e5b7` | 最后一段；前一段是作者的用户 ID |
| `xhslink.com/a/Hk3pQx2Lm9` | 看不到，短链要先跳转 |

前三种可以用这个正则：`/(?:explore|discovery/item|user/profile/[0-9a-f]{24})/([0-9a-f]{24})`。

## 容易和什么搞混

- **用户 ID** 也是 24 位十六进制。`/user/profile/` 链接里第一段 24 位是账号，不是笔记。
- **评论 ID** 长得也一样。表格里每一列都标清楚。
- **xsec_token** 是一长串令牌，不属于 ID，见[要不要 xsec_token](/zh/answers/xiaohongshu-xsec-token/)。

还有一个特性：前 8 位按十六进制读，是一个 Unix 时间戳。我们核对过的笔记里，它都和发布时间对得上（`66f3c1a8` 是 2024 年 9 月下旬）。小红书没有公开说明这一点，所以报表里用 `published_at`，这个技巧只用来快速排个序。

## ID 无法读取、链接打不开时先查这几处

1. **长度和字符**：笔记 ID 正好 24 位，只有数字 0–9 和小写字母 a–f。复制时多了空格或换行、少了一位，或者把 `?xsec_token=` 后面的内容一起带上了，都读不出来。只取问号前面那 24 位。
2. **是不是拿错了 ID**：`/user/profile/` 后面紧跟的第一段 24 位是账号，不是笔记；`xhslink.com/a/…` 里那几个字母是分享码，要先跳转成完整链接，才看得到笔记 ID。
3. **笔记还在不在**：笔记被删除，或者作者设成了仅自己可见，网页和接口都读不到，接口返回 `not_found`。
4. **ID 没错，只是网页打不开**：在浏览器里直接打开 `xiaohongshu.com/explore/<ID>`、不带 `xsec_token` 时，网页经常不让看，会跳到登录页或提示无法浏览。这不说明 ID 错了。按 ID 调接口取详情不需要令牌，见下一节。

## 接口怎么收、怎么返回

[小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)可以传 `id=66f3c1a8000000002c03e5b7`，也可以用 `url=` 传 `/explore/`、`/discovery/item/` 或 xhslink.com 链接。`/user/profile/<用户>/<笔记>` 这种链接，把最后一段作为 `id` 传。不需要令牌。返回 `id`、规范链接 `url`（`/explore/<id>`）、`type`（`image` 或 `video`）、标题、正文、图片、点赞、收藏、评论、分享和话题；加 `view=full` 时，`ext.xsec_token` 里是小红书附带的令牌（有的话）。[笔记搜索](/zh/apis/xiaohongshu/notes/search/)的每条结果也带同样的 `id`。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一个 ID 或链接换完整笔记 | 1 | $0.045 |
| 上个月投放的 250 个笔记 ID | 250 | $11.25 |
| 一页搜索结果，带笔记 ID 和数据 | 1 | $0.045 |

## 示例

```python
import os, re, requests

links = ["https://www.xiaohongshu.com/discovery/item/66f3c1a8000000002c03e5b7?source=webshare"]
pattern = re.compile(r"/(?:explore|discovery/item|user/profile/[0-9a-f]{24})/([0-9a-f]{24})")
for link in links:
    note_id = pattern.search(link).group(1)
    r = requests.get("https://api.okdata.online/v1/xiaohongshu/get/note",
                     headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
                     params={"id": note_id, "fields": "id,type,title,published_at,metrics.likes"},
                     timeout=60)
    print(r.json()["data"]["item"])
```

## 限制

- 已删除或私密的笔记返回 `not_found`，这次调用照常计费。
- `metrics.views` 为 null，小红书不公开浏览量。
- 一次调用一篇笔记，没有批量详情接口。整段分享文案怎么处理，见[小红书分享链接转笔记数据](/zh/answers/xiaohongshu-note-from-share-link/)。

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

- [XHS-Downloader README: supported link formats (/explore/, /discovery/item/, /user/profile/…/…, xhslink.com)](https://github.com/JoeanAmier/XHS-Downloader) (读取于 2026-11-12)
- [Knowing the note ID, how to get xsec_token? (XHS-Downloader issue #397)](https://github.com/JoeanAmier/XHS-Downloader/issues/397) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/JoeanAmier/XHS-Downloader/issues/397
- https://github.com/ReaJason/xhs/issues/107

更新于 2026-12-10
