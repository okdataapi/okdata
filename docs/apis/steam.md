# Steam API

> Valve's PC game store: a game's store page with price, discount, user reviews and players online, and the game's news.

Canonical page: https://okdata.online/apis/steam/

2 endpoints, $0.0025 to $0.06 per call. Region: Global. No Steam login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Steam game details](https://okdata.online/apis/steam/games/get/) | `steam.get.game` | Product | $0.0025 per call |
| [Steam game news](https://okdata.online/apis/steam/games/news/list/) | `steam.list.game_news` | Post[] | $0.06 per call · about 20 posts per page |

## Good for

- Product research: `steam.get.game`
- Competitor monitoring: `steam.get.game`, `steam.list.game_news`
- Content research: `steam.list.game_news`
