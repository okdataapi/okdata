# Meta Ad Library API

> Ads running on Facebook and Instagram, by keyword or advertiser.

Canonical page: https://okdata.online/apis/meta/

5 endpoints, $0.005 per call. Region: Global. No Meta Ad Library login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Meta Ad Library search](https://okdata.online/apis/meta/ads/search/) | `meta.search.ads` | Ad[] | $0.005 per call · about 30 ads per page |
| [Meta Ad Library ad detail](https://okdata.online/apis/meta/ads/get/) | `meta.get.ad` | Ad | $0.005 per call |
| [Meta advertiser ads](https://okdata.online/apis/meta/advertisers/ads/list/) | `meta.list.advertiser_ads` | Ad[] | $0.005 per call · about 30 ads per page |
| [Meta advertiser search](https://okdata.online/apis/meta/advertisers/search/) | `meta.search.advertisers` | Advertiser[] | $0.005 per call · about 15 advertisers per page |
| [Meta ad video transcript](https://okdata.online/apis/meta/ads/transcript/get/) | `meta.get.ad_transcript` | Transcript | $0.005 per call |

## Good for

- Ad intelligence: `meta.search.ads`, `meta.get.ad`, `meta.list.advertiser_ads`, `meta.search.advertisers`, `meta.get.ad_transcript`
- Competitor monitoring: `meta.search.ads`, `meta.get.ad`, `meta.list.advertiser_ads`, `meta.search.advertisers`
- Transcripts: `meta.get.ad_transcript`
