# ============================================================================
# ARCHIVO: principal.py
# ============================================================================
"""
Módulo principal del juego.
Coordina la inicialización y ejecución del bucle principal del juego.

MODIFICADO: Ahora incluye:
- Sistema MULTIJUGADOR (3 jugadores simultáneos)
- Sistema de NIVELES incrementales
- Movimientos individuales para enemigos
- Sistema de CHEATS
"""
import pygame as pg
from init_pygame import inicializar_pygame, crear_ventana, establecer_icono
from recursos import cargar_recursos
from variables import inicializar_variables, configurar_jugadores, ANCHO_VENTANA, ALTO_VENTANA, FPS
from eventos import procesar_eventos
# MODIFICADO: Importar función multijugador
from movimientos import actualizar_movimiento_jugador, actualizar_todos_los_jugadores
from enemigo import generar_enemigo, actualizar_enemigos
# MODIFICADO: Importar funciones multijugador
from actualizacion import (
    actualizar_proyectiles,
    actualizar_proyectiles_multijugador,
    detectar_colisiones,
    detectar_colisiones_multijugador,
    detectar_colision_jugador_enemigo,
    detectar_colision_jugadores_enemigos,
    actualizar_explosiones
)
from renderizado import renderizar_juego
from audio import inicializar_mixer, cargar_sonidos, reproducir_musica_fondo  # NUEVO
from menu import mostrar_pantalla_bienvenida, seleccionar_numero_jugadores, mostrar_instrucciones  # NUEVO


def ejecutar_juego():
    """
    MODIFICADO: Función principal con soporte MULTIJUGADOR y nuevas características.

    NUEVA CARACTERÍSTICA 1: Menú de selección de jugadores
    - El usuario selecciona 1, 2 o 3 jugadores al inicio

    NUEVA CARACTERÍSTICA 2: Multijugador flexible
    - 1-3 jugadores simultáneos con controles diferentes

    NUEVA CARACTERÍSTICA 3: Sistema de niveles
    - Enemigos incrementales según puntos

    NUEVA CARACTERÍSTICA 4: Movimientos individuales
    - Enemigos con patrones de movimiento únicos

    NUEVA CARACTERÍSTICA 5: Sistema de cheats
    - Trucos activables por secuencias de teclas
    """
    # Inicialización
    reloj = inicializar_pygame()
    ventana = crear_ventana(ANCHO_VENTANA, ALTO_VENTANA, "Juego Multijugador")
    establecer_icono("icono.png")

    # ========================================================================
    # NUEVA CARACTERÍSTICA: Mostrar pantalla de bienvenida con nombre y temática
    # ========================================================================
    mostrar_pantalla_bienvenida(ventana, ANCHO_VENTANA, ALTO_VENTANA)

    # ========================================================================
    # NUEVA CARACTERÍSTICA: Mostrar menú de selección de jugadores
    # ========================================================================
    numero_jugadores = seleccionar_numero_jugadores(ventana, ANCHO_VENTANA, ALTO_VENTANA)
    configurar_jugadores(numero_jugadores)

    # Mostrar instrucciones de controles
    mostrar_instrucciones(ventana, numero_jugadores, ANCHO_VENTANA, ALTO_VENTANA)

    # Inicializar sistema de audio
    inicializar_mixer()

    # Cargar recursos
    recursos = cargar_recursos()

    # Cargar sonidos
    sonidos = cargar_sonidos()

    # Reproducir música de fondo
    reproducir_musica_fondo(sonidos['musica_fondo'], volumen=0.3)

    # Inicializar estado del juego
    estado = inicializar_variables()
    estado['sonidos'] = sonidos  # Agregar sonidos al estado

    # ========================================================================
    # Bucle principal del juego con MULTIJUGADOR
    # ========================================================================
    while estado['correr']:
        # ====================================================================
        # Procesar eventos (incluye cheats y disparos multijugador)
        # ====================================================================
        estado['correr'] = procesar_eventos(estado)

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Actualizar movimiento de TODOS los jugadores
        # ====================================================================
        actualizar_todos_los_jugadores(estado)

        # ====================================================================
        # Generar y actualizar enemigos (con niveles y movimientos)
        # ====================================================================
        generar_enemigo(estado)  # Genera enemigos según nivel

        # Obtener posiciones de todos los jugadores activos (para enemigos perseguidores)
        jugadores_pos = [
            (j['rect'].centerx, j['rect'].centery)
            for j in estado['jugadores'].values()
            if j['activo']
        ]
        actualizar_enemigos(estado['enemigos'], jugadores_pos)

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Actualizar proyectiles de todos los jugadores
        # ====================================================================
        actualizar_proyectiles_multijugador(estado)

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Detectar colisiones multijugador
        # ====================================================================
        detectar_colisiones_multijugador(estado)

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Detectar colisiones jugadores-enemigos (con God Mode)
        # ====================================================================
        detectar_colision_jugadores_enemigos(estado)

        # ====================================================================
        # Actualizar explosiones
        # ====================================================================
        actualizar_explosiones(estado['explosiones'])

        # ====================================================================
        # NUEVA CARACTERÍSTICA: Manejar invulnerabilidad de TODOS los jugadores
        # ====================================================================
        for nombre, jugador in estado['jugadores'].items():
            if jugador['invulnerable']:
                tiempo_actual = pg.time.get_ticks()
                if tiempo_actual - jugador['tiempo_invulnerabilidad'] > 2000:  # 2 segundos
                    jugador['invulnerable'] = False
                    jugador['visible'] = True

        # ====================================================================
        # Renderizar todo (con soporte multijugador)
        # ====================================================================
        renderizar_juego(ventana, recursos, estado)

        # ====================================================================
        # Controlar velocidad de fotogramas
        # ====================================================================
        reloj.tick(FPS)

    # Finalizar pygame
    pg.quit()


if __name__ == "__main__":
    ejecutar_juego()
