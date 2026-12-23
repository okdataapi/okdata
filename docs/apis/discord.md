# Discord API

> Public Discord servers: a server's profile by invite (members, online, boosts, features) and its public widget.

Canonical page: https://okdata.online/apis/discord/

3 endpoints, $0.0025 to $0.007 per call. Region: Global. No Discord login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Discord server profile](https://okdata.online/apis/discord/servers/get/) | `discord.get.server` | Community | $0.0025 per call |
| [Discord server widget](https://okdata.online/apis/discord/servers/widget/get/) | `discord.get.server_widget` | Community | $0.007 per call |
| [Discord server directory](https://okdata.online/apis/discord/servers/directory/list/) | `discord.list.directory_servers` | Community[] | $0.0035 per call · about 20 results per page |

## Good for

- Competitor monitoring: `discord.get.server`, `discord.get.server_widget`
- Creator discovery: `discord.list.directory_servers`
- Trend research: `discord.list.directory_servers`
