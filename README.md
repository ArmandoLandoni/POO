# 🎮 Juego de Combate en Consola (POO - Python)

Proyecto de un **juego de combate por turnos en consola**, desarrollado en Python utilizando **Programación Orientada a Objetos (POO)** y una arquitectura modular por capas.

---

## 📌 Descripción

El jugador se enfrenta a una serie de enemigos en combates por turnos.
En cada turno puede elegir entre:

* ⚔️ Atacar
* 🛡️ Defender

El objetivo es derrotar a todos los enemigos, incluyendo un jefe final con mecánicas especiales.

---

## 🧠 Conceptos aplicados

* Programación Orientada a Objetos (POO)
* Herencia y polimorfismo
* Clases abstractas (`ABC`)
* Encapsulamiento
* Separación por capas (dominio, interfaz, motor)

---

## 🏗️ Estructura del proyecto

```bash
POO/
│── dominio/
│   ├── personaje.py   # Clase base abstracta
│   ├── jugador.py     # Jugador
│   ├── enemigo.py     # Enemigos normales
│   ├── jefe.py        # Jefe con habilidad especial
│
│── interfaz/
│   ├── consola.py     # Entrada/salida por consola
│
│── motor/
│   ├── juego.py       # Lógica principal del juego
│
│── main.py            # Punto de entrada
│── README.md
```

---

## ⚔️ Mecánicas del juego

### 🧍 Jugador

* Puede **atacar** o **defenderse**
* Se cura parcialmente después de cada combate

### 👾 Enemigos

* Atacan automáticamente en su turno

### 👑 Jefe

* Cada 3 turnos ejecuta un **ataque especial más fuerte**

---

## 🛡️ Sistema de combate

* El daño se calcula considerando:

  * Ataque del atacante
  * Defensa del objetivo
* Si el personaje se está defendiendo:

  * Recibe **menos daño**
* Siempre se hace al menos **1 punto de daño**

---

## ▶️ Ejecución

```bash
python main.py
```

---

## 🕹️ Ejemplo de interacción

```text
Elegí una acción:
[1] Atacar
[2] Defender
```

---

## 🚀 Objetivo del proyecto

Este proyecto fue desarrollado para:

* Practicar **POO en Python**
* Diseñar un sistema modular y escalable
* Implementar lógica de combate por turnos
* Separar responsabilidades (dominio, interfaz, motor)

---

## 🧑‍💻 Autor

Armando Landoni
