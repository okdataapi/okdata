# Youku API

> Video search, video details and creator accounts.

Canonical page: https://okdata.online/apis/youku/

3 endpoints, $0.029 per call. Region: Mainland China. No Youku login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Youku video search](https://okdata.online/apis/youku/videos/search/) | `youku.videos.search` | Post[] | $0.029 per call · about 30 videos per page |
| [Youku video details](https://okdata.online/apis/youku/videos/get/) | `youku.videos.get` | Post | $0.029 per call |
| [Youku creator account](https://okdata.online/apis/youku/users/get/) | `youku.users.get` | Account | $0.029 per call |

## Good for

- Content research: `youku.videos.search`, `youku.videos.get`
- Creator discovery: `youku.users.get`
