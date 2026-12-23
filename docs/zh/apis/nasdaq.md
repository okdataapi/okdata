# Nasdaq 纳斯达克 API

> 美股上市公司的季度每股收益（含预期和超预期幅度），以及机构持股汇总和前 20 大持股机构。

网页版：https://okdata.online/zh/apis/nasdaq/

2 个接口，每次 $0.016。地区：海外。不需要Nasdaq 纳斯达克账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Nasdaq 每股收益](https://okdata.online/zh/apis/nasdaq/earnings/list/) | `nasdaq.list.earnings` | FinancialReport[] | $0.016/次 · 每页约 8 条结果 |
| [Nasdaq 机构持仓](https://okdata.online/zh/apis/nasdaq/institutional_holdings/list/) | `nasdaq.list.institutional_holdings` | FinancialReport[] | $0.016/次 · 每页约 21 条结果 |

## 适合做什么

- 竞品监控: `nasdaq.list.earnings`, `nasdaq.list.institutional_holdings`
- 热点研究: `nasdaq.list.earnings`
