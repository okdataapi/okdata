# 百家号 API

> 百度的内容平台：作品搜索、视频详情、账号搜索和账号资料。

网页版：https://okdata.online/zh/apis/baijiahao/

4 个接口，每次 $0.028。地区：中国大陆。不需要百家号账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [百家号作品搜索](https://okdata.online/zh/apis/baijiahao/posts/search/) | `baijiahao.posts.search` | Post[] | $0.028/次 · 每页约 10 条帖子 |
| [百家号视频详情](https://okdata.online/zh/apis/baijiahao/videos/get/) | `baijiahao.videos.get` | Post | $0.028/次 |
| [百家号账号搜索](https://okdata.online/zh/apis/baijiahao/users/search/) | `baijiahao.users.search` | Account[] | $0.028/次 · 每页约 10 个账号 |
| [百家号账号资料](https://okdata.online/zh/apis/baijiahao/users/get/) | `baijiahao.users.get` | Account | $0.028/次 |

## 适合做什么

- 口碑分析: `baijiahao.posts.search`
- 内容调研: `baijiahao.posts.search`, `baijiahao.videos.get`
- 找博主: `baijiahao.users.search`, `baijiahao.users.get`
