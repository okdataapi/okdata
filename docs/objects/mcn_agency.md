# McnAgency

> An MCN agency on Xingtu, Douyin's creator marketplace: how many creators it has signed, their followers added up, Xingtu's scores and star rating for it, the categories it is strongest in, what it says about itself and three of its top creators.

Canonical page: https://okdata.online/docs/objects/mcn_agency/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Xingtu's ID for the agency. |
| `name` | string | The agency name. |
| `logo_url` | string \| null | The agency's logo. |
| `description` | string \| null | What the agency says about itself on Xingtu, without contact details: a sentence that gives a phone number, a WeChat ID, an email, a link or a street address, or names the people who run the agency, is left out from that clause on. |
| `creators` | integer \| null | Creators signed to the agency on Xingtu. |
| `followers` | integer \| null | Those creators' Douyin followers, added up. |
| `score` | number \| null | Xingtu's overall score for the agency (higher is better). |
| `growth_score` | number \| null | Xingtu's growth score for the agency (higher is better). |
| `stars` | integer \| null | Xingtu's star rating for the agency: 0 (no stars) to 3. |
| `categories` | string[] \| null | The content categories it is strongest in, as Xingtu labels them. |
| `top_creators` | McnCreator[] | Up to three of its most-followed creators; empty when Xingtu lists none. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### McnCreator

| Field | Type | Description |
|---|---|---|
| `id` | string | The creator's Xingtu ID; douyin.get.xingtu_creator takes it. |
| `name` | string \| null | The creator's nickname. |

## Endpoints that return a McnAgency

- [Douyin Xingtu MCN agencies](https://okdata.online/apis/douyin/xingtu/mcns/search/) (`douyin.search.xingtu_mcns`): $0.012 per call · about 20 results per page
