# ============================================================================
# ARCHIVO: eventos.py
# ============================================================================
"""
Módulo de procesamiento de eventos.
Gestiona la entrada del usuario y eventos del sistema.

MODIFICADO: Ahora incluye:
- Sistema de CHEATS (detección de secuencias de teclas)
- Disparos MULTIJUGADOR (cada jugador puede disparar)
- Soporte para 3 tipos de control (teclado flechas, WASD, mouse)
"""
import pygame as pg


# ============================================================================
# NUEVA CARACTERÍSTICA: Sistema de CHEATS
# ============================================================================

def procesar_cheats(evento, estado):
    """
    NUEVA FUNCIÓN: Detecta y activa cheats basados en secuencias de teclas.

    El sistema funciona capturando las últimas N teclas presionadas y
    comparándolas con las secuencias definidas en CHEATS.

    Ejemplo: Escribir "GOD" activa el modo Dios.

    Args:
        evento: Evento de pygame.
        estado: Estado del juego.
    """
    from variables import CHEATS, CHEAT_BUFFER_MAX

    if evento.type == pg.KEYDOWN:
        # Agregar tecla al buffer
        estado['cheat_buffer'].append(evento.key)

        # Mantener buffer limitado (últimas 10 teclas)
        if len(estado['cheat_buffer']) > CHEAT_BUFFER_MAX:
            estado['cheat_buffer'].pop(0)

        # Verificar cada cheat
        for nombre_cheat, config_cheat in CHEATS.items():
            secuencia = config_cheat['secuencia']

            # Verificar si el buffer termina con la secuencia del cheat
            if len(estado['cheat_buffer']) >= len(secuencia):
                ultimas_teclas = estado['cheat_buffer'][-len(secuencia):]

                if ultimas_teclas == secuencia:
                    activar_cheat(estado, nombre_cheat, config_cheat)
                    estado['cheat_buffer'] = []  # Limpiar buffer
                    break


def activar_cheat(estado, nombre, config):
    """
    NUEVA FUNCIÓN: Activa un cheat específico.

    Los cheats pueden ser:
    - Instantáneos: Se ejecutan una vez (NUKE, LIVES, LEVEL)
    - Permanentes: Se activan/desactivan (GOD, SPEED, AMMO)

    Args:
        estado: Estado del juego.
        nombre: Nombre del cheat.
        config: Configuración del cheat.
    """
    from variables import PUNTOS_POR_NIVEL
    from actualizacion import crear_explosion
    from audio import reproducir_efecto

    print(f"✅ CHEAT ACTIVADO: {config['descripcion']}")

    # ========================================================================
    # Cheats INSTANTÁNEOS (se ejecutan una vez)
    # ========================================================================
    if config.get('es_instantaneo', False):
        if nombre == 'nuke':
            # Eliminar todos los enemigos con explosiones
            for enemigo, _, _, _ in estado['enemigos'][:]:
                crear_explosion(estado, enemigo.centerx, enemigo.centery)
            estado['enemigos'].clear()

        elif nombre == 'lives':
            # +10 vidas a TODOS los jugadores activos
            for jugador in estado['jugadores'].values():
                if jugador['activo']:
                    jugador['vidas'] += 10

        elif nombre == 'level':
            # Subir nivel instantáneamente (agregar puntos equivalentes a 1 nivel)
            for jugador in estado['jugadores'].values():
                if jugador['activo']:
                    jugador['puntos'] += PUNTOS_POR_NIVEL

    # ========================================================================
    # Cheats PERMANENTES (se activan/desactivan)
    # ========================================================================
    else:
        estado['cheats_activos'][nombre] = not estado['cheats_activos'][nombre]

    # Mostrar mensaje en pantalla
    estado['mostrar_mensaje_cheat'] = config['descripcion']
    estado['tiempo_mensaje_cheat'] = pg.time.get_ticks()

    # Reproducir sonido especial
    if 'sonidos' in estado and estado['sonidos'].get('reinicio'):
        reproducir_efecto(estado['sonidos']['reinicio'], volumen=0.8)


# ============================================================================
# Función principal de eventos
# ============================================================================

