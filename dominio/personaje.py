from abc import ABC, abstractmethod

class Personaje(ABC):
    def __init__(self, nombre, hp, ataque, defensa):
        self._nombre = nombre
        self._hp_max = hp
        self._hp = hp
        self._ataque = ataque
        self._defensa = defensa
        self._defendiendo = False

    @property
    def nombre(self):
        return self._nombre

    def esta_vivo(self):
        return self._hp > 0

    def recibir_dano(self, cantidad):
        if self._defendiendo:
            cantidad = cantidad // 2

        dano_real = max(1, cantidad - self._defensa)
        self._hp -= dano_real

        if self._hp < 0:
            self._hp = 0

        self._defendiendo = False
        return dano_real

    @abstractmethod
    def atacar(self, objetivo):
        pass

    def defender(self):
        self._defendiendo = True

    def curar(self, cantidad):
        self._hp += cantidad
        if self._hp > self._hp_max:
            self._hp = self._hp_max

    def estado(self):
        return f"{self._nombre} HP: {self._hp}/{self._hp_max}"