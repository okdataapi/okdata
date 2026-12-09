# Pinterest API

> Visual ideas people save: pin search, a pin with its saves and the link it points to, and the pins on a board.

Canonical page: https://okdata.online/apis/pinterest/

3 endpoints, $0.004 per call. Region: Global. No Pinterest login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Pinterest pin search](https://okdata.online/apis/pinterest/pins/search/) | `pinterest.pins.search` | Post[] | $0.004 per call · about 20 posts per page |
| [Pinterest pin detail](https://okdata.online/apis/pinterest/pins/get/) | `pinterest.pins.get` | Post | $0.004 per call |
| [Pinterest board pins](https://okdata.online/apis/pinterest/boards/pins/list/) | `pinterest.boards.pins.list` | Post[] | $0.004 per call · about 16 posts per page |

## Good for

- Content research: `pinterest.pins.search`, `pinterest.pins.get`, `pinterest.boards.pins.list`
- Trend research: `pinterest.pins.search`
- Product research: `pinterest.pins.search`
- Competitor monitoring: `pinterest.pins.get`, `pinterest.boards.pins.list`
