网页版：https://okdata.online/zh/answers/xiaohongshu-note-images-api/

# 怎么批量获取小红书笔记里的全部原图？

> 通过 API 按笔记 ID 或链接拿到小红书笔记的全部图片链接，用几行 Python 下载下来，并说明返回里不包含哪些内容。

**简短回答：**用笔记 ID 或链接调 okdata 的小红书笔记详情接口，images 字段按顺序列出笔记里的每一张图，用的是小红书提供的最大尺寸，同时附带正文和互动数据，每篇 $0.045。下载图片文件只是普通的 HTTP 请求；100 篇笔记共 $4.50。

设计团队想做一块灵感板：把“小户型收纳”下收藏最多的 100 篇笔记的图全部按顺序收进来，配上文案，看看什么样的布局最受欢迎。截图会糊，顺序也会乱；在 App 里一张张保存，几个小时就过去了。笔记详情会按顺序返回每张图片的链接，所以每篇一次调用，再加上下载就行。

## 用哪个接口

[小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)接受 `id` 或 `url`。返回的 `images` 数组按博主发布时的顺序列出全部图片，取的是能拿到的最大尺寸。同一个返回里还有标题、全文、话题标签、发布时间、点赞、收藏和评论数，灵感板上可以一并写明每篇入选的理由。

先确定要哪些笔记：

- 用[笔记搜索](/zh/apis/xiaohongshu/notes/search/)，`sort=popular`；
- 或者用[博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)取某个博主主页上的笔记。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 找 100 篇热门笔记 | 搜索 5 页 | $0.225 |
| 100 篇的图片和正文 | 100 | $4.50 |
| 合计 | 105 | $4.725 |

下载图片文件本身不是 API 调用，我们这边不收费。

## Python 示例

```python
import os, pathlib, requests

API = "https://api.okdata.online/v1/xiaohongshu/get/note"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

note = requests.get(API, headers=HEAD, params={"id": "6650a1b2000000001e00abcd"}, timeout=60).json()["data"]["item"]
folder = pathlib.Path(note["id"]); folder.mkdir(exist_ok=True)
for i, src in enumerate(note["images"] or [], 1):
    (folder / f"{i:02d}.jpg").write_bytes(requests.get(src, timeout=60).content)
(folder / "caption.txt").write_text(f"{note['title']}\n\n{note['text']}", encoding="utf-8")
```

拿到链接后尽快下载：图片链接来自小红书的 CDN，本来就不是永久地址。

## 不包含的内容

- 视频笔记的视频文件。视频笔记返回正文、互动数据和小红书给出的图片列表，一般是封面。要保存视频，用下载工具更合适。
- 评论区里的图片。
- 私密笔记的任何内容，返回 `not_found`，这次调用照常计费。

## 版权和其他办法

图片的版权属于博主。做内部研究的灵感板是一回事，拿去再发布是另一回事，需要取得授权。XHS-Downloader 和它的浏览器脚本可以用你自己的登录态保存图片和视频，适合偶尔下载几篇。如果是跨大量笔记做研究，[内容调研方案](/zh/solutions/content-research/)讲了取数之前怎么挑笔记。

## 用到的接口

- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书笔记看点赞还是看收藏？哪个更能看出用户想买](https://okdata.online/zh/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [怎么区分小红书的视频笔记和图文笔记？](https://okdata.online/zh/answers/xiaohongshu-note-type-video-image/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/JoeanAmier/XHS-Downloader/issues/189
- https://github.com/JoeanAmier/XHS-Downloader/issues/186

更新于 2026-11-12
