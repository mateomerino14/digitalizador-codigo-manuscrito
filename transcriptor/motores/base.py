from abc import ABC, abstractmethod


class MotorHTR(ABC):
    nombre = "base"

    @abstractmethod
    def disponible(self): ...

    @abstractmethod
    def reconocer(self, ruta): ...
