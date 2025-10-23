from typing import Optional
from .repository import SimpleJsonRepository
from . import models, views

class HomeController:
    def __init__(self, repo: SimpleJsonRepository):
        self.repo = repo

    # Operaciones de consulta
    def list_state(self):
        devices = self.repo.get_all_devices()
        batteries = self.repo.get_all_batteries()
        views.show_devices(devices)
        views.show_batteries(batteries)

    # Lógica para encender/apagar luz
    def toggle_light(self, light_id: str) -> str:
        d = self.repo.find_device(light_id)
        if d is None:
            return f"No existe dispositivo con id '{light_id}'"
        if not isinstance(d, models.Light):
            return f"El dispositivo {light_id} no es una luz."
        d.toggle()
        return f"Luz '{d.name}' ahora está {d.state}."

    def set_thermostat_target(self, t_id: str, new_target: float) -> str:
        d = self.repo.find_device(t_id)
        if d is None:
            return f"No existe dispositivo con id '{t_id}'"
        if not isinstance(d, models.Thermostat):
            return f"El dispositivo {t_id} no es un termostato."
        d.set_target(new_target)
        return f"Termostato '{d.name}' objetivo puesto a {d.target}°C."

    def add_waste(self, w_id: str, amount: int) -> str:
        d = self.repo.find_device(w_id)
        if d is None:
            return f"No existe dispositivo con id '{w_id}'"
        if not isinstance(d, models.WasteBin):
            return f"El dispositivo {w_id} no es un contenedor de residuos."
        d.add_waste(amount)
        return f"Basura '{d.name}' ahora tiene {d.level}%."

    # Requisito parcial: al menos una batería cargada al 100%
    def check_battery_requirement(self) -> bool:
        batteries = self.repo.get_all_batteries()
        for b in batteries:
            if b.is_full():
                return True
        return False

    def require_battery_and_report(self) -> str:
        ok = self.check_battery_requirement()
        if ok:
            return "Requisito OK: hay al menos una batería al 100%."
        else:
            return "Requisito FALLÓ: NO hay baterías al 100%."

