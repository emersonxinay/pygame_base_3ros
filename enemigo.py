# ============================================================================
# ARCHIVO: enemigo.py
# ============================================================================
"""
Módulo de gestión de enemigos.
Controla la generación, actualización y movimiento de enemigos.

MODIFICADO: Ahora incluye:
- Sistema de niveles incrementales (más enemigos por nivel)
- Movimientos individuales para cada enemigo (5 tipos diferentes)
"""
import pygame as pg
import random
import math  # NUEVO: Para movimientos ondulantes
from variables import (
    INTERVALO_GENERACION_ENEMIGO,
    TAMANO_ENEMIGO,
    VELOCIDAD_ENEMIGO,
    ANCHO_VENTANA,
    ALTO_VENTANA,
    # NUEVAS IMPORTACIONES para sistema de niveles
    PUNTOS_POR_NIVEL,
    ENEMIGOS_BASE,
    ENEMIGOS_POR_NIVEL,
    # NUEVAS IMPORTACIONES para movimientos individuales
    TIPOS_MOVIMIENTO,
    PROBABILIDADES_MOVIMIENTO
)


def generar_enemigo(estado):
    """
    MODIFICADO: Genera enemigos con SISTEMA DE NIVELES INCREMENTALES y MOVIMIENTOS INDIVIDUALES.

    NUEVA CARACTERÍSTICA 1: Más enemigos por nivel
    - Calcula el nivel actual basado en los puntos totales
    - Genera más enemigos según el nivel alcanzado

    NUEVA CARACTERÍSTICA 2: Movimientos individuales
    - Cada enemigo recibe un tipo de movimiento aleatorio
    - Tipos: recto, zigzag, ondulante, perseguidor, errático

    Args:
        estado (dict): Diccionario con el estado actual del juego.
    """
    tiempo_actual = pg.time.get_ticks()

    if tiempo_actual - estado['ultimo_enemigo'] > INTERVALO_GENERACION_ENEMIGO:
        # ====================================================================
        # NUEVA CARACTERÍSTICA: Calcular nivel y cantidad de enemigos
        # ====================================================================
        # Obtener puntos totales de todos los jugadores
        puntos_totales = sum(j['puntos'] for j in estado['jugadores'].values())
        nivel_actual = puntos_totales // PUNTOS_POR_NIVEL

        # Calcular cantidad de enemigos según el nivel
        cantidad_enemigos = ENEMIGOS_BASE + (nivel_actual * ENEMIGOS_POR_NIVEL)

        # Generar múltiples enemigos según el nivel
        for _ in range(cantidad_enemigos):
            x_enemigo = random.randint(0, ANCHO_VENTANA - TAMANO_ENEMIGO - 10)
            enemigo = pg.Rect(x_enemigo, -40, TAMANO_ENEMIGO, TAMANO_ENEMIGO)

            # ================================================================
            # NUEVA CARACTERÍSTICA: Asignar tipo de movimiento aleatorio
            # ================================================================
            tipo_movimiento = random.choices(TIPOS_MOVIMIENTO, weights=PROBABILIDADES_MOVIMIENTO)[0]

            # Datos específicos para cada tipo de movimiento
            datos_movimiento = {
                'tiempo_inicio': tiempo_actual,
                'posicion_inicial_x': x_enemigo,
                'contador': 0,
                'direccion': random.choice([-1, 1]),  # Para zigzag y errático
                'amplitud': random.randint(30, 80),   # Para ondulante (ancho de onda)
                'frecuencia': random.uniform(0.02, 0.05),  # Para ondulante (velocidad de onda)
            }

            # Agregar enemigo con su tipo de movimiento y datos
            # Formato: (rect, velocidad, tipo, datos)
            estado['enemigos'].append((enemigo, VELOCIDAD_ENEMIGO, tipo_movimiento, datos_movimiento))

        estado['ultimo_enemigo'] = tiempo_actual


def actualizar_enemigos(enemigos, jugadores_pos=None):
    """
    MODIFICADO: Actualiza enemigos con MOVIMIENTOS INDIVIDUALES según su tipo.

    NUEVA CARACTERÍSTICA: 5 tipos de movimiento diferentes:
    - 'recto': Solo cae verticalmente
    - 'zigzag': Se mueve en zigzag mientras cae
    - 'ondulante': Movimiento sinusoidal (onda)
    - 'perseguidor': Sigue al jugador más cercano en el eje X
    - 'erratico': Movimiento aleatorio caótico

    Args:
        enemigos (list): Lista de tuplas (enemigo, velocidad, tipo, datos).
        jugadores_pos (list): Lista opcional de posiciones (x, y) de los jugadores.
    """
    for enemigo, vel, tipo, datos in enemigos[:]:
        # ====================================================================
        # Movimiento vertical base (todos caen)
        # ====================================================================
        enemigo.y += vel

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Movimiento horizontal según tipo
        # ====================================================================

        if tipo == 'zigzag':
            # Movimiento en zigzag: cambia de dirección periódicamente
            datos['contador'] += 1
            if datos['contador'] % 20 == 0:  # Cambiar cada 20 frames
                datos['direccion'] *= -1
            enemigo.x += datos['direccion'] * 3

        elif tipo == 'ondulante':
            # Movimiento sinusoidal (onda suave)
            tiempo = pg.time.get_ticks() - datos['tiempo_inicio']
            offset_x = math.sin(tiempo * datos['frecuencia']) * datos['amplitud']
            enemigo.x = datos['posicion_inicial_x'] + offset_x

        elif tipo == 'perseguidor':
            # Persigue al jugador más cercano en el eje X
            if jugadores_pos:
                # Encontrar jugador más cercano
                distancia_min = float('inf')
                jugador_mas_cercano_x = None

                for jx, jy in jugadores_pos:
                    distancia = abs(enemigo.centerx - jx)
                    if distancia < distancia_min:
                        distancia_min = distancia
                        jugador_mas_cercano_x = jx

                # Moverse hacia el jugador
                if jugador_mas_cercano_x:
                    if enemigo.centerx < jugador_mas_cercano_x:
                        enemigo.x += 2
                    elif enemigo.centerx > jugador_mas_cercano_x:
                        enemigo.x -= 2

        elif tipo == 'erratico':
            # Movimiento aleatorio impredecible
            datos['contador'] += 1
            if datos['contador'] % 10 == 0:  # Cambiar cada 10 frames
                datos['direccion'] = random.choice([-2, -1, 0, 1, 2])
            enemigo.x += datos['direccion']

        # tipo 'recto' no necesita movimiento horizontal extra

        # ====================================================================
        # Mantener enemigos dentro de los límites horizontales
        # ====================================================================
        enemigo.x = max(0, min(enemigo.x, ANCHO_VENTANA - enemigo.width))

        # ====================================================================
        # Eliminar enemigos que salieron de la pantalla
        # ====================================================================
        if enemigo.y > ALTO_VENTANA:
            enemigos.remove((enemigo, vel, tipo, datos))
