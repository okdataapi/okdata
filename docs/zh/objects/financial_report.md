# FinancialReport

> 上市公司或代币的一组数据：某一期的一张财务报表、一组关键指标、某季度的每股收益、分析师评级、机构持股，或代币的供应量或上线交易所。

网页版：https://okdata.online/zh/docs/objects/financial_report/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `symbol` | string | 股票代码；代币为符号或项目名。 |
| `report` | string | 数据类型：income_statement（利润表）、balance_sheet（资产负债表）或 cash_flow（现金流量表）；关键指标的一个分组（valuation、ratios、dividends 等）；earnings（每股收益）；recommendations（评级分布）或 rating_change（评级调整）；ownership（机构持股概况）或 holder（持股机构）；代币为 supply（供应量）或 listings（上线交易所）。 |
| `name` | string \| null | 不是公司本身时的数据来源方：评级调整为分析机构，持股为持股机构。 |
| `period` | string \| null | 来源标注的期间：报表为 12M（年度）或 3M（季度），季度如 Dec 2025，评级分布 0m 为本月、-1m 为上月。 |
| `period_end` | string \| null | 期末日期，或报告、申报日期（YYYY-MM-DD）；评级调整为调整时间（ISO 8601，UTC）。 |
| `currency` | string \| null | 金额的货币，ISO 4217 代码。 |
| `values` | object | 各项数据，按名称；数值为数字（百分比写作 34.2 表示 34.2%），其他为文字；各接口说明里列出名称。 |
| `summary` | string \| null | 概括这组数据的一句话（来源给出时）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 FinancialReport 的接口

- [Yahoo Finance 财务报表](https://okdata.online/zh/apis/yahoo_finance/financials/list/) (`yahoo_finance.list.financial_statements`): $0.0035/次 · 每页约 16 条结果
- [Yahoo Finance 分析师评级](https://okdata.online/zh/apis/yahoo_finance/analyst_ratings/list/) (`yahoo_finance.list.analyst_ratings`): $0.0035/次 · 每页约 100 条结果
- [Stock Analysis 关键指标](https://okdata.online/zh/apis/stockanalysis/statistics/list/) (`stockanalysis.list.statistics`): $0.016/次 · 每页约 20 条结果
- [Nasdaq 每股收益](https://okdata.online/zh/apis/nasdaq/earnings/list/) (`nasdaq.list.earnings`): $0.016/次 · 每页约 8 条结果
- [Nasdaq 机构持仓](https://okdata.online/zh/apis/nasdaq/institutional_holdings/list/) (`nasdaq.list.institutional_holdings`): $0.016/次 · 每页约 21 条结果
- [代币供应量](https://okdata.online/zh/apis/crypto/supply/get/) (`crypto.get.supply`): $0.022/次
- [代币上线交易所](https://okdata.online/zh/apis/crypto/listings/get/) (`crypto.get.listings`): $0.022/次
- [代币流通量历史](https://okdata.online/zh/apis/crypto/supply/history/) (`crypto.history.supply`): $0.022/次 · 每页约 90 条结果
