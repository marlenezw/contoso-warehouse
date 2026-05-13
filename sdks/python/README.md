# Contoso Python SDK

## Hello world

```python
from contoso import Client

client = Client(api_key="...")
client.stock.read(warehouse_id="wh_1", sku="SKU-001")
client.stock.write(warehouse_id="wh_1", sku="SKU-001", delta=1)
```
