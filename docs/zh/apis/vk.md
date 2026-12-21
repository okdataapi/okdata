# VK API

> 俄罗斯最大的社交网络：公开社区的资料（订阅数）和社区墙上的最新帖子。

网页版：https://okdata.online/zh/apis/vk/

3 个接口，每次 $0.0025 到 $0.035。地区：海外。不需要VK账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [VK 社区资料](https://okdata.online/zh/apis/vk/communities/get/) | `vk.get.community` | Community | $0.0025/次 |
| [VK 社区帖子](https://okdata.online/zh/apis/vk/communities/posts/list/) | `vk.list.community_posts` | Post[] | $0.028/次 · 每页约 10 条帖子 |
| [VK 视频搜索](https://okdata.online/zh/apis/vk/videos/search/) | `vk.search.videos` | Post[] | $0.035/次 · 每页约 10 条视频 |

## 适合做什么

- 竞品监控: `vk.get.community`, `vk.list.community_posts`
- 内容调研: `vk.list.community_posts`, `vk.search.videos`
- 热点研究: `vk.search.videos`
