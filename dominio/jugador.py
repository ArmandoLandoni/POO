from dominio.personaje import Personaje

class Jugador(Personaje):
    def atacar(self, objetivo):
        return objetivo.recibir_dano(self._ataque)