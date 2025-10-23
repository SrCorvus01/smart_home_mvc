from typing import List
from . import models

def show_welcome():
    print("=== Smart Home (MVC) - Simulación ===\n")

def show_devices(devices: List[models.Device]):
    print("Dispositivos:")
    for d in devices:
        if isinstance(d, models.Light):
            print(f"- [{d._id}] Light '{d.name}': state={d.state}, brightness={d.brightness}%")
        elif isinstance(d, models.Thermostat):
            print(f"- [{d._id}] Thermostat '{d.name}': temp={d.temperature}°C, target={d.target}°C")
        elif isinstance(d, models.WasteBin):
            print(f"- [{d._id}] Waste '{d.name}': level={d.level}%")
        else:
            print(f"- [{d._id}] {d}")

def show_batteries(batteries: List[models.Battery]):
    print("\nBaterías:")
    for b in batteries:
        status = "FULL" if b.is_full() else f"{b.charge}%"
        print(f"- [{b._id}] capacity={b.capacity} charge={status}")

def show_message(msg: str):
    print("\n" + msg + "\n")

def show_menu():
    print("Opciones:")
    print("1) Listar dispositivos y baterías")
    print("2) Encender/apagar una luz")
    print("3) Cambiar target termostato")
    print("4) Añadir basura a basurero (simular)")
    print("5) Verificar sistema de baterías (requisito parcial)")
    print("0) Salir")
