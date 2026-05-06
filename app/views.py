from flask import jsonify, request, abort
from .storage import create_item, delete_item, get_item, list_items, update_item


def register_routes(app):
    """Register Flask routes for CRUD operations."""

    @app.route("/items", methods=["GET"])
    def read_items():
        """Return all items."""
        return jsonify(list_items())

    @app.route("/items/<int:item_id>", methods=["GET"])
    def read_item(item_id):
        """Return a single item by ID."""
        item = get_item(item_id)
        if item is None:
            abort(404, description="Item not found")
        return jsonify(item)

    @app.route("/items", methods=["POST"])
    def create_new_item():
        """Create a new item from JSON payload."""
        payload = request.get_json(silent=True)
        if not payload or "name" not in payload:
            abort(400, description="JSON payload with 'name' is required")
        item = create_item(payload)
        return jsonify(item), 201

    @app.route("/items/<int:item_id>", methods=["PUT"])
    def update_existing_item(item_id):
        """Update an existing item."""
        payload = request.get_json(silent=True)
        if not payload:
            abort(400, description="JSON payload is required")
        item = update_item(item_id, payload)
        if item is None:
            abort(404, description="Item not found")
        return jsonify(item)

    @app.route("/items/<int:item_id>", methods=["DELETE"])
    def delete_existing_item(item_id):
        """Delete an item by ID."""
        deleted = delete_item(item_id)
        if not deleted:
            abort(404, description="Item not found")
        return jsonify({"deleted": True})
