# BarcodeProduct

> 商品条码在中国条码登记里对应的商品：名称、品牌、规格、分类、注册条码的企业，以及登记了的尺寸和重量。

网页版：https://okdata.online/zh/docs/objects/barcode_product/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `barcode` | string | 查询的条码（EAN-13 等）。 |
| `name` | string \| null | 登记的商品名称。 |
| `brand` | string \| null | 品牌。 |
| `spec` | string \| null | 规格，比如净含量（250毫升）。 |
| `category` | string \| null | 商品分类（有登记的话）。 |
| `manufacturer` | string \| null | 注册这个条码的企业。 |
| `manufacturer_address` | string \| null | 该企业的登记地址（有的话）。 |
| `registration_status` | string \| null | 条码注册状态（有效等）。 |
| `gross_weight` | string \| null | 登记的毛重，带单位。 |
| `width` | string \| null | 登记的宽度，带单位。 |
| `height` | string \| null | 登记的高度，带单位。 |
| `depth` | string \| null | 登记的深度，带单位。 |
| `image_url` | string \| null | 商品图片（能提供的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 BarcodeProduct 的接口

- [商品条码查询](https://okdata.online/zh/apis/all/barcodes/get/) (`all.get.barcode_product`): $0.007/次
