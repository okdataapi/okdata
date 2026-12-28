# Dianping (大众点评) API

> China's local reviews app: shop pages with ratings and average spend, each city's Must-Eat, Must-Play and Must-Stay lists, the hot rankings and review notes.

Canonical page: https://okdata.online/apis/dianping/

11 endpoints, $0.007 to $0.06 per call. Region: Mainland China. No Dianping (大众点评) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Dianping shop details](https://okdata.online/apis/dianping/shops/get/) | `dianping.get.shop` | Place | $0.007 per call |
| [Dianping shop search by name](https://okdata.online/apis/dianping/shops/search/) | `dianping.search.shops` | Place[] | $0.06 per call · about 5 results per page |
| [Dianping review note](https://okdata.online/apis/dianping/notes/get/) | `dianping.get.note` | Post | $0.035 per call |
| [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/) | `dianping.list.must_eat_shops` | Place[] | $0.06 per call · about 157 results per page |
| [Dianping Must-Eat List cities](https://okdata.online/apis/dianping/must_eat/cities/list/) | `dianping.list.must_eat_cities` | SearchFilter[] | $0.007 per call · about 264 results per page |
| [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/) | `dianping.list.must_play_places` | Place[] | $0.06 per call · about 101 results per page |
| [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/) | `dianping.list.must_play_cities` | SearchFilter[] | $0.007 per call · about 230 results per page |
| [Dianping Must-Stay List](https://okdata.online/apis/dianping/must_stay/hotels/list/) | `dianping.list.must_stay_hotels` | Place[] | $0.06 per call · about 47 results per page |
| [Dianping Must-Stay List cities](https://okdata.online/apis/dianping/must_stay/cities/list/) | `dianping.list.must_stay_cities` | SearchFilter[] | $0.007 per call · about 33 results per page |
| [Dianping hot ranking](https://okdata.online/apis/dianping/rankings/shops/list/) | `dianping.list.ranking_shops` | Place[] | $0.06 per call · about 18 results per page |
| [Dianping hot ranking by area](https://okdata.online/apis/dianping/rankings/areas/list/) | `dianping.list.ranking_areas` | SearchFilter[] | $0.007 per call · about 10 results per page |

## Good for

- Competitor monitoring: `dianping.get.shop`, `dianping.search.shops`, `dianping.list.must_eat_shops`, `dianping.list.must_play_places`, `dianping.list.must_stay_hotels`, `dianping.list.ranking_shops`, `dianping.list.ranking_areas`
- Word of mouth: `dianping.get.shop`, `dianping.search.shops`, `dianping.get.note`
- Content research: `dianping.get.note`
- Trend research: `dianping.list.must_eat_shops`, `dianping.list.must_eat_cities`, `dianping.list.must_play_places`, `dianping.list.must_play_cities`, `dianping.list.must_stay_cities`, `dianping.list.ranking_shops`
