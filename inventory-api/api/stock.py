"""Per-warehouse stock counts."""

from flask import Blueprint, jsonify, request

stock_bp = Blueprint("stock", __name__)

# In-memory store: (workspace, warehouse, sku) -> count
_STOCK: dict[tuple[str, str, str], int] = {}


@stock_bp.get("/<workspace>/<warehouse>/<sku>")
def get_stock(workspace: str, warehouse: str, sku: str):
    count = _STOCK.get((workspace, warehouse, sku), 0)
    return jsonify({"workspace": workspace, "warehouse": warehouse, "sku": sku, "count": count})


@stock_bp.put("/<workspace>/<warehouse>/<sku>")
def set_stock(workspace: str, warehouse: str, sku: str):
    body = request.get_json(force=True)
    # TODO: enforce idempotency key (see issue tracker)
    _STOCK[(workspace, warehouse, sku)] = int(body["count"])
    return jsonify({"ok": True})
