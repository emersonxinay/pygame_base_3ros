# ============================================================================
# ARCHIVO: actualizacion.py
# ============================================================================
"""
Módulo de actualización del estado del juego.
Gestiona proyectiles, detección de colisiones y explosiones.

MODIFICADO: Ahora incluye:
- Actualización de proyectiles MULTIJUGADOR (cada jugador tiene los suyos)
- Colisiones multijugador (puntos individuales por jugador)
- Soporte para God Mode (cheat de invulnerabilidad)
- Soporte para nuevos formatos de enemigos (con tipo y datos de movimiento)
"""
import pygame as pg


# ============================================================================
# NUEVA CARACTERÍSTICA: Actualizar proyectiles de todos los jugadores
# ============================================================================

def actualizar_proyectiles_multijugador(estado):
    """
    NUEVA FUNCIÓN: Actualiza los proyectiles de TODOS los jugadores.

    Cada jugador mantiene su propia lista de proyectiles, lo que permite
    asignar puntos correctamente al jugador que destruyó el enemigo.

    Args:
        estado (dict): Estado del juego con todos los jugadores.
    """
    for nombre, jugador in estado['jugadores'].items():
        if not jugador['activo']:
            continue

        proyectiles = jugador['proyectiles']

        # Actualizar cada proyectil
        for proyectil, vel in proyectiles[:]:
            proyectil.y -= vel
            # Eliminar proyectiles fuera de pantalla
            if proyectil.y < -20:
                proyectiles.remove((proyectil, vel))


# ============================================================================
# Función original (mantenida para compatibilidad)
# ============================================================================

def actualizar_proyectiles(proyectiles):
    """
    Actualiza la posición de todos los proyectiles y elimina los que salen de la pantalla.
    
    Args:
        proyectiles (list): Lista de tuplas (proyectil, velocidad).
    """
    for proyectil, vel in proyectiles[:]:
        proyectil.y -= vel
        if proyectil.y < -20:
            proyectiles.remove((proyectil, vel))


# ============================================================================
# NUEVA CARACTERÍSTICA: Colisiones multijugador
# ============================================================================

def detectar_colisiones_multijugador(estado):
    """
    NUEVA FUNCIÓN: Detecta colisiones entre proyectiles de CADA jugador y enemigos.

    Cada jugador obtiene puntos individuales por los enemigos que destruye.
    Soporta el nuevo formato de enemigos (con tipo y datos de movimiento).

    Args:
        estado (dict): Estado del juego completo.
    """
    from variables import PUNTOS_POR_ENEMIGO
    from audio import reproducir_efecto

    enemigos = estado['enemigos']

    # Procesar cada jugador
    for nombre, jugador in estado['jugadores'].items():
        if not jugador['activo']:
            continue

        proyectiles = jugador['proyectiles']
        proyectiles_a_eliminar = []
        enemigos_a_eliminar = []

        # Detectar colisiones de proyectiles de este jugador con enemigos
        for proyectil, p_vel in proyectiles:
            for enemigo, e_vel, tipo, datos in enemigos:
                if proyectil.colliderect(enemigo):
                    if (proyectil, p_vel) not in proyectiles_a_eliminar:
                        proyectiles_a_eliminar.append((proyectil, p_vel))
                    if (enemigo, e_vel, tipo, datos) not in enemigos_a_eliminar:
                        enemigos_a_eliminar.append((enemigo, e_vel, tipo, datos))

        # Eliminar proyectiles impactados
        for p in proyectiles_a_eliminar:
            if p in proyectiles:
                proyectiles.remove(p)

        # Eliminar enemigos y sumar puntos AL JUGADOR que disparó
        for e in enemigos_a_eliminar:
            if e in enemigos:
                enemigos.remove(e)
                # Sumar puntos al jugador que destruyó el enemigo
                jugador['puntos'] += PUNTOS_POR_ENEMIGO
                # Crear explosión
                crear_explosion(estado, e[0].centerx, e[0].centery)
                # Reproducir sonido
                if 'sonidos' in estado and estado['sonidos']['explosion']:
                    reproducir_efecto(estado['sonidos']['explosion'], volumen=0.5)


# ============================================================================
# Función original (mantenida para compatibilidad)
# ============================================================================

