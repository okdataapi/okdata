# Dailymotion API

> The European video platform: video search and details, channels and their latest videos.

Canonical page: https://okdata.online/apis/dailymotion/

4 endpoints, $0.0035 per call. Region: Global. No Dailymotion login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Dailymotion video search](https://okdata.online/apis/dailymotion/videos/search/) | `dailymotion.videos.search` | Post[] | $0.0035 per call · about 10 videos per page |
| [Dailymotion video details](https://okdata.online/apis/dailymotion/videos/get/) | `dailymotion.videos.get` | Post | $0.0035 per call |
| [Dailymotion channel profile](https://okdata.online/apis/dailymotion/channels/get/) | `dailymotion.channels.get` | Account | $0.0035 per call |
| [Dailymotion channel videos](https://okdata.online/apis/dailymotion/channels/videos/list/) | `dailymotion.channels.videos.list` | Post[] | $0.0035 per call · about 20 videos per page |

## Good for

- Content research: `dailymotion.videos.search`, `dailymotion.videos.get`, `dailymotion.channels.videos.list`
- Trend research: `dailymotion.videos.search`
- Competitor monitoring: `dailymotion.videos.get`, `dailymotion.channels.get`, `dailymotion.channels.videos.list`
- Creator discovery: `dailymotion.channels.get`
