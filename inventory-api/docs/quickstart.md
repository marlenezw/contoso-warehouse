# Quickstart

> Get to your first successful Contoso API call.

> **Note:** The current quickstart is longer than the target 5 lines. See
> the open issue for the planned cleanup.

## Python

```python
from contoso import Client

client = Client(api_key="...")
client.stock.set("default", "wh-1", "sku-42", count=10)
print(client.stock.get("default", "wh-1", "sku-42"))
```

## Node.js

Coming soon.

## Go

Coming soon.
