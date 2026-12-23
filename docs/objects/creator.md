# Creator

> A creator as a creator marketplace shows them to advertisers: reach, engagement and rates.

Canonical page: https://okdata.online/docs/objects/creator/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The marketplace's creator ID; the other marketplace endpoints take it. |
| `url` | string | The creator's page on the marketplace. |
| `account_id` | string \| null | The creator's own account ID on the platform, where the marketplace gives it: on Douyin the sec_uid (MS4w…) that douyin.users.get takes, on Xiaohongshu the user ID. |
| `username` | string \| null | Handle on the platform, where given. |
| `name` | string | Display name. |
| `avatar_url` | string \| null | Avatar image URL. |
| `location` | string \| null | Where the creator says they are. |
| `gender` | string \| null | The creator's gender as the marketplace lists it. |
| `followers` | integer \| null | Followers. |
| `categories` | string[] \| null | Content categories in the marketplace’s own words. |
| `engagement_rate` | number \| null | Interactions per view of recent posts, 0 to 1 (0.038 is 3.8%). |
| `median_views` | integer \| null | Median views or reads of recent everyday posts. |
| `median_engagements` | integer \| null | Median interactions (likes, comments, saves, shares) of recent everyday posts. |
| `rates` | Rate[] \| null | Published rates for sponsored work; null when the marketplace hides them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### Rate

| Field | Type | Description |
|---|---|---|
| `type` | string | Kind of sponsored work, normalised across platforms. |
| `name` | string | The platform's own name for it. |
| `price` | number \| null | Listed price, in the currency given; null when not published. |
| `currency` | string | ISO 4217 currency code. |
| `available` | boolean \| null | Whether the creator takes this kind of order now. |
| `settlement` | string \| null | How it is settled, in the platform’s words. |

## Endpoints that return a Creator

- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) (`douyin.search.xingtu_creators`): $0.005 per call · about 20 creators per page
- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) (`xiaohongshu.search.pgy_creators`): $0.045 per call · about 20 creators per page
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/) (`xiaohongshu.get.pgy_creator`): $0.045 per call
- [Douyin Xingtu creator profile](https://okdata.online/apis/douyin/xingtu/creators/get/) (`douyin.get.xingtu_creator`): $0.005 per call
- [Douyin Xingtu similar creators](https://okdata.online/apis/douyin/xingtu/creators/similar/) (`douyin.related.xingtu_creators`): $0.0035 per call · about 12 creators per page
- [Douyin Xingtu creator boards](https://okdata.online/apis/douyin/xingtu/creators/trending/) (`douyin.trending.xingtu_creators`): $0.0025 per call · about 5 creators per page
- [Toutiao creator search on Xingtu](https://okdata.online/apis/toutiao/xingtu/creators/search/) (`toutiao.search.xingtu_creators`): $0.0035 per call · about 20 creators per page
- [Xiaohongshu PGY similar creators](https://okdata.online/apis/xiaohongshu/pgy/creators/related/) (`xiaohongshu.related.pgy_creators`): $0.045 per call · about 4 creators per page
- [TikTok Shop creator](https://okdata.online/apis/tiktok/shop/creators/get/) (`tiktok.get.shop_creator`): $0.0025 per call
- [Huxuan Channels creator profile](https://okdata.online/apis/wechat_channels/huxuan/creators/get/) (`wechat_channels.huxuan.creators.get`): $0.095 per call
- [Huxuan Official Account search](https://okdata.online/apis/wechat_mp/huxuan/creators/search/) (`wechat_mp.huxuan.creators.search`): $0.19 per call · about 30 creators per page
- [Huxuan Official Account profile](https://okdata.online/apis/wechat_mp/huxuan/creators/get/) (`wechat_mp.huxuan.creators.get`): $0.095 per call
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) (`bilibili.huahuo.creators.search`): $0.028 per call · about 20 creators per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) (`bilibili.huahuo.creators.get`): $0.016 per call
- [Bilibili Huahuo similar creators](https://okdata.online/apis/bilibili/huahuo/creators/similar/) (`bilibili.huahuo.creators.similar`): $0.016 per call · about 20 creators per page
- [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/) (`bilibili.huahuo.creators.rankings`): $0.016 per call · about 50 creators per page
- [Douyin index: creators like this one](https://okdata.online/apis/douyin/index/creators/similar/) (`douyin.related.index_creators`): $0.0035 per call · about 20 creators per page
- [Xiaohongshu PGY live sellers](https://okdata.online/apis/xiaohongshu/pgy/live_creators/search/) (`xiaohongshu.search.pgy_live_creators`): $0.045 per call · about 20 creators per page
- [Douyin Xingtu live anchor search](https://okdata.online/apis/douyin/xingtu/anchors/search/) (`douyin.search.xingtu_anchors`): $0.0025 per call · about 20 creators per page
- [Bilibili Huahuo seeding creator board](https://okdata.online/apis/bilibili/huahuo/creators/seeding/trending/) (`bilibili.trending.huahuo_seeding_creators`): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo commerce creator board](https://okdata.online/apis/bilibili/huahuo/creators/commerce/trending/) (`bilibili.trending.huahuo_commerce_creators`): $0.016 per call · about 50 creators per page
- [Bilibili Huahuo creators selling a product](https://okdata.online/apis/bilibili/huahuo/products/creators/list/) (`bilibili.list.huahuo_product_creators`): $0.016 per call · about 50 creators per page
