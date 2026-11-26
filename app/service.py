"""Business rules live HERE. No HTTP stuff (no status codes, no Request objects)."""
import logging
from datetime import datetime, timezone

from app.errors import ConflictError, NotFoundError
from app.models import CreateItemRequest, Item
from app.repository import ItemRepository

log = logging.getLogger(__name__)


class ItemService:
    def __init__(self, repo: ItemRepository) -> None:
        self.repo = repo

    def create(self, req: CreateItemRequest) -> Item:
        name = req.name.strip()

        # Example business rule: names must be unique
        if self.repo.find_by_name(name):
            raise ConflictError(f"Item '{name}' already exists")

        item = Item(id=self.repo.next_id(), 
                    name=name, 
                    quantity=req.quantity, 
                    price=req.price, 
                    created_at=datetime.now(timezone.utc))
        self.repo.save(item)
        log.info("Created item id=%s name=%s qty=%s", item.id, item.name, item.quantity)
        return item

    def get(self, item_id: int) -> Item:
        item = self.repo.get(item_id)
        if item is None:
            raise NotFoundError(f"Item {item_id} not found")
        return item

class VehicleEntry:
    def __init__(self,repo:VehicleEntry) -> None:
        self.repo = repo


    def add_vehicle(self,req:VehicleEntryRequest) -> Vehicle:

        vehicle = Vehicle(
            ticket = self.repo.next_id(),
            vehicle_number = vehicle_number,
            vehicle_type = vehicle_type,
            vehicle_entry_time = datetime.now(timezone.utc))
        self.repo.save(vehicle)
        log.info("Created ticket number=%s",vehicle.ticket)

        
        if self.repo.add_ve(vehicle_number):
            raise Error(f"Item '{name}' already exists")


        i

    