def detectar_colisiones(proyectiles, enemigos, estado):
    """
    FUNCIÓN ORIGINAL: Mantiene compatibilidad con código anterior.
    MODIFICADO: Ahora soporta nuevo formato de enemigos (4 elementos).

    Detecta colisiones entre proyectiles y enemigos, eliminando ambos en caso de impacto.
    MODIFICADO: Ahora suma puntos, reproduce sonido y crea explosión visual.

    Args:
        proyectiles (list): Lista de tuplas (proyectil, velocidad).
        enemigos (list): Lista de tuplas (enemigo, velocidad, tipo, datos).
        estado (dict): Estado del juego para actualizar puntos.

    Returns:
        int: Número de enemigos destruidos.
    """
    from variables import PUNTOS_POR_ENEMIGO
    from audio import reproducir_efecto

    proyectiles_a_eliminar = []
    enemigos_a_eliminar = []
    posiciones_explosiones = []  # NUEVO: guardar posiciones para explosiones

    # Detectar todas las colisiones
    for proyectil, p_vel in proyectiles:
        # MODIFICADO: Soportar nuevo formato con 4 elementos (enemigo, vel, tipo, datos)
        for enemigo_data in enemigos:
            enemigo = enemigo_data[0]  # El rect está en la primera posición
            if proyectil.colliderect(enemigo):
                if (proyectil, p_vel) not in proyectiles_a_eliminar:
                    proyectiles_a_eliminar.append((proyectil, p_vel))
                if enemigo_data not in enemigos_a_eliminar:
                    enemigos_a_eliminar.append(enemigo_data)
                    # NUEVO: Guardar posición del centro del enemigo
                    posiciones_explosiones.append((enemigo.centerx, enemigo.centery))

    # Eliminar proyectiles impactados
    for proyectil in proyectiles_a_eliminar:
        if proyectil in proyectiles:
            proyectiles.remove(proyectil)

    # Eliminar enemigos destruidos y sumar puntos
    enemigos_destruidos = 0
    for enemigo in enemigos_a_eliminar:
        if enemigo in enemigos:
            enemigos.remove(enemigo)
            enemigos_destruidos += 1
            estado['puntos'] += PUNTOS_POR_ENEMIGO  # Sumar puntos

            # Reproducir sonido de explosión
            if 'sonidos' in estado and estado['sonidos']['explosion']:
                reproducir_efecto(estado['sonidos']['explosion'], volumen=0.5)

    # NUEVO: Crear explosiones en las posiciones de colisión
    for pos_x, pos_y in posiciones_explosiones:
        crear_explosion(estado, pos_x, pos_y)

    return enemigos_destruidos


# ============================================================================
# NUEVA CARACTERÍSTICA: Colisiones jugadores-enemigos (multijugador + God Mode)
# ============================================================================

def detectar_colision_jugadores_enemigos(estado):
    """
    NUEVA FUNCIÓN: Detecta colisiones de TODOS los jugadores con enemigos.

    NUEVA CARACTERÍSTICA 1: Multijugador
    - Cada jugador tiene vidas independientes
    - El juego termina cuando todos los jugadores mueren

    NUEVA CARACTERÍSTICA 2: God Mode (cheat)
    - Si está activo, los jugadores no reciben daño

    Args:
        estado (dict): Estado del juego completo.
    """
    import pygame as pg
    from audio import reproducir_efecto

    # ========================================================================
    # CHEAT: God Mode activo = no recibir daño
    # ========================================================================
    if estado.get('cheats_activos', {}).get('god', False):
        return  # Invulnerabilidad total

    # Procesar cada jugador
    for nombre, jugador in estado['jugadores'].items():
        # Saltar si el jugador ya murió o es invulnerable
        if not jugador['activo'] or jugador['invulnerable']:
            continue

        # Actualizar invulnerabilidad temporal
        if jugador['invulnerable']:
            tiempo_actual = pg.time.get_ticks()
            if tiempo_actual - jugador['tiempo_invulnerabilidad'] > 2000:  # 2 segundos
                jugador['invulnerable'] = False
                jugador['visible'] = True

        # Detectar colisión con enemigos
        for enemigo_data in estado['enemigos']:
            enemigo = enemigo_data[0]  # El rect está en la primera posición

            if jugador['rect'].colliderect(enemigo):
                # Perder una vida
                jugador['vidas'] -= 1

                if jugador['vidas'] <= 0:
                    # Jugador eliminado
                    jugador['activo'] = False
                    jugador['visible'] = False

                    # Reproducir sonido de Game Over
                    if 'sonidos' in estado and estado['sonidos'].get('game_over'):
                        reproducir_efecto(estado['sonidos']['game_over'], volumen=0.7)

                    # Verificar si todos los jugadores murieron
                    jugadores_vivos = [j for j in estado['jugadores'].values() if j['activo']]
                    if not jugadores_vivos:
                        estado['juego_terminado'] = True

                else:
                    # Activar invulnerabilidad temporal
                    jugador['invulnerable'] = True
                    jugador['tiempo_invulnerabilidad'] = pg.time.get_ticks()

                    # Reproducir sonido de daño
                    if 'sonidos' in estado and estado['sonidos'].get('danio'):
                        reproducir_efecto(estado['sonidos']['danio'], volumen=0.6)

                # Crear explosión
                crear_explosion(estado, jugador['rect'].centerx, jugador['rect'].centery)

                # Eliminar enemigo que colisionó
                estado['enemigos'].remove(enemigo_data)
                break


