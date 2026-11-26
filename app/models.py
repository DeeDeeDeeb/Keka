"""Data shapes: what comes IN (requests), what goes OUT (responses), what we STORE."""
from dataclasses import dataclass
from datetime import datetime

from pydantic import BaseModel, Field #handles validation and serialization of request/response bodies



class VehicleEntryRequest(BaseModel):
    vehicle_number: str = Field(min_length=1,max_length=100)
    vehicle_type: str = Field(literal=True, choices=['CAR','BIKE'])




# ---- Request body (validated automatically by FastAPI/Pydantic) ----
class CreateItemRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    quantity: int = Field(ge=0)          # ge=0 -> must be >= 0
    price: float = Field(gt=0)           # gt=0 -> must be > 0




# ---- Domain object (what lives in storage) ----
@dataclass 
class Item:
    id: int
    name: str
    quantity: int
    price: float
    created_at: datetime

class VehicleEntry:
    vehicle_number:str
    vehicle_type:str
    vehicle_entry_time:datetime
    vehicle_exit_time:datetime
    vehicle_amount:float


# ---- Response body ----
class ItemResponse(BaseModel):
    id: int
    name: str
    quantity: int
    price: float
    created_at: datetime

    @classmethod 
    def from_item(cls, item: Item) -> "ItemResponse":
        return cls(**item.__dict__) #unpacks the dict into the fields of the ItemResponse dataclass

class VehicleEntryResponse(BaseModel):
    vehicle_number:str
    vehicle_type:str
    vehicle_entry_time:datetime
    vehicle_exit_time:datetime
    vehicle_amount:float

    @classmethod 
    def from_vehicle_entry(cls, vehicle_entry: VehicleEntry) -> "VehicleEntryResponse":
        return cls(**vehicle_entry.__dict__) #unpacks the dict into the fields of the ItemResponse dataclass