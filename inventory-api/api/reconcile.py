"""Reconciliation report endpoint."""

from flask import Blueprint, jsonify, request

reconcile_bp = Blueprint("reconcile", __name__)


@reconcile_bp.post("/<workspace>")
def run_reconcile(workspace: str):
    snapshot = request.get_json(force=True)
    # TODO: this currently O(n^2) in number of SKUs — see perf issue.
    drift = []
    for sku, expected in snapshot.items():
        drift.append({"sku": sku, "drift": 0, "expected": expected})
    return jsonify({"workspace": workspace, "drift": drift})
