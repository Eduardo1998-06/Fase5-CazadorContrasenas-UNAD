# 🎮 Juego Interactivo: Cazador de Contraseñas (Fase 5)

**Curso:** Programación (Código: 213023)  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)  
**Escuela:** Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)  
**Estudiante:** Alberto Eduardo Ávila Hernández  
**Grupo:** 213023_503  
**Tutor:** Jorge Eduardo Ospina  
**Fecha:** Diciembre de 2026  

---

## 📝 Descripción del Proyecto
El **Cazador de Contraseñas** es un juego interactivo desarrollado en **Python** bajo el paradigma de **Programación Orientada a Objetos (POO)**. El objetivo del jugador es generar contraseñas seguras y aleatorias que cumplan con estrictos criterios de validación para abrir diferentes tipos de cofres y acumular la mayor cantidad de puntos posible.

El sistema demuestra el uso práctico de **abstracción, encapsulamiento, herencia, polimorfismo y manejo defensivo de excepciones personalizadas**.

---

## 🛠️ Estructura del Código (POO)

El proyecto está organizado en las siguientes clases principales:

1. **`ExcepcionCazador` y subclases:** Jerarquía de excepciones personalizadas (`LongitudInvalidaError`, `CaracteresInsuficientesError`, `CaracteresRepetidosError`) para capturar fallos de validación o entradas erróneas.
2. **`Contraseña`:** Clase encargada de la generación aleatoria (`random`) y validación estricta de 5 reglas de seguridad:
   - Longitud mínima de 8 caracteres.
   - Al menos una letra mayúscula.
   - Al menos una letra minúscula.
   - Al menos un número.
   - Al menos un carácter especial obligatorio (`¿¡?=)(/¨*+-%&$#!.`).
   - Cero caracteres repetidos.
3. **`Cofre` (Clase Abstracta) y Subclases:**
   - **`CofreComun`:** +10 puntos.
   - **`CofreRaro`:** +25 puntos.
   - **`CofreLegendario`:** +50 puntos (Bonus especial para contraseñas de 15+ caracteres).
   - **`CofreMaldito`:** -20 puntos (Penalización por contraseñas o entradas inválidas).
4. **`JuegoCazador`:** Clase gestora que administra el flujo del juego por rondas, control de puntaje acumulado y manejo de excepciones.

---

## 🚀 Requisitos e Instalación

### Requisitos:
* Python 3.10 o superior (no requiere librerías externas de terceros).

### Ejecución:
1. Clona o descarga este repositorio:
   ```bash
   git clone [suspicious link removed]
