# Flickr API

> 全球摄影爱好者的照片分享社区：照片搜索、带浏览数、收藏数、标签和版权协议的照片详情，以及账号公开发布的照片。

网页版：https://okdata.online/zh/apis/flickr/

3 个接口，每次 $0.005。地区：海外。不需要Flickr账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Flickr 照片搜索](https://okdata.online/zh/apis/flickr/photos/search/) | `flickr.search.photos` | Post[] | $0.005/次 · 每页约 25 条帖子 |
| [Flickr 照片详情](https://okdata.online/zh/apis/flickr/photos/get/) | `flickr.get.photo` | Post | $0.005/次 |
| [Flickr 账号照片](https://okdata.online/zh/apis/flickr/users/photos/list/) | `flickr.list.user_photos` | Post[] | $0.005/次 · 每页约 25 条帖子 |

## 适合做什么

- 内容调研: `flickr.search.photos`, `flickr.get.photo`, `flickr.list.user_photos`
- 热点研究: `flickr.search.photos`
- 竞品监控: `flickr.list.user_photos`
