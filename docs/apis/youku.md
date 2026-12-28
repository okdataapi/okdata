# Youku API

> Video search, video details and creator accounts.

Canonical page: https://okdata.online/apis/youku/

4 endpoints, $0.007 to $0.035 per call. Region: Mainland China. No Youku login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Youku video search](https://okdata.online/apis/youku/videos/search/) | `youku.videos.search` | Post[] | $0.035 per call · about 30 videos per page |
| [Youku video details](https://okdata.online/apis/youku/videos/get/) | `youku.videos.get` | Post | $0.035 per call |
| [Youku creator account](https://okdata.online/apis/youku/users/get/) | `youku.users.get` | Account | $0.035 per call |
| [Youku search suggestions](https://okdata.online/apis/youku/keywords/related/) | `youku.related.keywords` | KeywordRelated[] | $0.007 per call · about 20 results per page |

## Good for

- Content research: `youku.videos.search`, `youku.videos.get`, `youku.related.keywords`
- Creator discovery: `youku.users.get`
