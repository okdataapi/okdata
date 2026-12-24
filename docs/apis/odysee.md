# Odysee API

> The video platform on the LBRY network: a tag's or a category's videos, video search, what is trending, one channel's uploads, one video and the videos related to it, channel search and the channels live now, with views, length, languages and tags.

Canonical page: https://okdata.online/apis/odysee/

9 endpoints, $0.0025 to $0.075 per call. Region: Global. No Odysee login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Odysee videos by tag](https://okdata.online/apis/odysee/tags/videos/list/) | `odysee.list.tag_videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [Odysee video search](https://okdata.online/apis/odysee/videos/search/) | `odysee.search.videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [Odysee trending videos](https://okdata.online/apis/odysee/videos/trending/) | `odysee.trending.videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [An Odysee channel's videos](https://okdata.online/apis/odysee/channels/videos/list/) | `odysee.list.channel_videos` | Post[] | $0.075 per call · about 20 videos per page |
| [Odysee videos by category](https://okdata.online/apis/odysee/categories/videos/list/) | `odysee.list.category_videos` | Post[] | $0.028 per call · about 20 videos per page |
| [Odysee channel search](https://okdata.online/apis/odysee/channels/search/) | `odysee.search.channels` | Account[] | $0.028 per call · about 20 accounts per page |
| [Odysee live now](https://okdata.online/apis/odysee/streams/trending/) | `odysee.trending.streams` | LiveRoom[] | $0.028 per call · about 20 results per page |
| [Odysee related videos](https://okdata.online/apis/odysee/videos/related/) | `odysee.related.videos` | Post[] | $0.045 per call · about 30 videos per page |
| [Odysee video details](https://okdata.online/apis/odysee/videos/get/) | `odysee.get.video` | Post | $0.0025 per call |

## Good for

- Content research: `odysee.list.tag_videos`, `odysee.search.videos`, `odysee.list.channel_videos`, `odysee.list.category_videos`, `odysee.related.videos`, `odysee.get.video`
- Trend research: `odysee.list.tag_videos`, `odysee.trending.videos`, `odysee.list.category_videos`, `odysee.trending.streams`
- Competitor monitoring: `odysee.list.channel_videos`, `odysee.get.video`
- Creator discovery: `odysee.search.channels`, `odysee.trending.streams`
