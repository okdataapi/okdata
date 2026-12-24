# 爱奇艺 API

> 国内长视频平台：视频搜索，带热度、点赞和评论；分类热榜，带每部作品的热度。

网页版：https://okdata.online/zh/apis/iqiyi/

4 个接口，每次 $0.0035 到 $0.045。地区：中国大陆。不需要爱奇艺账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [爱奇艺视频搜索](https://okdata.online/zh/apis/iqiyi/videos/search/) | `iqiyi.videos.search` | Post[] | $0.0035/次 · 每页约 20 条视频 |
| [爱奇艺国际版片库搜索](https://okdata.online/zh/apis/iqiyi/titles/search/) | `iqiyi.search.titles` | MediaTitle[] | $0.0035/次 · 每页约 10 条结果 |
| [爱奇艺视频详情](https://okdata.online/zh/apis/iqiyi/videos/get/) | `iqiyi.get.video` | Post | $0.0035/次 |
| [爱奇艺分类热榜](https://okdata.online/zh/apis/iqiyi/titles/trending/) | `iqiyi.trending.titles` | MediaTitle[] | $0.045/次 · 每页约 20 条结果 |

## 适合做什么

- 内容调研: `iqiyi.videos.search`, `iqiyi.search.titles`, `iqiyi.get.video`, `iqiyi.trending.titles`
- 热点研究: `iqiyi.trending.titles`
