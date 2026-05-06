"""In-memory CRUD storage for the Flask application.

This module keeps data inside the container and provides simple create,
read, update, and delete operations without an external database. For real
production use, replace this with a persistent datastore.
"""

items = []
next_id = 1


def list_items():
    """Return the current list of items."""
    return items


def create_item(data):
    """Create a new item with an auto-incrementing ID."""
    global next_id
    item = {
        "id": next_id,
        "name": data.get("name", ""),
        "description": data.get("description", ""),
    }
    items.append(item)
    next_id += 1
    return item


def get_item(item_id):
    """Return a single item by ID, or None if not found."""
    return next((item for item in items if item["id"] == item_id), None)


def update_item(item_id, data):
    """Update an item in place and return the updated object."""
    item = get_item(item_id)
    if item is None:
        return None

    item["name"] = data.get("name", item["name"])
    item["description"] = data.get("description", item["description"])
    return item


def delete_item(item_id):
    """Remove an item by ID and return True if deleted."""
    global items
    original_count = len(items)
    items = [item for item in items if item["id"] != item_id]
    return len(items) < original_count
