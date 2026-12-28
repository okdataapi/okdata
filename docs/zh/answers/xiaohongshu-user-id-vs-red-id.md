网页版：https://okdata.online/zh/answers/xiaohongshu-user-id-vs-red-id/

# 小红书用户 ID 和小红书号有什么区别，接口要哪个？

> 接口要的是主页链接里 24 位十六进制的用户 ID；小红书号是给人看的号，本人能改。手上只有小红书号，用用户搜索把号当关键词搜，就能换出用户 ID（12 月 27 日拿薯队长实测）。

**简短回答：**用 okdata 查小红书账号，要传的是用户 ID：主页链接里 /user/profile/ 后面那 24 位十六进制字符，注册后不再变。小红书号是主页上给人看的号，本人可以改，不能直接当查询参数；手上只有小红书号时，把它当关键词传给小红书用户搜索（$0.035），返回的 id 就是用户 ID，再用博主信息取粉丝、获赞与收藏和笔记数（$0.022）。

接口要的是用户 ID，不是小红书号。拿小红书官方账号「薯队长」举例，2026 年 12 月 27 日实跑：主页昵称下面的小红书号是 `63057689462`，用户 ID 是 `52d8c541b4c4d60e6c867480`，只出现在网页链接 `xiaohongshu.com/user/profile/52d8c541b4c4d60e6c867480` 里。小红书号是给人看的，大家互相推荐时报的就是它，本人还能改。用户 ID 在注册时生成，之后不再变，所以小红书自己的网页接口和各种数据工具认的都是它。投放方案里列的如果全是小红书号，先换成用户 ID 再拉数据，下面第 3 种方法一次调用就能换。

## 对比

| | 用户 ID | 小红书号 |
|---|---|---|
| 长什么样 | `52d8c541b4c4d60e6c867480`（24 位十六进制） | `63057689462`，也可以是自定义字符 |
| 在哪里看到 | 主页网页链接 `/user/profile/` 后面 | 主页昵称下方 |
| 会不会变 | 不会 | 会，本人可以改 |
| 在 okdata 数据里 | 账号的 `id`，笔记的 `author.id` | 用户搜索结果里的 `username` |
| 能不能直接当查询参数 | 能 | 不能，先用用户搜索换成用户 ID |

昵称是第三样东西：随便写、可以重名、也能改。12 月 27 日搜「薯队长」，返回的 20 个账号里有 12 个昵称带「薯队长」，认证过的有 3 个。表格千万别用昵称做主键。

## 怎么拿到用户 ID

1. **从主页链接或分享链接拿。**用 `url=` 传主页网页链接，或 App 里分享按钮复制出来的 xhslink.com 链接，调[小红书博主信息](/zh/apis/xiaohongshu/users/get/)。返回的 `id` 是用户 ID，同时带粉丝、关注、获赞与收藏和笔记数。这一步不保证带小红书号：12 月 27 日按薯队长的主页链接实跑，`username` 是空的。
2. **从他的笔记拿。**[笔记详情](/zh/apis/xiaohongshu/notes/get/)返回的 `author.id` 就是作者的用户 ID。
3. **手上只有小红书号。**把号当关键词传给[小红书用户搜索](/zh/apis/xiaohongshu/users/search/)。12 月 27 日搜 `63057689462`，只返回 1 个账号，就是薯队长，`id` 是 `52d8c541b4c4d60e6c867480`，`username` 正是搜的那个号。这次试的是纯数字的号，自定义字符的号我们还没试过；批量换的时候，用返回的 `username` 和你手上的号对一遍再用。

有了用户 ID，[博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)可以从新到旧列出他发过的笔记。小红书官方达人广场蒲公英里的达人 ID，也就是这个 24 位用户 ID。

## 12 月 27 日实跑结果

| 调用 | 传了什么 | 返回 |
|---|---|---|
| 小红书用户搜索 | `query=薯队长` | 20 个账号，第一个是认证过的薯队长：`id` `52d8c541b4c4d60e6c867480`，`username` `63057689462`，粉丝 8490000 |
| 小红书用户搜索 | `query=63057689462` | 1 个账号，同一个 `id` |
| 小红书博主信息 | 薯队长的主页链接 | 粉丝 8,490,181，关注 1,986，获赞与收藏 15,126,083，笔记 3,064；`username` 为空 |

搜索列表里一万以上的粉丝数是约数，要精确数看博主信息。三次调用一共 $0.092。

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 小红书号换用户 ID（用户搜索） | 1 | $0.035 |
| 用户 ID 或主页链接取账号数据 | 1 | $0.022 |
| 再取最新 20 篇笔记 | 1 | $0.035 |
| 投放方案里 40 个博主只有小红书号，先换 ID 再取账号数据 | 80 | $2.28 |

## 示例

```bash
# 小红书号换用户 ID
curl -G "https://api.okdata.online/v1/xiaohongshu/search/users" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=63057689462'

# 用户 ID 取账号数据，传主页链接也行
curl -G "https://api.okdata.online/v1/xiaohongshu/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=52d8c541b4c4d60e6c867480' \
  --data-urlencode 'fields=id,name,followers,following,likes,posts'
```

存 `id`。小红书号放在旁边方便人看，本人改了号也不影响用 `id` 查。

## 限制

- 博主笔记列表只返回笔记，不带作者的昵称和小红书号：昵称从博主信息取，小红书号从用户搜索取。
- 被封或已注销的账号返回 `not_found`，这次调用照常计费。
- 主页上的“获赞与收藏”到底算的是什么，见[小红书获赞与收藏](/zh/answers/xiaohongshu-likes-and-collects/)；批量查一批博主的粉丝和笔记数，见[小红书博主粉丝数](/zh/answers/xiaohongshu-creator-profile-followers/)。

## 常见问题

**小红书号能直接传给接口吗？** 不能。先用小红书用户搜索把号当关键词搜，拿返回里的 `id`。12 月 27 日用薯队长的号 `63057689462` 试，只返回它一个账号。

**用户 ID 会变吗？** 不会。小红书号和昵称本人都能改，用户 ID 从注册起就不变，表格和数据库都拿它做主键。

**为什么搜索结果里的粉丝数和博主信息里的不一样？** 搜索列表里一万以上的粉丝数是约数，薯队长显示 8490000；博主信息给的是精确数，11 秒后取到的是 8,490,181。

## 用到的接口

- [小红书账号搜索](https://okdata.online/zh/apis/xiaohongshu/users/search/) `xiaohongshu.users.search`：$0.035/次 · 每页约 20 个账号
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [怎么导出一个小红书博主主页的全部笔记？](https://okdata.online/zh/answers/xiaohongshu-export-creator-notes/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

- [XHS-Downloader README: profile and note link formats (/user/profile/作者ID/作品ID)](https://github.com/JoeanAmier/XHS-Downloader) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/xpzouying/xiaohongshu-mcp/pull/729

更新于 2026-12-27
