"""Storage layer: in-memory only. Business rules do NOT go here."""
import threading
from itertools import count

from app.models import Item

MAX_SLOTS = 100

class ItemRepository:
    def __init__(self) -> None:
        self._items: dict[int, Item] = {}
        self._ids = count(1)
        self._lock = threading.Lock()   # safe if two requests arrive at once

    def next_id(self) -> int:
        with self._lock:
            return next(self._ids)

    def save(self, item: Item) -> Item:
        with self._lock:
            self._items[item.id] = item
        return item

    def get(self, item_id: int) -> Item | None:
        return self._items.get(item_id)

    def find_by_name(self, name: str) -> Item | None:
        return next((i for i in self._items.values() if i.name.lower() == name.lower()), None)

    def list_all(self) -> list[Item]:
        return list(self._items.values())

# phaneendra.c@keka.com


class VehicleEntry:
    def __init__(self) -> None:
        self.vehicles = {}

    def add_vehicle(self,)