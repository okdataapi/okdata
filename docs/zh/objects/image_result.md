# ImageResult

> Google 图片里的一张图：原图、缩略图和所在网页。

网页版：https://okdata.online/zh/docs/objects/image_result/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer | 在列表里的位置，从 1 开始。 |
| `title` | string \| null | 图片标题或说明。 |
| `image_url` | string \| null | 原图地址（托管它的网站上）。 |
| `thumbnail_url` | string \| null | Google 的缩略图。 |
| `page_url` | string \| null | 图片所在网页。 |
| `source` | string \| null | 来源网站域名。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 ImageResult 的接口

- [Google 图片搜索](https://okdata.online/zh/apis/google/images/search/) (`google.images.search`): $0.012/次 · 每页约 20 条结果
- [美团店铺相册](https://okdata.online/zh/apis/meituan/shops/photos/list/) (`meituan.list.shop_photos`): $0.035/次 · 每页约 72 条结果
- [微博图片搜索](https://okdata.online/zh/apis/weibo/images/search/) (`weibo.search.images`): $0.0025/次 · 每页约 20 条结果
- [微博用户相册](https://okdata.online/zh/apis/weibo/users/photos/list/) (`weibo.list.user_photos`): $0.0025/次 · 每页约 20 条结果
- [Google Lens 以图搜图](https://okdata.online/zh/apis/google/images/search_by_image/) (`google.search.images_by_image`): $0.007/次 · 每页约 60 条结果
