"""Real-time WebSocket sync (HTTP stub for the demo)."""

from flask import Blueprint, jsonify, request

sync_bp = Blueprint("sync", __name__)


@sync_bp.post("/events")
def post_events():
    events = request.get_json(force=True)
    # TODO: backpressure handling — currently unbounded in-process queue.
    # TODO: idempotency key dedup.
    return jsonify({"accepted": len(events)})
