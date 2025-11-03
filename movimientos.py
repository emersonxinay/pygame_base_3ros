# ============================================================================
# ARCHIVO: movimientos.py
# ============================================================================
"""
Módulo de control de movimiento del jugador.
Gestiona el desplazamiento del jugador y los límites de la pantalla.

MODIFICADO: Ahora incluye:
- Sistema MULTIJUGADOR (3 jugadores simultáneos)
- 3 tipos de control diferentes: Flechas, WASD, Mouse
- Movimiento con inercia (aceleración y fricción)
- Animación idle (flotación cuando no se mueve)
"""
import pygame as pg
import math  # NUEVO: Para animación idle
from variables import VELOCIDAD_JUGADOR, ANCHO_VENTANA, ALTO_VENTANA


# ============================================================================
# NUEVA CARACTERÍSTICA: Función principal para MULTIJUGADOR
# ============================================================================

def actualizar_todos_los_jugadores(estado):
    """
    NUEVA FUNCIÓN: Actualiza el movimiento de TODOS los jugadores simultáneamente.

    Soporta 3 tipos de control diferentes:
    - Jugador 1: Teclado con flechas (↑↓←→)
    - Jugador 2: Teclado WASD
    - Jugador 3: Mouse (sigue el cursor)

    Args:
        estado (dict): Estado completo del juego con todos los jugadores.
    """
    # Obtener inputs del sistema
    teclas = pg.key.get_pressed()
    mouse_pos = pg.mouse.get_pos()

    # Procesar cada jugador según su tipo de control
    for nombre, datos_jugador in estado['jugadores'].items():
        # Saltar jugadores que ya fueron eliminados
        if not datos_jugador['activo']:
            continue

        tipo_control = datos_jugador['tipo_control']

        # Aplicar el movimiento según el tipo de control
        if tipo_control in ['teclado_flechas', 'teclado_wasd']:
            actualizar_jugador_teclado(datos_jugador, teclas, estado)
        elif tipo_control == 'mouse':
            actualizar_jugador_mouse(datos_jugador, mouse_pos, estado)

        # Aplicar límites de pantalla
        aplicar_limites_ventana(datos_jugador['rect'])


# ============================================================================
# NUEVA CARACTERÍSTICA: Movimiento con teclado (con inercia)
# ============================================================================

def actualizar_jugador_teclado(datos_jugador, teclas, estado):
    """
    NUEVA FUNCIÓN: Controla jugadores con teclado usando sistema de INERCIA.

    El movimiento tiene aceleración y fricción para un movimiento más suave y realista.

    Args:
        datos_jugador (dict): Datos del jugador a actualizar.
        teclas (pg.key.ScancodeWrapper): Estado de las teclas.
        estado (dict): Estado del juego (para acceder a cheats).
    """
    rect = datos_jugador['rect']
    controles = datos_jugador['controles']

    # Configuración de física
    aceleracion = 0.8
    friccion = 0.85
    velocidad_maxima = VELOCIDAD_JUGADOR

    # CHEAT: Velocidad x2 si está activo
    if estado.get('cheats_activos', {}).get('speed', False):
        velocidad_maxima *= 2

    # ========================================================================
    # Movimiento HORIZONTAL con inercia
    # ========================================================================
    if teclas[controles['izquierda']]:
        datos_jugador['vel_x'] = max(
            datos_jugador['vel_x'] - aceleracion,
            -velocidad_maxima
        )
    elif teclas[controles['derecha']]:
        datos_jugador['vel_x'] = min(
            datos_jugador['vel_x'] + aceleracion,
            velocidad_maxima
        )
    else:
        # Aplicar fricción cuando no se presiona ninguna tecla
        datos_jugador['vel_x'] *= friccion

    # ========================================================================
    # Movimiento VERTICAL con inercia
    # ========================================================================
    if teclas[controles['arriba']]:
        datos_jugador['vel_y'] = max(
            datos_jugador['vel_y'] - aceleracion,
            -velocidad_maxima
        )
    elif teclas[controles['abajo']]:
        datos_jugador['vel_y'] = min(
            datos_jugador['vel_y'] + aceleracion,
            velocidad_maxima
        )
    else:
        # Aplicar fricción cuando no se presiona ninguna tecla
        datos_jugador['vel_y'] *= friccion

    # ========================================================================
    # Aplicar velocidad a la posición
    # ========================================================================
    rect.x += datos_jugador['vel_x']
    rect.y += datos_jugador['vel_y']

    # ========================================================================
    # NUEVA CARACTERÍSTICA: Animación IDLE (flotación cuando no se mueve)
    # ========================================================================
    moviendo = any([
        teclas[controles['izquierda']],
        teclas[controles['derecha']],
        teclas[controles['arriba']],
        teclas[controles['abajo']]
    ])

    if not moviendo:
        # Flotación suave usando seno
        tiempo = pg.time.get_ticks() - datos_jugador.get('tiempo_idle', 0)
        offset_y = math.sin(tiempo * 0.003) * 2  # Flotación de 2 píxeles
        rect.y += offset_y
    else:
        datos_jugador['tiempo_idle'] = pg.time.get_ticks()


