# ProductMedia

> 商品详情页（描述）里的图片。

网页版：https://okdata.online/zh/docs/objects/product_media/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `product_id` | string | 商品 ID。 |
| `images` | string[] | 详情图，从上到下。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 ProductMedia 的接口

- [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/) (`jd.products.description.get`): $0.06/次
- [1688 图片上传（以图搜货用）](https://okdata.online/zh/apis/alibaba_1688/images/upload/) (`alibaba_1688.images.upload`): $0.035/次
- [1688 商品详情图](https://okdata.online/zh/apis/alibaba_1688/products/detail_images/get/) (`alibaba_1688.products.detail_images.get`): $0.035/次
- [淘宝商品详情图](https://okdata.online/zh/apis/taobao/products/detail_images/get/) (`taobao.products.detail_images.get`): $0.035/次
