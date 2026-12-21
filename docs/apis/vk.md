# VK (VKontakte) API

> Russia's largest social network: a public community's profile with subscribers, and the latest posts on its wall.

Canonical page: https://okdata.online/apis/vk/

3 endpoints, $0.0025 to $0.035 per call. Region: Global. No VK (VKontakte) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [VK community profile](https://okdata.online/apis/vk/communities/get/) | `vk.get.community` | Community | $0.0025 per call |
| [VK community posts](https://okdata.online/apis/vk/communities/posts/list/) | `vk.list.community_posts` | Post[] | $0.028 per call · about 10 posts per page |
| [VK video search](https://okdata.online/apis/vk/videos/search/) | `vk.search.videos` | Post[] | $0.035 per call · about 10 videos per page |

## Good for

- Competitor monitoring: `vk.get.community`, `vk.list.community_posts`
- Content research: `vk.list.community_posts`, `vk.search.videos`
- Trend research: `vk.search.videos`
