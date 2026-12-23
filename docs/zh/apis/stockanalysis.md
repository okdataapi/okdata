# Stock Analysis API

> 美股上市公司的关键指标：估值、各项比率、利润率、股息、做空、分析师预测等，按分组返回。

网页版：https://okdata.online/zh/apis/stockanalysis/

1 个接口，每次 $0.016。地区：海外。不需要Stock Analysis账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Stock Analysis 关键指标](https://okdata.online/zh/apis/stockanalysis/statistics/list/) | `stockanalysis.list.statistics` | FinancialReport[] | $0.016/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `stockanalysis.list.statistics`
