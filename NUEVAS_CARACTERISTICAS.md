# 🎮 NUEVAS CARACTERÍSTICAS - Guía Completa

Este documento explica todas las nuevas características agregadas al juego de manera sencilla.

---

## 📋 ÍNDICE

1. [Sistema de Niveles Incrementales](#1-sistema-de-niveles-incrementales)
2. [Movimientos Individuales para Enemigos](#2-movimientos-individuales-para-enemigos)
3. [Sistema Multijugador (3 Jugadores)](#3-sistema-multijugador-3-jugadores)
4. [Sistema de Trucos (Cheats)](#4-sistema-de-trucos-cheats)
5. [Resumen de Archivos Modificados](#5-resumen-de-archivos-modificados)

---

## 1. SISTEMA DE NIVELES INCREMENTALES

### ¿Qué es?
Ahora el juego se vuelve **más difícil automáticamente** cada vez que los jugadores suman puntos. Cada 50 puntos se sube de nivel y aparecen **más enemigos**.

### ¿Cómo funciona?
- **Nivel 0** (0-49 puntos): 1 enemigo por generación
- **Nivel 1** (50-99 puntos): 2 enemigos por generación
- **Nivel 2** (100-149 puntos): 3 enemigos por generación
- **Nivel 3** (150-199 puntos): 4 enemigos por generación
- Y así sucesivamente...

### ¿Dónde se configuró?
**Archivo:** `variables.py`
```python
PUNTOS_POR_NIVEL = 50        # Cada 50 puntos = nuevo nivel
ENEMIGOS_BASE = 1             # Enemigos iniciales
ENEMIGOS_POR_NIVEL = 1        # +1 enemigo por nivel
```

### ¿Dónde se implementó?
**Archivo:** `enemigo.py` - Función `generar_enemigo()`
- Calcula el nivel actual sumando los puntos de todos los jugadores
- Genera la cantidad correcta de enemigos según el nivel

---

## 2. MOVIMIENTOS INDIVIDUALES PARA ENEMIGOS

### ¿Qué es?
Cada enemigo ahora tiene su **propia personalidad** con movimientos únicos. Ya no todos caen igual.

### Tipos de Movimiento

#### 🔵 **RECTO** (30% de probabilidad)
- Cae directamente hacia abajo
- Movimiento simple y predecible

#### 🔀 **ZIGZAG** (25% de probabilidad)
- Se mueve en zigzag mientras cae
- Cambia de dirección cada 20 frames

#### 〰️ **ONDULANTE** (25% de probabilidad)
- Movimiento en forma de onda (sinusoidal)
- Parece que "flota" de lado a lado

#### 🎯 **PERSEGUIDOR** (10% de probabilidad)
- ¡Sigue al jugador más cercano!
- Solo se mueve horizontalmente hacia el jugador

#### ⚡ **ERRÁTICO** (10% de probabilidad)
- Movimiento caótico y aleatorio
- Impredecible y difícil de esquivar

### ¿Dónde se configuró?
**Archivo:** `variables.py`
```python
TIPOS_MOVIMIENTO = ['recto', 'zigzag', 'ondulante', 'perseguidor', 'erratico']
PROBABILIDADES_MOVIMIENTO = [0.3, 0.25, 0.25, 0.1, 0.1]
```

### ¿Dónde se implementó?
**Archivo:** `enemigo.py`
- **Función `generar_enemigo()`**: Asigna tipo aleatorio a cada enemigo
- **Función `actualizar_enemigos()`**: Aplica movimiento según el tipo

---

## 3. SISTEMA MULTIJUGADOR (3 Jugadores)

### ¿Qué es?
¡Ahora pueden jugar **3 personas al mismo tiempo** en la misma computadora! Cada jugador tiene controles diferentes.

### Controles de los Jugadores

#### 👤 **JUGADOR 1 - Azul** (Teclado: Flechas)
- **Movimiento:** Flechas ↑ ↓ ← →
- **Disparar:** SPACE (Barra espaciadora)
- **Color:** Azul
- **Posición inicial:** Izquierda de la pantalla

#### 👤 **JUGADOR 2 - Rojo** (Teclado: WASD)
- **Movimiento:** W (arriba), S (abajo), A (izquierda), D (derecha)
- **Disparar:** F
- **Color:** Rojo
- **Posición inicial:** Centro de la pantalla

#### 👤 **JUGADOR 3 - Verde** (Mouse)
- **Movimiento:** El jugador SIGUE al cursor del mouse automáticamente
- **Disparar:** Click izquierdo
- **Color:** Verde
- **Posición inicial:** Derecha de la pantalla

### Características Multijugador
- ✅ Cada jugador tiene **vidas independientes**
- ✅ Cada jugador tiene **puntos independientes**
- ✅ Cada jugador tiene **proyectiles propios**
- ✅ El juego termina cuando **todos los jugadores mueren**
- ✅ Al final se muestra quién **ganó** (quien tiene más puntos)

### HUD (Interfaz)
En la esquina superior izquierda se muestra:
```
P1: Vidas: 3  Pts: 120  SHIELD
P2: Vidas: 2  Pts: 85
P3: Vidas: 0  Pts: 50   MUERTO
```
- **SHIELD** = Jugador invulnerable temporalmente
- **MUERTO** = Jugador eliminado

### ¿Dónde se configuró?
**Archivo:** `variables.py`
```python
CONTROLES_JUGADORES = {
    'jugador_1': { tipo: 'teclado_flechas', ... },
    'jugador_2': { tipo: 'teclado_wasd', ... },
    'jugador_3': { tipo: 'mouse', ... }
}
```

### ¿Dónde se implementó?
- **`variables.py`**: Configuración de jugadores
- **`movimientos.py`**: Función `actualizar_todos_los_jugadores()`
- **`eventos.py`**: Función `crear_proyectil_jugador()`
- **`actualizacion.py`**: Funciones de colisiones multijugador
- **`renderizado.py`**: Funciones de renderizado multijugador

---

## 4. SISTEMA DE TRUCOS (CHEATS)

### ¿Qué es?
Puedes activar **trucos especiales** escribiendo secuencias de letras durante el juego.

### Lista de Trucos

#### 🛡️ **GOD** - Modo Dios
- **Cómo activar:** Escribe `G-O-D`
- **Efecto:** Invulnerabilidad infinita, no recibes daño
- **Tipo:** Permanente (se activa/desactiva)

#### ⚡ **SPEED** - Velocidad x2
- **Cómo activar:** Escribe `S-P-E-E-D`
- **Efecto:** Todos los jugadores se mueven el doble de rápido
- **Tipo:** Permanente (se activa/desactiva)

#### 🔫 **AMMO** - Disparo Automático
- **Cómo activar:** Escribe `A-M-M-O`
- **Efecto:** Disparas automáticamente muy rápido manteniendo presionada la tecla
- **Tipo:** Permanente (se activa/desactiva)

#### 💥 **NUKE** - Eliminar Enemigos
- **Cómo activar:** Escribe `N-U-K-E`
- **Efecto:** ¡Elimina TODOS los enemigos en pantalla con explosiones!
- **Tipo:** Instantáneo (se ejecuta una sola vez)

#### ❤️ **LIVES** - Vidas Extra
- **Cómo activar:** Escribe `L-I-V-E-S`
- **Efecto:** +10 vidas para TODOS los jugadores
- **Tipo:** Instantáneo (se ejecuta una sola vez)

#### 📈 **LVL** - Subir Nivel
- **Cómo activar:** Escribe `L-V-L`
- **Efecto:** Sube 1 nivel instantáneamente (agrega 50 puntos a cada jugador)
- **Tipo:** Instantáneo (se ejecuta una sola vez)

### Cómo Usar los Trucos
1. **Durante el juego**, simplemente escribe las letras (no necesitas presionarlas todas al mismo tiempo)
2. **Ejemplo:** Para activar GOD, presiona `G`, luego `O`, luego `D`
3. Aparecerá un **mensaje amarillo** en la pantalla confirmando que el truco se activó
4. Los trucos **permanentes** muestran un indicador verde en la esquina superior derecha `[GOD]`

### ¿Dónde se configuró?
**Archivo:** `variables.py`
```python
CHEATS = {
    'god': { secuencia: [pg.K_g, pg.K_o, pg.K_d], ... },
    'speed': { secuencia: [pg.K_s, pg.K_p, pg.K_e, ...], ... },
    # ... etc
}
```

### ¿Dónde se implementó?
**Archivo:** `eventos.py`
- **Función `procesar_cheats()`**: Detecta secuencias de teclas
- **Función `activar_cheat()`**: Ejecuta el efecto del truco

---

## 5. RESUMEN DE ARCHIVOS MODIFICADOS

### 📄 **variables.py**
**Cambios:**
- ✅ Agregadas configuraciones de niveles incrementales
- ✅ Agregadas configuraciones de tipos de movimiento de enemigos
- ✅ Agregadas configuraciones de multijugador (3 jugadores)
- ✅ Agregadas configuraciones de trucos/cheats
- ✅ Modificada función `inicializar_variables()` para crear múltiples jugadores

**Líneas:** ~41-196

---

### 📄 **enemigo.py**
**Cambios:**
- ✅ Modificada función `generar_enemigo()` para:
  - Calcular nivel actual según puntos
  - Generar múltiples enemigos por nivel
  - Asignar tipo de movimiento aleatorio a cada enemigo
- ✅ Modificada función `actualizar_enemigos()` para:
  - Aplicar movimiento según tipo (zigzag, ondulante, perseguidor, etc.)
  - Recibir posiciones de jugadores (para tipo perseguidor)

**Líneas:** ~31-162

---

### 📄 **movimientos.py**
**Cambios:**
- ✅ Agregada función `actualizar_todos_los_jugadores()` (NUEVA)
  - Procesa movimiento de los 3 jugadores simultáneamente
- ✅ Agregada función `actualizar_jugador_teclado()` (NUEVA)
  - Movimiento con inercia (aceleración y fricción)
  - Animación idle (flotación cuando no se mueve)
  - Soporte para cheat SPEED
- ✅ Agregada función `actualizar_jugador_mouse()` (NUEVA)
  - Jugador sigue al cursor suavemente
- ✅ Mantenida función original `actualizar_movimiento_jugador()` (compatibilidad)

**Líneas:** ~23-210

---

### 📄 **eventos.py**
**Cambios:**
- ✅ Agregada función `procesar_cheats()` (NUEVA)
  - Detecta secuencias de teclas para trucos
- ✅ Agregada función `activar_cheat()` (NUEVA)
  - Ejecuta efectos de trucos (NUKE, LIVES, GOD, etc.)
- ✅ Modificada función `procesar_eventos()`
  - Procesa disparos de 3 jugadores (teclado y mouse)
  - Integra sistema de cheats
  - Soporte para cheat AMMO (disparo automático)
- ✅ Agregada función `crear_proyectil_jugador()` (NUEVA)
  - Crea proyectiles individuales para cada jugador

**Líneas:** ~20-278

---

### 📄 **actualizacion.py**
**Cambios:**
- ✅ Agregada función `actualizar_proyectiles_multijugador()` (NUEVA)
  - Actualiza proyectiles de cada jugador
- ✅ Agregada función `detectar_colisiones_multijugador()` (NUEVA)
  - Detecta colisiones y asigna puntos al jugador correcto
- ✅ Agregada función `detectar_colision_jugadores_enemigos()` (NUEVA)
  - Detecta colisiones de todos los jugadores
  - Soporte para cheat GOD (invulnerabilidad)
  - El juego termina cuando todos mueren
- ✅ Modificadas funciones originales para soportar nuevo formato de enemigos (4 elementos)

**Líneas:** ~21-324

---

### 📄 **renderizado.py**
**Cambios:**
- ✅ Agregada función `renderizar_jugador_multijugador()` (NUEVA)
  - Dibuja los 3 jugadores con sus colores distintivos
  - Efecto de parpadeo durante invulnerabilidad
- ✅ Agregada función `renderizar_proyectiles_multijugador()` (NUEVA)
  - Dibuja proyectiles de cada jugador
- ✅ Agregada función `dibujar_hud_multijugador()` (NUEVA)
  - Muestra vidas/puntos de cada jugador
  - Muestra nivel actual
- ✅ Agregada función `renderizar_mensajes_cheats()` (NUEVA)
  - Mensajes temporales de cheats activados
  - Indicadores permanentes de cheats activos
- ✅ Agregada función `dibujar_game_over_multijugador()` (NUEVA)
  - Muestra estadísticas finales
  - Muestra ganador
- ✅ Modificada función `renderizar_juego()` para usar todas las nuevas funciones
- ✅ Modificada función `dibujar_enemigos()` para soportar nuevo formato

**Líneas:** ~28-335

---

### 📄 **principal.py**
**Cambios:**
- ✅ Importadas todas las nuevas funciones multijugador
- ✅ Modificada función `ejecutar_juego()` para:
  - Usar `actualizar_todos_los_jugadores()`
  - Pasar posiciones de jugadores a `actualizar_enemigos()`
  - Usar `actualizar_proyectiles_multijugador()`
  - Usar `detectar_colisiones_multijugador()`
  - Usar `detectar_colision_jugadores_enemigos()`
  - Manejar invulnerabilidad de todos los jugadores

**Líneas:** ~36-141

---

## 🎯 CÓMO PROBAR LAS NUEVAS CARACTERÍSTICAS

### 1. Probar Multijugador
1. Ejecuta el juego: `python principal.py`
2. **Jugador 1:** Usa las flechas para moverte y SPACE para disparar
3. **Jugador 2:** Usa WASD para moverte y F para disparar
4. **Jugador 3:** Mueve el mouse y haz click izquierdo para disparar
5. Observa cómo cada jugador tiene su propio HUD en la esquina

### 2. Probar Sistema de Niveles
1. Juega normalmente y destruye enemigos
2. Cuando llegues a 50 puntos, observa cómo aparecen 2 enemigos a la vez
3. A los 100 puntos aparecerán 3 enemigos
4. El nivel se muestra en la esquina superior derecha

### 3. Probar Movimientos de Enemigos
1. Observa cómo cada enemigo se mueve diferente
2. **Recto:** Cae directamente
3. **Zigzag:** Se mueve de lado a lado
4. **Ondulante:** Hace ondas suaves
5. **Perseguidor:** Te sigue (más raro)
6. **Errático:** Movimiento caótico (más raro)

### 4. Probar Trucos
1. Durante el juego, escribe `G-O-D`
2. Observa el mensaje amarillo "CHEAT: Modo Dios"
3. Ahora eres invulnerable (aparece `[GOD]` en la esquina)
4. Prueba los demás trucos:
   - `SPEED` - Muévete más rápido
   - `NUKE` - Elimina todos los enemigos
   - `LIVES` - +10 vidas
   - `AMMO` - Disparo automático
   - `LVL` - Subir nivel

---

## 🔧 PERSONALIZACIÓN FÁCIL

### Cambiar velocidad de los enemigos
**Archivo:** `variables.py`
```python
VELOCIDAD_ENEMIGO = 5  # Cambia a 10 para enemigos más rápidos
```

### Cambiar puntos necesarios para subir de nivel
**Archivo:** `variables.py`
```python
PUNTOS_POR_NIVEL = 50  # Cambia a 100 para subir más lento
```

### Cambiar cantidad de enemigos por nivel
**Archivo:** `variables.py`
```python
ENEMIGOS_POR_NIVEL = 1  # Cambia a 2 para más enemigos por nivel
```

### Cambiar probabilidades de movimientos
**Archivo:** `variables.py`
```python
# Más enemigos perseguidores (cambia 0.1 a 0.5)
PROBABILIDADES_MOVIMIENTO = [0.2, 0.15, 0.15, 0.5, 0.0]
```

### Cambiar controles de jugadores
**Archivo:** `variables.py` - Busca `CONTROLES_JUGADORES` y modifica las teclas

---

## 📊 ESTADÍSTICAS DEL PROYECTO

- **Archivos modificados:** 7
- **Funciones nuevas agregadas:** 15+
- **Líneas de código agregadas:** ~1000+
- **Características principales:** 4
- **Trucos implementados:** 6
- **Tipos de movimiento de enemigos:** 5
- **Jugadores simultáneos:** 3

---

## ✅ TODO LO QUE SE PUEDE HACER AHORA

✅ Jugar hasta 3 personas simultáneamente
✅ Cada jugador con controles diferentes (flechas, WASD, mouse)
✅ Sistema de niveles automático (más difícil con puntos)
✅ Enemigos con 5 tipos de movimiento diferentes
✅ 6 trucos diferentes para facilitar o modificar el juego
✅ HUD individual para cada jugador
✅ Pantalla de Game Over con ganador y estadísticas
✅ Movimiento con inercia (más realista)
✅ Animación idle (personajes flotan cuando no se mueven)
✅ Sistema de invulnerabilidad temporal al recibir daño
✅ Efecto de parpadeo durante invulnerabilidad

---

## 🎉 ¡LISTO PARA JUGAR!

Todas las características están **100% funcionales** y **comentadas** en el código.

**Para jugar:**
```bash
python principal.py
```

**¡Diviértete!** 🚀🎮
