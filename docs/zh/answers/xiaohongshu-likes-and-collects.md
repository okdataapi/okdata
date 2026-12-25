网页版：https://okdata.online/zh/answers/xiaohongshu-likes-and-collects/

# 小红书主页的“获赞与收藏”算的是什么？

> 获赞与收藏是一个合计数：账号笔记收到的点赞加收藏。博主信息接口返回什么、不拆分什么，以及怎么从笔记数据里把两部分算回来。

**简短回答：**它是一个合计：账号所有笔记收到的点赞数加上被收藏的次数。okdata 的小红书博主信息把这个合计值放在 likes 里返回，同时还有粉丝、关注和笔记数，每次 $0.022；它不分别返回点赞和收藏。要拆开，就把博主各篇笔记的 metrics.likes 和 metrics.favorites 加起来。

打开任意一个小红书主页，昵称下面第三个数字写着“获赞与收藏”。它是一个合计：这个账号的笔记一共收到多少赞，加上一共被收藏了多少次。两者加完才显示给你，所以 3.6万 可能是 3 万赞加 6000 收藏，也可能反过来。比较博主时这一点很要紧。很多做投放的人更看重收藏，因为收藏意味着有人想回头再看这篇笔记；合计数很高的博主，收藏率照样可能很低。小红书没有公开这个数字的精确口径。它下发的主页数据里，点赞和收藏是分开的两个数，归在账号的笔记统计下面，加起来正好是页面上显示的那个数。

## 博主信息接口返回什么

[小红书博主信息](/zh/apis/xiaohongshu/users/get/)接受用户 ID、主页链接或 xhslink.com 分享链接，返回：

| 字段 | 含义 |
|---|---|
| `likes` | 获赞与收藏的合计 |
| `followers` | 粉丝 |
| `following` | 关注 |
| `posts` | 发布的笔记数 |
| `username` | 小红书号 |
| `bio`、`verified` | 简介和官方认证标识 |
| `ext.ip_location` | 主页显示的 IP 属地（需要 `view=full`） |

主页层面没有单独的点赞字段，也没有单独的收藏字段。如果小红书下发的是 1.2万 这样的取整显示值，返回的就是 12000，所以大号的数字要当作近似值看。

## 把两部分算回来

每篇笔记都有自己的数据：[博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)从新到旧返回每篇的 `metrics.likes` 和 `metrics.favorites`（收藏）。把拿到的几页加起来就行。几百篇笔记的账号，基本能还原出比例；历史笔记很多的大号，取最近 60 或 100 篇算出的收藏比例，更能反映博主现在的状态，这通常也正是你想要的。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 主页数据，含合计值 | 1 | $0.022 |
| 最近 100 篇笔记的点赞和收藏 | 5 | $0.175 |
| 20 个博主，各查主页加 5 页笔记 | 120 | $3.94 |

## 示例

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
user_id = "5f2b7c1e0000000001006a3d"

profile = requests.get(API + "/v1/xiaohongshu/get/user", headers=H, timeout=60,
                       params={"id": user_id}).json()["data"]["item"]
likes = saves = 0
cursor = None
for _ in range(5):                                   # 最近约 100 篇
    params = {"id": user_id, **({"cursor": cursor} if cursor else {})}
    body = requests.get(API + "/v1/xiaohongshu/list/user_notes", headers=H,
                        params=params, timeout=60).json()
    for n in body["data"]["items"]:
        likes += n["metrics"]["likes"] or 0
        saves += n["metrics"]["favorites"] or 0
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]
print("获赞与收藏：", profile["likes"], "| 最近笔记点赞：", likes, "收藏：", saves)
```

## 限制

- 你自己加出来的数只覆盖读到的那些笔记，而已删除或隐藏的笔记对合计有什么影响，小红书没有说明，所以两边很少完全对得上。
- 小红书官方达人广场蒲公英上也显示同样的合计值，okdata 在[蒲公英达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)里以 `ext.likes_and_saves` 返回。
- 批量查一批博主的粉丝数，见[小红书博主粉丝数](/zh/answers/xiaohongshu-creator-profile-followers/)；查询要用哪个 ID，见[用户 ID 和小红书号](/zh/answers/xiaohongshu-user-id-vs-red-id/)。

## 用到的接口

- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [怎么用 API 查小红书博主的粉丝数、获赞与收藏和笔记数？](https://okdata.online/zh/answers/xiaohongshu-creator-profile-followers/)
- [怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报？](https://okdata.online/zh/answers/ai-competitor-daily-report/)
- [怎么导出一个小红书博主主页的全部笔记？](https://okdata.online/zh/answers/xiaohongshu-export-creator-notes/)
- [小红书用户 ID 和小红书号有什么区别，接口要哪个？](https://okdata.online/zh/answers/xiaohongshu-user-id-vs-red-id/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [Xiaohongshu user stats: stats.likes looks like the 获赞与收藏 total, and note counts can be rounded (catbus issue #7)](https://github.com/cv-cat/catbus/issues/7) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/cv-cat/catbus/issues/7

更新于 2026-11-12
