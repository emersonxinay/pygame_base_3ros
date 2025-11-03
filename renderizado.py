# ============================================================================
# ARCHIVO: renderizado.py
# ============================================================================
"""
Módulo de renderizado gráfico.
Gestiona el dibujado de todos los elementos visuales del juego.

MODIFICADO: Ahora incluye:
- Renderizado MULTIJUGADOR (3 jugadores con colores distintivos)
- HUD individual para cada jugador (vidas y puntos)
- Mensajes de CHEATS activados
- Game Over multijugador
"""
import pygame as pg

# NUEVO: Configuración de fuente para el HUD
pg.font.init()
FUENTE_HUD = pg.font.Font(None, 36)
FUENTE_HUD_PEQUEÑO = pg.font.Font(None, 24)  # NUEVO: Para HUD de jugadores
FUENTE_GAME_OVER = pg.font.Font(None, 72)
FUENTE_CHEAT = pg.font.Font(None, 48)  # NUEVO: Para mensajes de cheats


# ============================================================================
# NUEVA CARACTERÍSTICA: Renderizado MULTIJUGADOR
# ============================================================================

def renderizar_jugador_multijugador(ventana, recursos, estado):
    """
    NUEVA FUNCIÓN: Renderiza TODOS los jugadores activos.

    Cada jugador se dibuja con su color distintivo cuando está visible.
    Durante invulnerabilidad, parpadean para indicar que no pueden ser dañados.

    Args:
        ventana: Superficie de la ventana.
        recursos: Recursos gráficos.
        estado: Estado del juego.
    """
    for nombre, jugador in estado['jugadores'].items():
        if not jugador['activo']:
            continue

        # Efecto de parpadeo durante invulnerabilidad
        if jugador['invulnerable']:
            tiempo_actual = pg.time.get_ticks()
            # Parpadear cada 100ms
            if (tiempo_actual // 100) % 2 == 0:
                continue  # Saltar renderizado (parpadeo)

        if jugador['visible']:
            rect = jugador['rect']
            # OPCIÓN 1: Dibujar con sprite (si tienes sprites diferentes)
            ventana.blit(recursos['jugador'], (rect.x, rect.y))

            # OPCIÓN 2: Dibujar borde de color distintivo
            pg.draw.rect(ventana, jugador['color'], rect, 3)  # Borde de 3 píxeles


def renderizar_proyectiles_multijugador(ventana, recursos, estado):
    """
    NUEVA FUNCIÓN: Renderiza proyectiles de TODOS los jugadores.

    Cada proyectil se dibuja con el color del jugador que lo disparó.

    Args:
        ventana: Superficie de la ventana.
        recursos: Recursos gráficos.
        estado: Estado del juego.
    """
    for nombre, jugador in estado['jugadores'].items():
        if not jugador['activo']:
            continue

        for proyectil, _ in jugador['proyectiles']:
            # Dibujar sprite del proyectil
            ventana.blit(recursos['proyectil'], (proyectil.x, proyectil.y))
            # Opcional: dibujar borde de color del jugador
            # pg.draw.rect(ventana, jugador['color'], proyectil, 1)


def dibujar_hud_multijugador(ventana, estado):
    """
    NUEVA FUNCIÓN: Dibuja HUD individual para cada jugador.

    Muestra vidas y puntos de cada jugador en su color distintivo.

    Args:
        ventana: Superficie de la ventana.
        estado: Estado del juego.
    """
    from variables import ANCHO_VENTANA

    y_offset = 10
    jugador_numero = 1

    for nombre, jugador in estado['jugadores'].items():
        color = jugador['color']

        # Texto de identificación del jugador
        texto_nombre = FUENTE_HUD_PEQUEÑO.render(
            f"P{jugador_numero}:", True, color
        )
        ventana.blit(texto_nombre, (10, y_offset))

        # Vidas del jugador
        texto_vidas = FUENTE_HUD_PEQUEÑO.render(
            f"Vidas: {jugador['vidas']}", True, (255, 255, 255)
        )
        ventana.blit(texto_vidas, (50, y_offset))

        # Puntos del jugador
        texto_puntos = FUENTE_HUD_PEQUEÑO.render(
            f"Pts: {jugador['puntos']}", True, (255, 255, 255)
        )
        ventana.blit(texto_puntos, (160, y_offset))

        # Estado (Muerto/Invulnerable)
        if not jugador['activo']:
            texto_estado = FUENTE_HUD_PEQUEÑO.render("MUERTO", True, (255, 0, 0))
            ventana.blit(texto_estado, (270, y_offset))
        elif jugador['invulnerable']:
            texto_estado = FUENTE_HUD_PEQUEÑO.render("SHIELD", True, (0, 255, 255))
            ventana.blit(texto_estado, (270, y_offset))

        y_offset += 30
        jugador_numero += 1

    # Nivel actual (calculado por puntos totales)
    from variables import PUNTOS_POR_NIVEL
    puntos_totales = sum(j['puntos'] for j in estado['jugadores'].values())
    nivel_actual = puntos_totales // PUNTOS_POR_NIVEL

    texto_nivel = FUENTE_HUD.render(f"Nivel: {nivel_actual}", True, (255, 255, 0))
    ventana.blit(texto_nivel, (ANCHO_VENTANA - 150, 10))


def renderizar_mensajes_cheats(ventana, estado):
    """
    NUEVA FUNCIÓN: Muestra mensajes cuando se activan cheats.

    Los mensajes aparecen temporalmente en el centro superior de la pantalla.
    También muestra indicadores permanentes de cheats activos.

    Args:
        ventana: Superficie de la ventana.
        estado: Estado del juego.
    """
    from variables import ANCHO_VENTANA
    tiempo_actual = pg.time.get_ticks()

    # ========================================================================
    # Mensaje temporal de cheat recién activado (3 segundos)
    # ========================================================================
    if estado.get('mostrar_mensaje_cheat'):
        if tiempo_actual - estado['tiempo_mensaje_cheat'] < 3000:
            texto = FUENTE_CHEAT.render(
                f"CHEAT: {estado['mostrar_mensaje_cheat']}",
                True,
                (255, 255, 0)  # Amarillo brillante
            )
            rect = texto.get_rect(center=(ANCHO_VENTANA // 2, 100))
            ventana.blit(texto, rect)
        else:
            estado['mostrar_mensaje_cheat'] = None

    # ========================================================================
    # Indicadores permanentes de cheats activos (esquina superior derecha)
    # ========================================================================
    y_offset = 60
    for nombre, activo in estado.get('cheats_activos', {}).items():
        if activo:
            texto = FUENTE_HUD_PEQUEÑO.render(
                f"[{nombre.upper()}]",
                True,
                (0, 255, 0)  # Verde
            )
            ventana.blit(texto, (ANCHO_VENTANA - 120, y_offset))
            y_offset += 25


def dibujar_game_over_multijugador(ventana, estado):
    """
    NUEVA FUNCIÓN: Dibuja pantalla de Game Over con estadísticas de jugadores.

    Muestra puntuación final de cada jugador y ganador.

    Args:
        ventana: Superficie de la ventana.
        estado: Estado del juego.
    """
    from variables import ANCHO_VENTANA, ALTO_VENTANA

    # Superficie semi-transparente
    overlay = pg.Surface(ventana.get_size())
    overlay.set_alpha(128)
    overlay.fill((0, 0, 0))
    ventana.blit(overlay, (0, 0))

    # Texto GAME OVER
    texto_game_over = FUENTE_GAME_OVER.render("GAME OVER", True, (255, 0, 0))
    rect_game_over = texto_game_over.get_rect(center=(ANCHO_VENTANA // 2, ALTO_VENTANA // 2 - 100))
    ventana.blit(texto_game_over, rect_game_over)

    # Encontrar ganador (jugador con más puntos)
    mejor_jugador = max(
        estado['jugadores'].items(),
        key=lambda x: x[1]['puntos']
    )
    nombre_ganador, datos_ganador = mejor_jugador

    # Texto del ganador
    texto_ganador = FUENTE_HUD.render(
        f"GANADOR: {nombre_ganador.upper()} - {datos_ganador['puntos']} puntos",
        True,
        datos_ganador['color']
    )
    rect_ganador = texto_ganador.get_rect(center=(ANCHO_VENTANA // 2, ALTO_VENTANA // 2 - 20))
    ventana.blit(texto_ganador, rect_ganador)

    # Puntuaciones de todos los jugadores
    y_offset = ALTO_VENTANA // 2 + 30
    for nombre, jugador in estado['jugadores'].items():
        texto_score = FUENTE_HUD_PEQUEÑO.render(
            f"{nombre}: {jugador['puntos']} puntos",
            True,
            jugador['color']
        )
        rect_score = texto_score.get_rect(center=(ANCHO_VENTANA // 2, y_offset))
        ventana.blit(texto_score, rect_score)
        y_offset += 30

    # Instrucciones para reiniciar
    texto_reiniciar = FUENTE_HUD.render(
        "Presiona R para reiniciar",
        True,
        (255, 255, 255)
    )
    rect_reiniciar = texto_reiniciar.get_rect(center=(ANCHO_VENTANA // 2, ALTO_VENTANA - 100))
    ventana.blit(texto_reiniciar, rect_reiniciar)


# ============================================================================
# Función principal de renderizado
# ============================================================================

def renderizar_juego(ventana, recursos, estado):
    """
    MODIFICADO: Dibuja todos los elementos del juego con soporte MULTIJUGADOR.

    NUEVA CARACTERÍSTICA 1: Renderizado multijugador
    - Dibuja todos los jugadores activos
    - Proyectiles de cada jugador
    - HUD individual

    NUEVA CARACTERÍSTICA 2: Mensajes de cheats
    - Muestra cheats activados en pantalla

    Args:
        ventana (pg.Surface): Superficie de la ventana donde se dibujará.
        recursos (dict): Diccionario con todos los recursos gráficos.
        estado (dict): Diccionario con el estado actual del juego.
    """
    # Dibujar fondo
    ventana.blit(recursos['fondo'], (0, 0))

    # ========================================================================
    # NUEVA CARACTERÍSTICA: Renderizado MULTIJUGADOR
    # ========================================================================
    renderizar_jugador_multijugador(ventana, recursos, estado)
    renderizar_proyectiles_multijugador(ventana, recursos, estado)

    # ========================================================================
    # Dibujar enemigos (soporta nuevo formato con 4 elementos)
    # ========================================================================
    dibujar_enemigos(ventana, recursos['enemigo'], estado['enemigos'])

    # ========================================================================
    # Dibujar explosiones
    # ========================================================================
    dibujar_explosiones(ventana, recursos['explosion'], estado['explosiones'])

    # ========================================================================
    # NUEVA CARACTERÍSTICA: HUD Multijugador
    # ========================================================================
    dibujar_hud_multijugador(ventana, estado)

    # ========================================================================
    # NUEVA CARACTERÍSTICA: Mensajes de cheats
    # ========================================================================
    renderizar_mensajes_cheats(ventana, estado)

    # ========================================================================
    # NUEVA CARACTERÍSTICA: Game Over multijugador
    # ========================================================================
    if estado['juego_terminado']:
        dibujar_game_over_multijugador(ventana, estado)

    # Actualizar pantalla
    pg.display.flip()


def dibujar_proyectiles(ventana, imagen_proyectil, proyectiles):
    """
    Dibuja todos los proyectiles activos en la ventana.
    
    Args:
        ventana (pg.Surface): Superficie donde se dibujará.
        imagen_proyectil (pg.Surface): Imagen del proyectil.
        proyectiles (list): Lista de tuplas (proyectil, velocidad).
    """
    for proyectil, _ in proyectiles:
        ventana.blit(imagen_proyectil, (proyectil.x, proyectil.y))


def dibujar_enemigos(ventana, imagen_enemigo, enemigos):
    """
    MODIFICADO: Dibuja todos los enemigos activos en la ventana.

    MODIFICADO: Ahora soporta nuevo formato con 4 elementos:
    (enemigo, velocidad, tipo_movimiento, datos_movimiento)

    Args:
        ventana (pg.Surface): Superficie donde se dibujará.
        imagen_enemigo (pg.Surface): Imagen del enemigo.
        enemigos (list): Lista de tuplas (enemigo, velocidad, tipo, datos).
    """
    for enemigo_data in enemigos:
        # El enemigo puede tener 2 o 4 elementos (compatibilidad)
        if len(enemigo_data) >= 4:
            enemigo, _, tipo, _ = enemigo_data[:4]
        else:
            enemigo, _ = enemigo_data

        ventana.blit(imagen_enemigo, (enemigo.x, enemigo.y))


def dibujar_explosiones(ventana, animacion_explosion, explosiones):
    """
    NUEVO: Dibuja todas las explosiones activas en la ventana.

    Args:
        ventana (pg.Surface): Superficie donde se dibujará.
        animacion_explosion (list): Lista de frames de la animación de explosión.
        explosiones (list): Lista de explosiones activas.
    """
    from variables import TAMANO_EXPLOSION

    for explosion in explosiones:
        # Obtener el frame actual de la animación
        frame = animacion_explosion[explosion['frame_actual']]

        # Calcular posición para centrar la explosión
        x = explosion['x'] - TAMANO_EXPLOSION // 2
        y = explosion['y'] - TAMANO_EXPLOSION // 2

        # Dibujar el frame
        ventana.blit(frame, (x, y))


def dibujar_hud(ventana, estado):
    """
    NUEVO: Dibuja el HUD con información de vidas y puntos.

    Args:
        ventana (pg.Surface): Superficie donde se dibujará.
        estado (dict): Estado del juego.
    """
    # Texto de vidas
    texto_vidas = FUENTE_HUD.render(f"Vidas: {estado['vidas']}", True, (255, 255, 255))
    ventana.blit(texto_vidas, (10, 10))

    # Texto de puntos
    texto_puntos = FUENTE_HUD.render(f"Puntos: {estado['puntos']}", True, (255, 255, 255))
    ventana.blit(texto_puntos, (10, 50))


def dibujar_game_over(ventana, estado):
    """
    NUEVO: Dibuja la pantalla de Game Over con instrucciones para reiniciar.

    Args:
        ventana (pg.Surface): Superficie donde se dibujará.
        estado (dict): Estado del juego.
    """
    # Superficie semi-transparente
    overlay = pg.Surface(ventana.get_size())
    overlay.set_alpha(128)
    overlay.fill((0, 0, 0))
    ventana.blit(overlay, (0, 0))

    # Texto GAME OVER
    texto_game_over = FUENTE_GAME_OVER.render("GAME OVER", True, (255, 0, 0))
    rect_game_over = texto_game_over.get_rect(center=(ventana.get_width() // 2, ventana.get_height() // 2 - 50))
    ventana.blit(texto_game_over, rect_game_over)

    # Puntuación final
    texto_puntuacion = FUENTE_HUD.render(f"Puntuacion Final: {estado['puntos']}", True, (255, 255, 255))
    rect_puntuacion = texto_puntuacion.get_rect(center=(ventana.get_width() // 2, ventana.get_height() // 2 + 20))
    ventana.blit(texto_puntuacion, rect_puntuacion)

    # Instrucciones para reiniciar
    texto_reiniciar = FUENTE_HUD.render("Presiona R para reiniciar", True, (255, 255, 255))
    rect_reiniciar = texto_reiniciar.get_rect(center=(ventana.get_width() // 2, ventana.get_height() // 2 + 70))
    ventana.blit(texto_reiniciar, rect_reiniciar)
