from datetime import datetime
from typing import Optional
from domain import Guard, Facility, Incident

class FakeDatabase:
    def __init__(self):
        self.guards = [
            Guard(1, "Иванов И.И.", 4),
            Guard(2, "Петров П.П.", 6)
        ]
        self.facilities = [
            Facility(1, "Склад №1", "ул. Промышленная, 10"),
            Facility(2, "Офис 'Бета'", "пр. Ленина, 45")
        ]
        self.incidents = []
        self._incident_id_counter = 1

    def get_all_guards(self):
        return self.guards

    def get_guard_by_id(self, guard_id: int):
        return next((g for g in self.guards if g.id == guard_id), None)

    def update_guard(self, guard: Guard):
        for i, g in enumerate(self.guards):
            if g.id == guard.id:
                self.guards[i] = guard
                break

    def get_all_facilities(self):
        return self.facilities

    def get_facility_by_id(self, facility_id: int):
        return next((f for f in self.facilities if f.id == facility_id), None)

    def update_facility(self, facility: Facility):
        for i, f in enumerate(self.facilities):
            if f.id == facility.id:
                self.facilities[i] = facility
                break

    def get_all_incidents(self):
        return self.incidents

    def get_incident_by_id(self, incident_id: int):
        return next((i for i in self.incidents if i.id == incident_id), None)

    def create_incident(self, facility_id: int, timestamp: datetime, description: str, guard_id: Optional[int]) -> Incident:
        inc = Incident(self._incident_id_counter, facility_id, timestamp, description, guard_id)
        self.incidents.append(inc)
        self._incident_id_counter += 1
        return inc

    def update_incident(self, incident: Incident):
        for i, inc in enumerate(self.incidents):
            if inc.id == incident.id:
                self.incidents[i] = incident
                break

    def delete_incident(self, incident_id: int) -> bool:
        original_len = len(self.incidents)
        self.incidents = [i for i in self.incidents if i.id != incident_id]
        return len(self.incidents) < original_len