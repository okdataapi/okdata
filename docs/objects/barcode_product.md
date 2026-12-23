# BarcodeProduct

> What a product barcode stands for in China's barcode register: the product's name, brand, spec and category, the company that registered it, and size and weight where on file.

Canonical page: https://okdata.online/docs/objects/barcode_product/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `barcode` | string | The barcode asked for (EAN-13 and the like). |
| `name` | string \| null | The product name, as registered. |
| `brand` | string \| null | The brand. |
| `spec` | string \| null | The spec, such as the net content (250毫升). |
| `category` | string \| null | The product category, in Chinese, where registered. |
| `manufacturer` | string \| null | The company that registered the barcode, a business. |
| `manufacturer_address` | string \| null | That company's address, where registered. |
| `registration_status` | string \| null | Whether the registration is valid, in Chinese (有效). |
| `gross_weight` | string \| null | Gross weight as registered, with its unit. |
| `width` | string \| null | Width as registered, with its unit. |
| `height` | string \| null | Height as registered, with its unit. |
| `depth` | string \| null | Depth as registered, with its unit. |
| `image_url` | string \| null | A picture of the product, where one can be shared. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a BarcodeProduct

- [Product by barcode](https://okdata.online/apis/all/barcodes/get/) (`all.get.barcode_product`): $0.007 per call