# ============================================================================
# Función original (mantenida para compatibilidad)
# ============================================================================

def detectar_colision_jugador_enemigo(estado):
    """
    FUNCIÓN ORIGINAL: Mantiene compatibilidad con código anterior.

    Detecta colisiones entre el jugador y los enemigos.
    MODIFICADO: Ahora maneja vidas, invulnerabilidad, fin del juego, sonidos y God Mode.
    MODIFICADO: Ahora soporta nuevo formato de enemigos (4 elementos).

    Args:
        estado (dict): Estado del juego.
    """
    import pygame as pg
    from audio import reproducir_efecto

    # NUEVA CARACTERÍSTICA: God Mode activo = no recibir daño
    if estado.get('cheats_activos', {}).get('god', False):
        return

    # No verificar colisiones si el jugador es invulnerable o el juego terminó
    if estado['invulnerable'] or estado['juego_terminado']:
        return

    # Verificar si pasó el tiempo de invulnerabilidad
    if estado['invulnerable']:
        tiempo_actual = pg.time.get_ticks()
        if tiempo_actual - estado['tiempo_invulnerabilidad'] > 2000:  # 2 segundos
            estado['invulnerable'] = False
            estado['jugador_visible'] = True

    # Detectar colisión (MODIFICADO: soportar nuevo formato con 4 elementos)
    for enemigo_data in estado['enemigos']:
        enemigo = enemigo_data[0]  # El rect está en la primera posición

        if estado['jugador'].colliderect(enemigo):
            # Perder una vida
            estado['vidas'] -= 1

            if estado['vidas'] <= 0:
                # Game Over
                estado['juego_terminado'] = True
                estado['jugador_visible'] = False

                # NUEVO: Reproducir sonido de Game Over
                if 'sonidos' in estado and estado['sonidos'].get('game_over'):
                    reproducir_efecto(estado['sonidos']['game_over'], volumen=0.7)
            else:
                # Activar invulnerabilidad temporal
                estado['invulnerable'] = True
                estado['tiempo_invulnerabilidad'] = pg.time.get_ticks()
                estado['jugador_visible'] = False

                # NUEVO: Reproducir sonido de daño
                if 'sonidos' in estado and estado['sonidos'].get('danio'):
                    reproducir_efecto(estado['sonidos']['danio'], volumen=0.6)

            # NUEVO: Crear explosión en la posición del jugador
            crear_explosion(estado, estado['jugador'].centerx, estado['jugador'].centery)

            # Eliminar el enemigo que colisionó
            estado['enemigos'].remove(enemigo_data)
            break


def crear_explosion(estado, x, y):
    """
    NUEVO: Crea una explosión en la posición especificada.

    Args:
        estado (dict): Estado del juego.
        x (int): Posición X del centro de la explosión.
        y (int): Posición Y del centro de la explosión.
    """
    tiempo_actual = pg.time.get_ticks()

    explosion = {
        'x': x,
        'y': y,
        'tiempo_inicio': tiempo_actual,
        'frame_actual': 0
    }

    estado['explosiones'].append(explosion)


def actualizar_explosiones(explosiones):
    """
    NUEVO: Actualiza las explosiones y elimina las que terminaron.

    Args:
        explosiones (list): Lista de explosiones activas.
    """
    from variables import DURACION_EXPLOSION, FRAMES_EXPLOSION

    tiempo_actual = pg.time.get_ticks()
    explosiones_a_eliminar = []

    for explosion in explosiones:
        tiempo_transcurrido = tiempo_actual - explosion['tiempo_inicio']

        # Calcular frame actual basado en el tiempo
        progreso = tiempo_transcurrido / DURACION_EXPLOSION
        explosion['frame_actual'] = min(int(progreso * FRAMES_EXPLOSION), FRAMES_EXPLOSION - 1)

        # Eliminar si terminó la animación
        if tiempo_transcurrido >= DURACION_EXPLOSION:
            explosiones_a_eliminar.append(explosion)

    # Eliminar explosiones completadas
    for explosion in explosiones_a_eliminar:
        if explosion in explosiones:
            explosiones.remove(explosion)
