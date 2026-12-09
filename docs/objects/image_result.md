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

## Endpoints that return a ImageResult

- [Google Images search](https://okdata.online/apis/google/images/search/) (`google.images.search`): $0.01 per call · about 20 results per page
