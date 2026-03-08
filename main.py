from data_access import FakeDatabase
from business_logic import StaffModule, FacilityModule, IncidentModule
from presentation import ConsoleApp

if __name__ == "__main__":
    db = FakeDatabase()
    
    staff_module = StaffModule(db)
    facility_module = FacilityModule(db)
    incident_module = IncidentModule(db)
    
    app = ConsoleApp(staff_module, facility_module, incident_module)
    app.run()