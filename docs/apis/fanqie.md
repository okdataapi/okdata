# Fanqie Novel (番茄小说) API

> ByteDance's free web-novel app: its charts by category for male and female readers, the chart categories and a novel's details.

Canonical page: https://okdata.online/apis/fanqie/

3 endpoints, $0.007 to $0.06 per call. Region: Mainland China. No Fanqie Novel (番茄小说) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Fanqie Novel charts](https://okdata.online/apis/fanqie/books/trending/) | `fanqie.trending.books` | MediaTitle[] | $0.06 per call · about 20 results per page |
| [Fanqie Novel chart categories](https://okdata.online/apis/fanqie/categories/list/) | `fanqie.list.categories` | SearchFilter[] | $0.007 per call · about 40 results per page |
| [Fanqie novel details](https://okdata.online/apis/fanqie/books/get/) | `fanqie.get.book` | MediaTitle | $0.035 per call |

## Good for

- Trend research: `fanqie.trending.books`, `fanqie.list.categories`
- Content research: `fanqie.trending.books`, `fanqie.get.book`
- Competitor monitoring: `fanqie.get.book`
