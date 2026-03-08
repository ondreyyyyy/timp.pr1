from datetime import datetime
from data_access import FakeDatabase

class StaffModule:
    def __init__(self, db: FakeDatabase):
        self.db = db

    def get_all_guards(self):
        return self.db.get_all_guards()

    def start_shift(self, guard_id: int) -> tuple[bool, str]:
        guard = self.db.get_guard_by_id(guard_id)
        if not guard:
            return False, "Сотрудник не найден."
        guard.is_on_duty = True
        self.db.update_guard(guard)
        return True, f"{guard.full_name} заступил на дежурство."

    def end_shift(self, guard_id: int) -> tuple[bool, str]:
        guard = self.db.get_guard_by_id(guard_id)
        if not guard:
            return False, "Сотрудник не найден."
        if guard.is_busy:
            return False, "Сотрудник на выезде."
        guard.is_on_duty = False
        self.db.update_guard(guard)
        return True, f"{guard.full_name} снят с дежурства."

class FacilityModule:
    def __init__(self, db: FakeDatabase):
        self.db = db

    def get_all_facilities(self):
        return self.db.get_all_facilities()

    def arm(self, facility_id: int) -> tuple[bool, str]:
        facility = self.db.get_facility_by_id(facility_id)
        if not facility:
            return False, "Объект не найден."
        facility.status = "Armed"
        self.db.update_facility(facility)
        return True, f"Объект {facility.name} под охраной."

    def disarm(self, facility_id: int) -> tuple[bool, str]:
        facility = self.db.get_facility_by_id(facility_id)
        if not facility:
            return False, "Объект не найден."
        facility.status = "Disarmed"
        self.db.update_facility(facility)
        return True, f"Объект {facility.name} снят с охраны."

class IncidentModule:
    def __init__(self, db: FakeDatabase):
        self.db = db

    def get_all_incidents(self):
        return self.db.get_all_incidents()

    def trigger_alarm(self, facility_id: int, description: str) -> tuple[bool, str]:
        facility = self.db.get_facility_by_id(facility_id)
        if not facility:
            return False, "Объект не найден."

        facility.status = "Alarm"
        self.db.update_facility(facility)
        timestamp = datetime.now()

        available_guards = [g for g in self.db.get_all_guards() if g.is_on_duty and not g.is_busy]
        
        if not available_guards:
            self.db.create_incident(facility_id, timestamp, description, None)
            return False, "Нет свободных экипажей."

        guard = available_guards[0]
        guard.is_busy = True
        self.db.update_guard(guard)
        
        self.db.create_incident(facility_id, timestamp, description, guard.id)
        return True, f"Тревога. Выехал: {guard.full_name}."

    def resolve_incident(self, incident_id: int) -> tuple[bool, str]:
        incident = self.db.get_incident_by_id(incident_id)
        if not incident:
            return False, "Инцидент не найден."

        incident.is_resolved = True
        self.db.update_incident(incident)
        
        if incident.assigned_guard_id:
            guard = self.db.get_guard_by_id(incident.assigned_guard_id)
            guard.is_busy = False
            self.db.update_guard(guard)
                
        facility = self.db.get_facility_by_id(incident.facility_id)
        if facility and facility.status == "Alarm":
            facility.status = "Armed"
            self.db.update_facility(facility)
            
        return True, "Инцидент закрыт."

    def delete_false_alarm(self, incident_id: int) -> tuple[bool, str]:
        success = self.db.delete_incident(incident_id)
        if success:
            return True, "Ложная тревога удалена."
        return False, "Инцидент не найден."