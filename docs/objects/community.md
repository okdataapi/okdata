# Community

> A community or group on a platform, such as a subreddit or an X community.

Canonical page: https://okdata.online/docs/objects/community/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | ID; pass it as is to the endpoints that take one. |
| `name` | string | Name of the community. |
| `url` | string \| null | Link to the community. |
| `description` | string \| null | What the community says it is about. |
| `avatar_url` | string \| null | Icon of the community. |
| `nsfw` | boolean \| null | Whether it is marked as adult content. |
| `created_at` | string \| null | When the community was created. |
| `metrics` | CommunityMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### CommunityMetrics

| Field | Type | Description |
|---|---|---|
| `members` | integer \| null | Members. |

## Endpoints that return a Community

- [X community profile](https://okdata.online/apis/x/communities/get/) (`x.get.community`): $0.0025 per call
- [X community search](https://okdata.online/apis/x/communities/search/) (`x.search.communities`): $0.0025 per call · about 20 results per page
- [Discord server profile](https://okdata.online/apis/discord/servers/get/) (`discord.get.server`): $0.0025 per call
- [Discord server widget](https://okdata.online/apis/discord/servers/widget/get/) (`discord.get.server_widget`): $0.007 per call
- [Douban group profile](https://okdata.online/apis/douban/groups/get/) (`douban.get.group`): $0.0025 per call
- [VK community profile](https://okdata.online/apis/vk/communities/get/) (`vk.get.community`): $0.0025 per call
- [X list details](https://okdata.online/apis/x/lists/get/) (`x.get.list`): $0.035 per call
- [Discord server directory](https://okdata.online/apis/discord/servers/directory/list/) (`discord.list.directory_servers`): $0.0035 per call · about 20 results per page
- [PTT hot boards](https://okdata.online/apis/ptt/boards/trending/) (`ptt.trending.boards`): $0.007 per call · about 128 results per page
- [PTT board directory](https://okdata.online/apis/ptt/boards/list/) (`ptt.list.boards`): $0.007 per call · about 40 results per page
- [Nextdoor neighborhoods in a city](https://okdata.online/apis/nextdoor/neighborhoods/list/) (`nextdoor.list.neighborhoods`): $0.0035 per call · about 25 results per page
- [Nextdoor city profile](https://okdata.online/apis/nextdoor/cities/get/) (`nextdoor.get.city`): $0.0035 per call
- [The super topic about a Weibo account](https://okdata.online/apis/weibo/users/super_topic/get/) (`weibo.get.user_super_topic`): $0.0025 per call
