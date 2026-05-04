from dominio.jugador import Jugador
from dominio.enemigo import Enemigo
from dominio.jefe import Jefe
from interfaz.consola import Consola

class Juego:
    def __init__(self):
        self._consola = Consola()
        self._jugador = Jugador("P", 24, 6, 2)
        self._enemigos = [
            Enemigo("Marioneta sin nombre", 10, 4, 1),
            Enemigo("El rey de las marionetas", 13, 5, 1),
            Jefe("Geppetto", 18, 6, 2)
        ]

    def iniciar(self):
        self._consola.mostrar_mensaje("=== LIES OF P: DESPERTAR DE LAS MARIONETAS ===")
        self._consola.mostrar_mensaje("Derrotá a todos los enemigos para llegar al final.\n")

        for enemigo in self._enemigos:
            self._consola.mostrar_mensaje(f"Aparece {enemigo.nombre}.")
            self.combatir(enemigo)

            if not self._jugador.esta_vivo():
                self._consola.mostrar_mensaje("\nHas sido derrotado.")
                self._consola.mostrar_mensaje("Fin del juego.")
                return

            self._consola.mostrar_mensaje(f"\nDerrotaste a {enemigo.nombre}.\n")

            if enemigo != self._enemigos[-1]:
                self._jugador.curar(4)
                self._consola.mostrar_mensaje(
                    f"{self._jugador.nombre} recuperó 4 HP. ({self._jugador.estado()})\n"
                )

        self._consola.mostrar_mensaje("Has superado a todos tus enemigos.")
        self._consola.mostrar_mensaje("Geppetto ha caído. Ganaste la partida.")

    def combatir(self, enemigo):
        while self._jugador.esta_vivo() and enemigo.esta_vivo():
            self._consola.mostrar_estado_combate(self._jugador, enemigo)

            accion = self._consola.pedir_accion_jugador()

            if accion == 1:
                dano = self._jugador.atacar(enemigo)
                self._consola.mostrar_mensaje(
                    f"{self._jugador.nombre} atacó a {enemigo.nombre} y causó {dano} de daño."
                )
            else:
                self._jugador.defender()
                self._consola.mostrar_mensaje(
                    f"{self._jugador.nombre} se puso en posición defensiva."
                )

            if enemigo.esta_vivo():
                mensaje_enemigo = enemigo.actuar(self._jugador)
                self._consola.mostrar_mensaje(mensaje_enemigo)