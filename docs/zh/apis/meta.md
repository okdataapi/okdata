# Meta 广告库 API

> Facebook 和 Instagram 上在投的广告，按关键词或广告主查。

网页版：https://okdata.online/zh/apis/meta/

5 个接口，每次 $0.005。地区：海外。不需要Meta 广告库账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Meta 广告库搜索](https://okdata.online/zh/apis/meta/ads/search/) | `meta.search.ads` | Ad[] | $0.005/次 · 每页约 30 条广告 |
| [Meta 广告详情](https://okdata.online/zh/apis/meta/ads/get/) | `meta.get.ad` | Ad | $0.005/次 |
| [Meta 广告主的广告](https://okdata.online/zh/apis/meta/advertisers/ads/list/) | `meta.list.advertiser_ads` | Ad[] | $0.005/次 · 每页约 30 条广告 |
| [Meta 广告主搜索](https://okdata.online/zh/apis/meta/advertisers/search/) | `meta.search.advertisers` | Advertiser[] | $0.005/次 · 每页约 15 个广告主 |
| [Meta 广告视频字幕](https://okdata.online/zh/apis/meta/ads/transcript/get/) | `meta.get.ad_transcript` | Transcript | $0.005/次 |

## 适合做什么

- 广告情报: `meta.search.ads`, `meta.get.ad`, `meta.list.advertiser_ads`, `meta.search.advertisers`, `meta.get.ad_transcript`
- 竞品监控: `meta.search.ads`, `meta.get.ad`, `meta.list.advertiser_ads`, `meta.search.advertisers`
- 视频转文字: `meta.get.ad_transcript`
