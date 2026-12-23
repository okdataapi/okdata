# PredictionMarket

> A question on a prediction market, or an event that groups several: the outcomes and their prices (the chance the market gives each), traded value, liquidity and dates.

Canonical page: https://okdata.online/docs/objects/prediction_market/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The slug; a market's goes to polymarket.list.trades. |
| `url` | string \| null | The page. |
| `title` | string | The question, or the name of the event. |
| `description` | string \| null | How it resolves, as the platform describes it. |
| `status` | string \| null | open (still trading) or closed. |
| `outcomes` | Outcome[] | Each outcome and its price; an event lists its markets' outcomes, up to 10 markets. |
| `winning_outcome` | string \| null | The outcome it resolved to, once closed. |
| `market_count` | integer \| null | How many markets an event groups; null for a market. |
| `volume` | number \| null | Traded value, all time, in US dollars. |
| `volume_24h` | number \| null | Traded value in the last 24 hours, in US dollars. |
| `liquidity` | number \| null | Liquidity on the order book, in US dollars. |
| `open_interest` | number \| null | Value of the shares held open, in US dollars, where given. |
| `tags` | string[] | The platform's tags. |
| `event_id` | string \| null | For a market, the event it belongs to (its slug). |
| `image_url` | string \| null | Its image. |
| `start_at` | string \| null | When trading opened, ISO 8601 in UTC. |
| `end_at` | string \| null | When it is due to end, ISO 8601 in UTC. |
| `closed_at` | string \| null | When it closed, ISO 8601 in UTC. |
| `created_at` | string \| null | When it was created, ISO 8601 in UTC. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### Outcome

| Field | Type | Description |
|---|---|---|
| `label` | string | The outcome: Yes, No, a team, a candidate… |
| `price` | number \| null | 0 to 1: the market's chance of this outcome. |
| `market_id` | string \| null | On an event, the market the outcome belongs to (its slug); null on a market. |
| `market_title` | string \| null | On an event, that market's question. |

## Endpoints that return a PredictionMarket

- [Polymarket events](https://okdata.online/apis/polymarket/events/list/) (`polymarket.list.events`): $0.016 per call · about 20 results per page
- [Polymarket markets](https://okdata.online/apis/polymarket/markets/list/) (`polymarket.list.markets`): $0.016 per call · about 20 results per page
- [Polymarket market](https://okdata.online/apis/polymarket/markets/get/) (`polymarket.get.market`): $0.0025 per call
- [Polymarket event](https://okdata.online/apis/polymarket/events/get/) (`polymarket.get.event`): $0.0025 per call