def procesar_eventos(estado):
    """
    MODIFICADO: Procesa eventos con sistema de CHEATS y disparos MULTIJUGADOR.

    NUEVA CARACTERÍSTICA 1: Sistema de cheats
    - Detecta secuencias de teclas para activar trucos

    NUEVA CARACTERÍSTICA 2: Disparos multijugador
    - Jugador 1 (flechas): Dispara con SPACE
    - Jugador 2 (WASD): Dispara con F
    - Jugador 3 (mouse): Dispara con click izquierdo

    Args:
        estado (dict): Diccionario con el estado actual del juego.

    Returns:
        bool: True si el juego debe continuar, False si debe cerrarse.
    """
    from variables import inicializar_variables
    from audio import reproducir_efecto

    # Procesar todos los eventos
    for evento in pg.event.get():
        # ====================================================================
        # Cerrar ventana
        # ====================================================================
        if evento.type == pg.QUIT:
            return False

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Procesar cheats PRIMERO
        # ====================================================================
        procesar_cheats(evento, estado)

        # ====================================================================
        # Eventos de teclado
        # ====================================================================
        if evento.type == pg.KEYDOWN:
            # Reiniciar juego con tecla R
            if evento.key == pg.K_r and estado['juego_terminado']:
                if 'sonidos' in estado and estado['sonidos']['reinicio']:
                    reproducir_efecto(estado['sonidos']['reinicio'], volumen=0.6)

                nuevo_estado = inicializar_variables()
                # Preservar los sonidos
                sonidos = estado['sonidos']
                estado.update(nuevo_estado)
                estado['sonidos'] = sonidos

            # ================================================================
            # NUEVA CARACTERÍSTICA: Disparos multijugador con TECLADO
            # ================================================================
            elif not estado['juego_terminado']:
                for nombre, jugador in estado['jugadores'].items():
                    if not jugador['activo']:
                        continue

                    tipo = jugador['tipo_control']

                    # Disparar si el jugador presiona su tecla de disparo
                    if tipo in ['teclado_flechas', 'teclado_wasd']:
                        if evento.key == jugador['controles']['disparar']:
                            crear_proyectil_jugador(estado, nombre)

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Disparo con MOUSE (Click izquierdo)
        # ====================================================================
        if evento.type == pg.MOUSEBUTTONDOWN and not estado['juego_terminado']:
            for nombre, jugador in estado['jugadores'].items():
                if jugador['tipo_control'] == 'mouse' and jugador['activo']:
                    if evento.button == jugador['controles']['disparar_boton']:
                        crear_proyectil_jugador(estado, nombre)

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Disparo automático rápido (CHEAT AMMO)
        # ====================================================================
        # Este cheat permite disparar manteniendo presionada la tecla
        if estado.get('cheats_activos', {}).get('ammo', False):
            if not estado['juego_terminado']:
                teclas = pg.key.get_pressed()
                for nombre, jugador in estado['jugadores'].items():
                    if not jugador['activo']:
                        continue

                    tipo = jugador['tipo_control']
                    if tipo in ['teclado_flechas', 'teclado_wasd']:
                        if teclas[jugador['controles']['disparar']]:
                            # Disparar cada 5 frames (más rápido)
                            if pg.time.get_ticks() % 100 < 17:  # Aproximadamente cada 100ms
                                crear_proyectil_jugador(estado, nombre)

    return True


# ============================================================================
# NUEVA CARACTERÍSTICA: Crear proyectiles individuales por jugador
# ============================================================================

def crear_proyectil_jugador(estado, nombre_jugador):
    """
    NUEVA FUNCIÓN: Crea un proyectil para un jugador específico (multijugador).

    Cada jugador tiene su propia lista de proyectiles, lo que permite
    llevar la cuenta de quién destruyó cada enemigo.

    Args:
        estado (dict): Estado del juego.
        nombre_jugador (str): Nombre del jugador que dispara.
    """
    from variables import VELOCIDAD_PROYECTIL, TAMANO_PROYECTIL_ANCHO, TAMANO_PROYECTIL_ALTO
    from audio import reproducir_efecto

    jugador = estado['jugadores'][nombre_jugador]
    rect = jugador['rect']

    # Crear proyectil centrado en el jugador
    proyectil = pg.Rect(
        rect.centerx - TAMANO_PROYECTIL_ANCHO // 2,
        rect.y,
        TAMANO_PROYECTIL_ANCHO,
        TAMANO_PROYECTIL_ALTO
    )

    # Agregar a la lista de proyectiles del jugador
    jugador['proyectiles'].append((proyectil, VELOCIDAD_PROYECTIL))

    # Reproducir sonido de disparo
    if 'sonidos' in estado and estado['sonidos']['disparo']:
        reproducir_efecto(estado['sonidos']['disparo'], volumen=0.4)


# ============================================================================
# Función original (mantenida para compatibilidad)
# ============================================================================

def crear_proyectil(estado):
    """
    FUNCIÓN ORIGINAL: Mantiene compatibilidad con código anterior.

    Crea un nuevo proyectil en la posición del jugador.
    MODIFICADO: Ahora reproduce sonido de disparo.

    Args:
        estado (dict): Diccionario con el estado actual del juego.
    """
    from variables import VELOCIDAD_PROYECTIL, TAMANO_PROYECTIL_ANCHO, TAMANO_PROYECTIL_ALTO
    from audio import reproducir_efecto

    jugador = estado['jugador']
    proyectiles = estado['proyectiles']

    proyectil = pg.Rect(
        jugador.centerx - TAMANO_PROYECTIL_ANCHO // 2,
        jugador.y,
        TAMANO_PROYECTIL_ANCHO,
        TAMANO_PROYECTIL_ALTO
    )
    proyectiles.append((proyectil, VELOCIDAD_PROYECTIL))

    # NUEVO: Reproducir sonido de disparo
    if 'sonidos' in estado and estado['sonidos']['disparo']:
        reproducir_efecto(estado['sonidos']['disparo'], volumen=0.4)
