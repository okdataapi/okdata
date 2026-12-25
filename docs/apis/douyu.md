# Douyu API

> China's game live-streaming site: its live categories, the rooms live now in a category with Douyu's heat, and one room: live or not, title, category, start time and streamer.

Canonical page: https://okdata.online/apis/douyu/

3 endpoints, $0.0025 to $0.19 per call. Region: Mainland China. No Douyu login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Douyu live categories](https://okdata.online/apis/douyu/categories/list/) | `douyu.list.categories` | SearchFilter[] | $0.007 per call · about 100 results per page |
| [Douyu live rooms in a category](https://okdata.online/apis/douyu/categories/rooms/list/) | `douyu.list.category_rooms` | LiveRoom[] | $0.19 per call · about 100 results per page |
| [Douyu live room](https://okdata.online/apis/douyu/live/rooms/get/) | `douyu.get.live_room` | LiveRoom | $0.0025 per call |

## Good for

- Trend research: `douyu.list.categories`, `douyu.list.category_rooms`
- Creator discovery: `douyu.list.category_rooms`, `douyu.get.live_room`
- Competitor monitoring: `douyu.get.live_room`
