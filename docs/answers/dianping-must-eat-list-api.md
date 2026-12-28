Canonical page: https://okdata.online/answers/dianping-must-eat-list-api/

# Which restaurants in my city are on Dianping's Must-Eat List, and can I get the list through an API?

> Pull Dianping's Must-Eat List for any of its 264 cities, Tokyo, London and New York among them: each restaurant's cuisine, rating, spend per person and the list's reason, as JSON.

**Short answer: **Read it through okdata's Dianping endpoints: one call to the Must-Eat List endpoint (/v1/dianping/list/must_eat_shops) returns every restaurant on one city's list, with its cuisine, rating out of 5, average spend per person and the reason the list gives, from any country and with no Dianping account. A city costs $0.06. The city list, with each city's ID and how many restaurants made it, costs $0.007.

Dianping (大众点评) is China's best-known restaurant review app, and part of Meituan. Once a year it publishes a Must-Eat List (必吃榜), city by city. The list follows Chinese travelers abroad: in 2026 it covers 264 cities, and 48 of them are outside mainland China, from Tokyo and Bangkok to London, Dubai and New York.

A restaurant abroad, a tourism board or an agency that markets to Chinese visitors usually wants to know a few things. Is our restaurant on the list, or our city? Who else made it, what do they serve and charge, and what reason does the list give for each? The list is public, but it sits inside a Chinese app and you read it one city at a time. One API call returns a whole city as JSON, ready for a sheet or for an AI assistant to translate.

## What to call

| Step | Endpoint | Price |
|---|---|---|
| Find your city: every city with a Must-Eat List in a given year, its ID and how many restaurants made it | [Must-Eat List cities](/apis/dianping/must_eat/cities/list/) | $0.007 |
| Read one city's list, every restaurant in one answer | [Must-Eat List](/apis/dianping/must_eat/shops/list/) | $0.06 |
| The same for sights, malls and other places to go | [Must-Play List](/apis/dianping/must_play/places/list/) | $0.06 |

Each restaurant comes with its Dianping ID and link, its name as Dianping shows it, cuisine, rating out of 5, average spend per person in yuan, the one-line reason it made the list and a photo, in the list's own order. With `view=full`, `ext` adds the star rating, the neighborhood, landmarks nearby, how many years in a row the restaurant has been on the list and a recommended dish with how many people recommend it; we checked those fields on the Shanghai list. Pass `year` (2024, 2022 or 2021) to read an earlier edition. For 2025 there is only the city list, with each city's count, not the restaurant lists.

The Must-Play List works the same way. In 2026 it covers 230 cities, 33 of them outside mainland China: Bangkok has 29 places on it, London 23 and New York 20.

## What a real run looks like

On 23 December 2026, at about 11:40 Beijing time, we read the city lists for 2026 and 2025, then the 2026 lists for Tokyo, London and Shanghai, and the Must-Play city list. Six calls cost $0.201.

| City | Restaurants on the 2026 list | 2025 |
|---|---|---|
| Hong Kong | 35 | 35 |
| Macau | 29 | 28 |
| Tokyo | 25 | 28 |
| Singapore | 21 | 20 |
| Osaka | 19 | 20 |
| Taipei | 15 | 14 |
| Kyoto | 14 | 14 |
| Kuala Lumpur | 13 | 9 |
| London | 13 | 11 |
| Bangkok | 13 | 13 |

What a restaurant or a tourism board would take from it:

- **The list nearly doubled.** It grew from 144 cities and 3,051 restaurants in 2025 to 264 cities and 4,248 restaurants in 2026. Outside mainland China it went from 28 cities to 48, and from 348 restaurants to 485. None of the 20 new cities abroad was on the 2025 list. Among them, New York has 9 restaurants on it, Barcelona and Los Angeles 8 each, Madrid, Istanbul and Vancouver 6 each, and Rome, Milan, Florence, San Francisco and Abu Dhabi 5 each.
- **Chinese visitors are sent to local food.** Tokyo's 25 are all Japanese, apart from two Western-style places the list picks for their age: Ginza Lion, which it calls Japan's oldest German-style beer hall, and Shiseido Parlour, which it dates to 1872. None is a Chinese restaurant. In London one of the 13 is: 上海10号, a Shanghainese restaurant, and at ¥96 a head the cheapest on the list. The other 12 are British, European and Malaysian: steak houses, fish and chips, pasta, Spanish and Greek-inspired cooking, and roti.
- **The reasons praise age, beef and cooking you can watch.** In Tokyo, 9 of the 25 reasons point to the restaurant's age, from 30 years to more than a century. 7 name wagyu or a named beef such as Kobe or Omi, and 8 stress food cooked or prepared to order, often in front of you. In London, three praise an open kitchen or a chef at work, one says locals go there and one says Chinese students in London recommend it.
- **Spend runs higher abroad.** Tokyo's median was ¥223 a head, from ¥43 for a bowl of spicy abura soba to ¥948 at a wagyu yakiniku house. London's was ¥341, from ¥96 to ¥684. Shanghai's 157 restaurants had a median of ¥130, and none averaged more than ¥370 a head. Ratings sat close together: 4.3 to 4.9 in Tokyo, with 13 of 25 at 4.8, and 4.6 to 4.8 in London.

## Things to know before you build a sheet

- Spend is in yuan per person, the way Dianping shows it, for restaurants abroad too. With `view=full`, up to the first 10 restaurants of a city abroad also carry the spend in local currency in `ext.local_avg_price`, with `ext.local_currency` (JPY in Tokyo, GBP in London); later rows don't.
- Names come as Dianping lists them, in Japanese, English or Chinese, often with the branch in brackets. Match restaurants on the Dianping ID, not the name.
- Dianping's city list counts Hong Kong, Macau and Taipei among its 48 cities outside the mainland. It also marks the cities that are new to the list and the ones it calls hot.
- The list comes out once a year. With `view=full`, the years-on-list figure is 1 for a restaurant that is new this year: in Shanghai, 69 of the 157 were new in 2026.

## A yearly check for one city

1. Read this year's and last year's city lists and look up your city: its ID, how many restaurants made the list and whether the city is new.
2. Read your city's list with `view=full`. Keep ID, name, cuisine, rating, spend, neighborhood, years on the list and the reason.
3. Mark the restaurants that are new this year, and the ones in your cuisine or your part of town.
4. Hand the reasons to your AI assistant to translate and to sum up what the list rewards in your city.

One city a year costs $0.074, and ten cities $0.614. For what Chinese travelers post about a place, see [how a tourism board or hotel outside China can see what Chinese travelers post on Xiaohongshu](/answers/chinese-travelers-xiaohongshu-posts/). The calls also work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can ask: "Which London restaurants are on Dianping's 2026 Must-Eat List, and what does it say about each?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/) `dianping.must_eat.shops.list`: $0.06 per call · about 157 results per page
- [Dianping Must-Eat List cities](https://okdata.online/apis/dianping/must_eat/cities/list/) `dianping.must_eat.cities.list`: $0.007 per call · about 264 results per page
- [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/) `dianping.must_play.places.list`: $0.06 per call · about 101 results per page
- [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/) `dianping.must_play.cities.list`: $0.007 per call · about 230 results per page

## More about Dianping (大众点评)

- [Dianping (大众点评) API](https://okdata.online/apis/dianping/)

## Sources

Where people asked this (read 2026-12-23): 

- https://www.dianping.com/shop/18331494
- https://www.dianping.com/shop/1924628943
- https://okdata.online/apis/dianping/must_eat/shops/list/

Updated 2026-12-23
