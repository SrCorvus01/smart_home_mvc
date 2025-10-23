from .repository import SimpleJsonRepository
from .controllers import HomeController
from . import views

def run_app():
    repo = SimpleJsonRepository()
    controller = HomeController(repo)

    views.show_welcome()

    while True:
        views.show_menu()
        choice = input("Selecciona opción: ").strip()
        if choice == "1":
            controller.list_state()
        elif choice == "2":
            device_id = input("ID de la luz (ej: light_1): ").strip()
            msg = controller.toggle_light(device_id)
            views.show_message(msg)
        elif choice == "3":
            tid = input("ID del termostato (ej: temp_1): ").strip()
            try:
                target = float(input("Nuevo target (°C): ").strip())
                msg = controller.set_thermostat_target(tid, target)
            except ValueError:
                msg = "Valor inválido para temperatura."
            views.show_message(msg)
        elif choice == "4":
            wid = input("ID del basurero (ej: waste_1): ").strip()
            try:
                amt = int(input("Cantidad a agregar (1-100): ").strip())
                msg = controller.add_waste(wid, amt)
            except ValueError:
                msg = "Valor inválido para cantidad."
            views.show_message(msg)
        elif choice == "5":
            msg = controller.require_battery_and_report()
            views.show_message(msg)
        elif choice == "0":
            print("Saliendo...")
            break
        else:
            print("Opción no reconocida. Intenta de nuevo.")
