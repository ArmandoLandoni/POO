from dominio.personaje import Personaje

class Jefe(Personaje):
    def __init__(self, nombre, hp, ataque, defensa):
        super().__init__(nombre, hp, ataque, defensa)
        self._contador_turnos = 0

    def atacar(self, objetivo):
        return objetivo.recibir_dano(self._ataque)

    def actuar(self, oponente):
        self._contador_turnos += 1

        if self._contador_turnos % 3 == 0:
            dano = oponente.recibir_dano(12)
            return (
                f"{self.nombre} ejecutó un ataque devastador contra "
                f"{oponente.nombre} y causó {dano} de daño."
            )

        dano = self.atacar(oponente)
        return f"{self.nombre} atacó a {oponente.nombre} y causó {dano} de daño."