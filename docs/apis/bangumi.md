# Bangumi (番组计划) API

> The anime, manga, game and music database: subject search and details with the 10-point rating, the site rank and how many people want, are on or finished each.

Canonical page: https://okdata.online/apis/bangumi/

2 endpoints, $0.035 to $0.06 per call. Region: Mainland China. No Bangumi (番组计划) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Bangumi subject search](https://okdata.online/apis/bangumi/subjects/search/) | `bangumi.search.subjects` | MediaTitle[] | $0.06 per call · about 20 results per page |
| [Bangumi subject details](https://okdata.online/apis/bangumi/subjects/get/) | `bangumi.get.subject` | MediaTitle | $0.035 per call |

## Good for

- Content research: `bangumi.search.subjects`, `bangumi.get.subject`
- Word of mouth: `bangumi.search.subjects`
