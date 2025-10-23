from dataclasses import dataclass
from typing import Optional

@dataclass
class Device:
    _id: str
    name: str
    type: str

@dataclass
class Light(Device):
    state: str  # 'on' or 'off'
    brightness: int  # 0-100

    def turn_on(self):
        self.state = "on"

    def turn_off(self):
        self.state = "off"

    def toggle(self):
        self.state = "off" if self.state == "on" else "on"

@dataclass
class Thermostat(Device):
    temperature: float
    target: float

    def set_target(self, new_target: float):
        self.target = new_target

@dataclass
class WasteBin(Device):
    level: int  # 0-100 porcentaje

    def add_waste(self, amount: int):
        self.level = min(100, self.level + amount)

    def empty(self):
        self.level = 0

@dataclass
class Battery:
    _id: str
    capacity: int
    charge: int  # 0-100

    def is_full(self) -> bool:
        return self.charge >= 100

    def consume(self, amount: int):
        self.charge = max(0, self.charge - amount)

    def charge_up(self, amount: int):
        self.charge = min(self.capacity, self.charge + amount)
