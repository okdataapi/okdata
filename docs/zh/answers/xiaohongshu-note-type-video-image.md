网页版：https://okdata.online/zh/answers/xiaohongshu-note-type-video-image/

# 怎么区分小红书的视频笔记和图文笔记？

> 小红书视频笔记和图文笔记的链接长得一样。看 type 字段，或者搜索时用 type=video、type=image 过滤，并了解两种笔记各返回什么：一种是全部图片，一种只有封面。

**简短回答：**从链接看不出来，两种笔记都是同一个 /explore/<id> 地址。要看 type 字段：okdata 返回的每篇笔记都标了 video 或 image；或者小红书笔记搜索时加 type=video 或 type=image 过滤，每页 $0.045。笔记详情（$0.045）对图文笔记给出全部图片，对视频笔记只给封面。

小红书笔记分两种。图文笔记是一组可以左右滑的图片，加标题和正文，小红书自己的数据里把它叫作 normal 笔记；视频笔记是一段视频，加标题和正文。在 App 里一眼就能分清，到了数据里却很容易漏掉：两种都打开 `xiaohongshu.com/explore/<24 位 ID>`，点赞、收藏、评论这些数一样都有，而且两种都带图片，因为视频笔记有封面。“下载笔记全部图片”的代码碰到视频笔记，会悄悄只存下一张封面；比较图文和视频效果的分析，如果从没把两种分开，结论也是错的。解决办法是读笔记类型，每篇笔记都带着。

## 类型在哪里

| 位置 | 图文笔记 | 视频笔记 |
|---|---|---|
| 链接 | `/explore/<id>` | `/explore/<id>`（没有区别） |
| okdata 数据里的 `type` | `image` | `video` |
| `images` | 全部图片，取能拿到的最大尺寸 | 只有封面 |
| 视频文件地址 | 不适用 | 不返回 |
| 点赞、收藏、评论、分享 | 有 | 有 |
| `metrics.views` | null | null |

## 三种区分办法

1. **搜索时过滤。**[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)支持 `type=video` 或 `type=image`（默认 `all`），和 App 搜索筛选里“视频”“图文”的选项一致。某个关键词只要一种时用它。
2. **单篇笔记看 `type`。**[笔记详情](/zh/apis/xiaohongshu/notes/get/)对单个 ID 或链接返回 `type`。
3. **博主笔记列表里看 `type`。**[博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)每篇都带 `type`，下 brief 之前就能算出这个博主的内容构成，比如七成是图文。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 某个关键词的一页视频笔记 | 1 | $0.045 |
| 同一个词两种类型各翻 5 页 | 10 | $0.45 |
| 博主最近 20 篇笔记及类型 | 1 | $0.035 |

## 示例：同一个关键词下比较图文和视频

```python
import os, statistics, requests

URL = "https://api.okdata.online/v1/xiaohongshu/search/notes"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

for kind in ["image", "video"]:
    body = requests.get(URL, headers=H, timeout=60,
                        params={"query": "防晒霜 推荐", "type": kind, "sort": "popular",
                                "fields": "id,type,metrics.likes,metrics.favorites"}).json()
    notes = body["data"]["items"]
    saves = [n["metrics"]["favorites"] or 0 for n in notes]
    print(kind, len(notes), "篇，收藏中位数：", statistics.median(saves) if saves else None)
```

## 限制

- 不返回视频文件地址。视频笔记在 `images` 里给封面，视频本身拿不到。
- `type` 说的是笔记，不是博主。要找以某一种内容为主的博主，蒲公英达人搜索有自己的 `type` 筛选，见[蒲公英图文和视频笔记报价](/zh/answers/pgy-creator-price-image-video/)。
- 两种笔记的数据字段相同，比较时看收藏和评论，没有播放量。图文笔记的全部原图怎么下载，见[小红书笔记图片](/zh/answers/xiaohongshu-note-images-api/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书笔记看点赞还是看收藏？哪个更能看出用户想买](https://okdata.online/zh/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [怎么批量获取小红书笔记里的全部原图？](https://okdata.online/zh/answers/xiaohongshu-note-images-api/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [Spider_XHS: download code branches on the note type 'video' (issue #3)](https://github.com/cv-cat/Spider_XHS/issues/3) (读取于 2026-11-12)
- [XHS-Downloader README: separate switches for image (图文/图集) and video works](https://github.com/JoeanAmier/XHS-Downloader) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/cv-cat/Spider_XHS/issues/3
- https://github.com/JoeanAmier/XHS-Downloader/issues/441

更新于 2026-11-12
