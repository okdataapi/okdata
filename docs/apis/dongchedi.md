# Dongchedi (懂车帝) API

> ByteDance's car platform: article and video search, posts with plays and likes, creator search and a creator's posts, the new-car calendar, and a car model's dealer prices in a city with what owners paid.

Canonical page: https://okdata.online/apis/dongchedi/

6 endpoints, $0.028 to $0.095 per call. Region: Mainland China. No Dongchedi (懂车帝) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Dongchedi post search](https://okdata.online/apis/dongchedi/posts/search/) | `dongchedi.posts.search` | Post[] | $0.028 per call · about 10 posts per page |
| [Dongchedi post](https://okdata.online/apis/dongchedi/posts/get/) | `dongchedi.posts.get` | Post | $0.028 per call |
| [Dongchedi account search](https://okdata.online/apis/dongchedi/users/search/) | `dongchedi.users.search` | Account[] | $0.028 per call · about 10 accounts per page |
| [Dongchedi account's posts](https://okdata.online/apis/dongchedi/users/posts/list/) | `dongchedi.users.posts.list` | Post[] | $0.028 per call · about 100 posts per page |
| [Dongchedi new car launches](https://okdata.online/apis/dongchedi/cars/new/list/) | `dongchedi.list.new_cars` | Product[] | $0.095 per call · about 20 products per page |
| [Dongchedi car prices by city](https://okdata.online/apis/dongchedi/cars/prices/list/) | `dongchedi.list.car_prices` | Sku[] | $0.06 per call · about 50 results per page |

## Good for

- Word of mouth: `dongchedi.posts.search`
- Competitor monitoring: `dongchedi.posts.search`, `dongchedi.users.posts.list`, `dongchedi.list.new_cars`, `dongchedi.list.car_prices`
- Content research: `dongchedi.posts.search`, `dongchedi.posts.get`
- Creator discovery: `dongchedi.users.search`, `dongchedi.users.posts.list`
- Product research: `dongchedi.list.new_cars`, `dongchedi.list.car_prices`
