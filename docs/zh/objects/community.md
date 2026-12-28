# Community

> 平台上的社区或群组，如 Reddit 版块、X 社区。

网页版：https://okdata.online/zh/docs/objects/community/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | ID，可原样传给需要它的接口。 |
| `name` | string | 社区名称。 |
| `url` | string \| null | 社区链接。 |
| `description` | string \| null | 社区简介。 |
| `avatar_url` | string \| null | 社区图标。 |
| `nsfw` | boolean \| null | 是否标为成人内容。 |
| `created_at` | string \| null | 社区创建时间。 |
| `metrics` | CommunityMetrics | 抓取时的数据。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### CommunityMetrics

| 字段 | 类型 | 说明 |
|---|---|---|
| `members` | integer \| null | 成员数。 |

## 返回 Community 的接口

- [X 社群资料](https://okdata.online/zh/apis/x/communities/get/) (`x.get.community`): $0.0025/次
- [X 社群搜索](https://okdata.online/zh/apis/x/communities/search/) (`x.search.communities`): $0.0025/次 · 每页约 20 条结果
- [Discord 服务器资料](https://okdata.online/zh/apis/discord/servers/get/) (`discord.get.server`): $0.0025/次
- [Discord 服务器公开挂件](https://okdata.online/zh/apis/discord/servers/widget/get/) (`discord.get.server_widget`): $0.007/次
- [豆瓣小组资料](https://okdata.online/zh/apis/douban/groups/get/) (`douban.get.group`): $0.0025/次
- [VK 社区资料](https://okdata.online/zh/apis/vk/communities/get/) (`vk.get.community`): $0.0025/次
- [X 列表资料](https://okdata.online/zh/apis/x/lists/get/) (`x.get.list`): $0.035/次
- [Discord 公开服务器目录](https://okdata.online/zh/apis/discord/servers/directory/list/) (`discord.list.directory_servers`): $0.0035/次 · 每页约 20 条结果
- [PTT 热门看板](https://okdata.online/zh/apis/ptt/boards/trending/) (`ptt.trending.boards`): $0.007/次 · 每页约 128 条结果
- [PTT 看板目录](https://okdata.online/zh/apis/ptt/boards/list/) (`ptt.list.boards`): $0.007/次 · 每页约 40 条结果
- [Nextdoor 城市社区列表](https://okdata.online/zh/apis/nextdoor/neighborhoods/list/) (`nextdoor.list.neighborhoods`): $0.0035/次 · 每页约 25 条结果
- [Nextdoor 城市概况](https://okdata.online/zh/apis/nextdoor/cities/get/) (`nextdoor.get.city`): $0.0035/次
- [微博账号的超话](https://okdata.online/zh/apis/weibo/users/super_topic/get/) (`weibo.get.user_super_topic`): $0.0025/次
