from business_logic import StaffModule, FacilityModule, IncidentModule

class ConsoleApp:
    def __init__(self, staff: StaffModule, facility: FacilityModule, incident: IncidentModule):
        self.staff = staff
        self.facility = facility
        self.incident = incident

    def run(self):
        while True:
            print("\n=== ПУЛЬТ ОХРАННОГО ПРЕДПРИЯТИЯ ===")
            print("1. Управление персоналом")
            print("2. Управление объектами")
            print("3. Управление инцидентами")
            print("0. Выход")
            choice = input("Выберите раздел: ")

            if choice == "1":
                print("\n--- СПИСОК СОТРУДНИКОВ ---")
                for g in self.staff.get_all_guards():
                    duty = "На смене" if g.is_on_duty else "Отдыхает"
                    busy = " (НА ВЫЕЗДЕ)" if g.is_busy else ""
                    print(f"[ID: {g.id}] {g.full_name} | Лицензия: {g.license_level} | {duty}{busy}")
                
                g_id = input("\nВведите ID сотрудника (или Enter для отмены): ")
                if g_id.isdigit():
                    action = input("1 - Начать смену, 2 - Завершить смену: ")
                    if action == "1":
                        print("->", self.staff.start_shift(int(g_id))[1])
                    elif action == "2":
                        print("->", self.staff.end_shift(int(g_id))[1])
            
            elif choice == "2":
                print("\n--- СПИСОК ОБЪЕКТОВ ---")
                for f in self.facility.get_all_facilities():
                    print(f"[ID: {f.id}] {f.name} ({f.address}) | Статус: {f.status}")

                f_id = input("\nВведите ID объекта (или Enter для отмены): ")
                if f_id.isdigit():
                    action = input("1 - Поставить под охрану, 2 - Снять с охраны: ")
                    if action == "1":
                        print("->", self.facility.arm(int(f_id))[1])
                    elif action == "2":
                        print("->", self.facility.disarm(int(f_id))[1])

            elif choice == "3":
                print("\n--- ЖУРНАЛ ИНЦИДЕНТОВ ---")
                incidents = self.incident.get_all_incidents()
                if not incidents:
                    print("Инцидентов нет.")
                else:
                    for i in incidents:
                        status = "ЗАКРЫТ" if i.is_resolved else "АКТИВЕН"
                        print(f"[ID: {i.id}] Объект ID:{i.facility_id} | {i.description} | {status}")

                print("\nДействия: 1 - Новая тревога, 2 - Отбой тревоги, 3 - Удалить ложную")
                action = input("Выберите действие (или Enter для отмены): ")
                
                if action == "1":
                    f_id = input("Введите ID объекта: ")
                    desc = input("Причина тревоги: ")
                    if f_id.isdigit():
                        print("->", self.incident.trigger_alarm(int(f_id), desc)[1])
                elif action == "2":
                    i_id = input("Введите ID инцидента: ")
                    if i_id.isdigit():
                        print("->", self.incident.resolve_incident(int(i_id))[1])
                elif action == "3":
                    i_id = input("Введите ID инцидента: ")
                    if i_id.isdigit():
                        print("->", self.incident.delete_false_alarm(int(i_id))[1])

            elif choice == "0":
                print("Завершение работы...")
                break