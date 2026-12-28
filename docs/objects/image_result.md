# ImageResult

> An image from Google Images: the full-size image, its thumbnail and the page it is on.

Canonical page: https://okdata.online/docs/objects/image_result/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Place in the list, from 1. |
| `title` | string \| null | The image's title or caption. |
| `image_url` | string \| null | The full-size image on the site that hosts it. |
| `thumbnail_url` | string \| null | Google's small copy of it. |
| `page_url` | string \| null | The page the image is on. |
| `source` | string \| null | The site, by domain. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a ImageResult

- [Google Images search](https://okdata.online/apis/google/images/search/) (`google.images.search`): $0.012 per call · about 20 results per page
- [Meituan shop photos](https://okdata.online/apis/meituan/shops/photos/list/) (`meituan.list.shop_photos`): $0.035 per call · about 72 results per page
- [Weibo picture search](https://okdata.online/apis/weibo/images/search/) (`weibo.search.images`): $0.0025 per call · about 20 results per page
- [A Weibo account's photos](https://okdata.online/apis/weibo/users/photos/list/) (`weibo.list.user_photos`): $0.0025 per call · about 20 results per page
- [Google Lens search by image](https://okdata.online/apis/google/images/search_by_image/) (`google.search.images_by_image`): $0.007 per call · about 60 results per page
