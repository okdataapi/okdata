# Similarweb API

> Website traffic estimates by domain: monthly visits, ranks, engagement, traffic sources, audience and similar sites.

Canonical page: https://okdata.online/apis/similarweb/

3 endpoints, $0.0035 per call. Region: Global. No Similarweb login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Website traffic](https://okdata.online/apis/similarweb/sites/get/) | `similarweb.sites.get` | SiteTraffic | $0.0035 per call |
| [Website audience](https://okdata.online/apis/similarweb/sites/audience/get/) | `similarweb.sites.audience.get` | SiteTraffic | $0.0035 per call |
| [Similar websites](https://okdata.online/apis/similarweb/sites/competitors/list/) | `similarweb.sites.competitors.list` | SiteTraffic[] | $0.0035 per call · about 20 results per page |

## Good for

- Competitor monitoring: `similarweb.sites.get`, `similarweb.sites.audience.get`, `similarweb.sites.competitors.list`
- Trend research: `similarweb.sites.get`
