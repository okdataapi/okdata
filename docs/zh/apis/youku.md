# 优酷 API

> 视频搜索、视频详情和创作者账号。

网页版：https://okdata.online/zh/apis/youku/

4 个接口，每次 $0.007 到 $0.035。地区：中国大陆。不需要优酷账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [优酷视频搜索](https://okdata.online/zh/apis/youku/videos/search/) | `youku.videos.search` | Post[] | $0.035/次 · 每页约 30 条视频 |
| [优酷视频详情](https://okdata.online/zh/apis/youku/videos/get/) | `youku.videos.get` | Post | $0.035/次 |
| [优酷创作者账号](https://okdata.online/zh/apis/youku/users/get/) | `youku.users.get` | Account | $0.035/次 |
| [优酷搜索联想词](https://okdata.online/zh/apis/youku/keywords/related/) | `youku.related.keywords` | KeywordRelated[] | $0.007/次 · 每页约 20 条结果 |

## 适合做什么

- 内容调研: `youku.videos.search`, `youku.videos.get`, `youku.related.keywords`
- 找博主: `youku.users.get`
