class Consola:
    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_estado_combate(self, jugador, enemigo):
        print("\n--- ESTADO DEL COMBATE ---")
        print(jugador.estado())
        print(enemigo.estado())
        print()

    def pedir_accion_jugador(self):
        while True:
            print("Elegí una acción:")
            print("[1] Atacar")
            print("[2] Defender")
            accion = int(input())

            if accion in (1, 2):
                return accion

            print("Opción inválida. Intentá de nuevo.\n")