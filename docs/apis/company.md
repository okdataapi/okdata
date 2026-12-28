# Chinese companies API

> China's business registry and ICP filings: a company's registration by name or credit code, a website's ICP filing, and the apps a company has filed.

Canonical page: https://okdata.online/apis/company/

3 endpoints, $0.016 to $0.028 per call. Region: Mainland China. No Chinese companies login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Chinese company registration](https://okdata.online/apis/company/get/registration/) | `company.get.registration` | Company | $0.028 per call |
| [Website ICP filing](https://okdata.online/apis/company/get/icp/) | `company.get.icp` | IcpRecord | $0.016 per call |
| [App ICP filings by company](https://okdata.online/apis/company/app_filings/list/) | `company.list.app_filings` | IcpRecord[] | $0.028 per call · about 20 results per page |

## Good for

- Competitor monitoring: `company.get.registration`, `company.get.icp`, `company.list.app_filings`
