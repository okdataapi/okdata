# Odysee API

> The video platform on the LBRY network: a tag's videos, video search, what is trending and one channel's uploads, with views, length, languages and tags.

Canonical page: https://okdata.online/apis/odysee/

4 endpoints, $0.0035 to $0.075 per call. Region: Global. No Odysee login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Odysee videos by tag](https://okdata.online/apis/odysee/tags/videos/list/) | `odysee.list.tag_videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [Odysee video search](https://okdata.online/apis/odysee/videos/search/) | `odysee.search.videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [Odysee trending videos](https://okdata.online/apis/odysee/videos/trending/) | `odysee.trending.videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [An Odysee channel's videos](https://okdata.online/apis/odysee/channels/videos/list/) | `odysee.list.channel_videos` | Post[] | $0.075 per call · about 20 videos per page |

## Good for

- Content research: `odysee.list.tag_videos`, `odysee.search.videos`, `odysee.list.channel_videos`
- Trend research: `odysee.list.tag_videos`, `odysee.trending.videos`
- Competitor monitoring: `odysee.list.channel_videos`
