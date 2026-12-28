# Roblox API

> The game platform where players make and play each other's games and dress their avatars: game search with players online and total visits, one game's favorites, votes, server size and description, and the avatar shop's items with their prices in Robux, resale prices and favorites.

Canonical page: https://okdata.online/apis/roblox/

3 endpoints, $0.0025 to $0.022 per call. Region: Global. No Roblox login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Roblox game search](https://okdata.online/apis/roblox/games/search/) | `roblox.search.games` | Product[] | $0.022 per call · about 20 products per page |
| [Roblox game details](https://okdata.online/apis/roblox/games/get/) | `roblox.get.game` | Product | $0.0025 per call |
| [Roblox avatar shop items](https://okdata.online/apis/roblox/avatar_items/list/) | `roblox.list.avatar_items` | Product[] | $0.016 per call · about 20 products per page |

## Good for

- Product research: `roblox.search.games`, `roblox.get.game`, `roblox.list.avatar_items`
- Trend research: `roblox.search.games`, `roblox.list.avatar_items`
- Competitor monitoring: `roblox.get.game`
