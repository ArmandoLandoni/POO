from dominio.personaje import Personaje

class Enemigo(Personaje):
    def atacar(self, objetivo):
        return objetivo.recibir_dano(self._ataque)

    def actuar(self, oponente):
        dano = self.atacar(oponente)
        return f"{self.nombre} atacó a {oponente.nombre} y causó {dano} de daño."