# ============================================================================
# NUEVA CARACTERÍSTICA: Movimiento con MOUSE
# ============================================================================

def actualizar_jugador_mouse(datos_jugador, mouse_pos, estado):
    """
    NUEVA FUNCIÓN: Controla jugador 3 con el MOUSE.

    El jugador SIGUE al cursor del mouse suavemente.

    Args:
        datos_jugador (dict): Datos del jugador a actualizar.
        mouse_pos (tuple): Posición (x, y) del cursor del mouse.
        estado (dict): Estado del juego (para acceder a cheats).
    """
    rect = datos_jugador['rect']
    mouse_x, mouse_y = mouse_pos

    # Calcular vector hacia el mouse
    dx = mouse_x - rect.centerx
    dy = mouse_y - rect.centery

    # Calcular distancia al mouse
    distancia = (dx**2 + dy**2) ** 0.5

    # Solo mover si está lo suficientemente lejos
    if distancia > 10:
        # Velocidad proporcional a la distancia (movimiento suave)
        velocidad_base = min(VELOCIDAD_JUGADOR, distancia * 0.1)

        # CHEAT: Velocidad x2 si está activo
        if estado.get('cheats_activos', {}).get('speed', False):
            velocidad_base *= 2

        # Normalizar y aplicar velocidad
        if distancia > 0:
            rect.x += (dx / distancia) * velocidad_base
            rect.y += (dy / distancia) * velocidad_base


# ============================================================================
# Función original (mantenida para compatibilidad)
# ============================================================================

def actualizar_movimiento_jugador(jugador):
    """
    FUNCIÓN ORIGINAL: Mantiene compatibilidad con código anterior.

    Actualiza la posición del jugador basándose en las teclas presionadas.
    Mantiene al jugador dentro de los límites de la ventana.

    Args:
        jugador (pg.Rect): Rectángulo que representa al jugador.
    """
    teclas = pg.key.get_pressed()

    # Aplicar movimiento según teclas presionadas
    if teclas[pg.K_LEFT]:
        jugador.x -= VELOCIDAD_JUGADOR
    if teclas[pg.K_RIGHT]:
        jugador.x += VELOCIDAD_JUGADOR
    if teclas[pg.K_UP]:
        jugador.y -= VELOCIDAD_JUGADOR
    if teclas[pg.K_DOWN]:
        jugador.y += VELOCIDAD_JUGADOR

    # Aplicar límites de la ventana
    aplicar_limites_ventana(jugador)


def aplicar_limites_ventana(jugador):
    """
    Restringe la posición del jugador para que no salga de los límites de la ventana.

    Args:
        jugador (pg.Rect): Rectángulo que representa al jugador.
    """
    jugador.x = max(0, min(jugador.x, ANCHO_VENTANA - jugador.width))
    jugador.y = max(0, min(jugador.y, ALTO_VENTANA - jugador.height))
