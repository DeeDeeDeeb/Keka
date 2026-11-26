"""HTTP layer only: receive request -> call service -> return response."""
import logging

from fastapi import APIRouter, status

from app.models import CreateItemRequest, ItemResponse
from app.repository import ItemRepository
from app.service import ItemService

log = logging.getLogger(__name__)
router = APIRouter()

# Simple wiring: one shared repo + service for the whole app
service = ItemService(ItemRepository()) #one shared store for entire app


@router.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(body: CreateItemRequest):
    log.info("POST /items body=%s", body.model_dump())
    return ItemResponse.from_item(service.create(body))


@router.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    log.info("GET /items/%s", item_id)
    return ItemResponse.from_item(service.get(item_id))

@router.post("/vehicleentry",response_model = ItemResponse, status_code = status.HTTP_201_CREATED)
def vehicle_entry (body:VehicleEntryRequest):
    log.info("POST /vehicleentry body=%s",body.model_dump())
    return ItemResponse.from_item(.create(body))
