from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Guard:
    id: int
    full_name: str
    license_level: int
    is_on_duty: bool = False
    is_busy: bool = False

@dataclass
class Facility:
    id: int
    name: str
    address: str
    status: str = "Disarmed"

@dataclass
class Incident:
    id: int
    facility_id: int
    timestamp: datetime
    description: str
    assigned_guard_id: Optional[int]
    is_resolved: bool = False