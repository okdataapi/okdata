# Nextdoor API

> The neighborhood network, at city level only: a city's neighborhoods, and its profile on Nextdoor with residents, average age and income, homeowners, Nextdoor's scores and how many local businesses, groups, listings and events it has. Nothing from residents' own posts or pages.

Canonical page: https://okdata.online/apis/nextdoor/

2 endpoints, $0.0035 per call. Region: Global. No Nextdoor login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Nextdoor neighborhoods in a city](https://okdata.online/apis/nextdoor/neighborhoods/list/) | `nextdoor.list.neighborhoods` | Community[] | $0.0035 per call · about 25 results per page |
| [Nextdoor city profile](https://okdata.online/apis/nextdoor/cities/get/) | `nextdoor.get.city` | Community | $0.0035 per call |

## Good for

- Content research: `nextdoor.list.neighborhoods`, `nextdoor.get.city`
- Trend research: `nextdoor.get.city`
