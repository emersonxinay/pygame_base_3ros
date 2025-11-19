# ============================================================================
# ARCHIVO: variables.py
# ============================================================================
"""
Módulo de variables globales del juego.
Define constantes y estructuras de datos utilizadas en todo el programa.
"""
import pygame as pg

# Dimensiones de la ventana
ANCHO_VENTANA = 800
ALTO_VENTANA = 600

# Configuración del jugador
TAMANO_JUGADOR = 40
VELOCIDAD_JUGADOR = 10

# Configuración de proyectiles
TAMANO_PROYECTIL_ANCHO = 10
TAMANO_PROYECTIL_ALTO = 20
VELOCIDAD_PROYECTIL = 8

# Configuración de enemigos
TAMANO_ENEMIGO = 50
VELOCIDAD_ENEMIGO = 5
INTERVALO_GENERACION_ENEMIGO = 2000  # Milisegundos

# Configuración del juego
FPS = 60
VIDAS_INICIALES = 3  # NUEVO: vidas iniciales del jugador
PUNTOS_POR_ENEMIGO = 10  # NUEVO: puntos ganados por cada enemigo destruido

# NUEVO: Configuración de explosiones
TAMANO_EXPLOSION = 64  # Tamaño de cada frame de la explosión
DURACION_EXPLOSION = 600  # Duración en milisegundos (0.6 segundos)
FRAMES_EXPLOSION = 8  # Número de frames de la animación (tu sprite sheet tiene 8)

# ============================================================================
# NUEVA CARACTERÍSTICA: SISTEMA DE NIVELES INCREMENTALES
# ============================================================================
PUNTOS_POR_NIVEL = 50  # Cada 50 puntos se sube de nivel
ENEMIGOS_BASE = 1  # Número inicial de enemigos por generación
ENEMIGOS_POR_NIVEL = 1  # Enemigos adicionales por cada nivel alcanzado

# ============================================================================
# NUEVA CARACTERÍSTICA: TIPOS DE MOVIMIENTO PARA ENEMIGOS
# ============================================================================
# Tipos disponibles: recto, zigzag, ondulante, perseguidor, errático
TIPOS_MOVIMIENTO = ['recto', 'zigzag', 'ondulante', 'perseguidor', 'erratico']
PROBABILIDADES_MOVIMIENTO = [0.3, 0.25, 0.25, 0.1, 0.1]  # 30% recto, 25% zigzag, etc.

# ============================================================================
# NUEVA CARACTERÍSTICA: SISTEMA MULTIJUGADOR (1-3 JUGADORES)
# ============================================================================
NUMERO_JUGADORES = 3  # Valor por defecto (será sobrescrito por el menú)

# Configuración de controles y propiedades para cada jugador
# Se pueden usar 1, 2 o 3 jugadores según lo seleccione el usuario
CONTROLES_JUGADORES_COMPLETO = {
    'jugador_1': {
        'tipo': 'teclado_flechas',
        'teclas': {
            'arriba': pg.K_UP,
            'abajo': pg.K_DOWN,
            'izquierda': pg.K_LEFT,
            'derecha': pg.K_RIGHT,
            'disparar': pg.K_SPACE
        },
        'color': (0, 150, 255),  # Azul
        'posicion_inicial': (100, ALTO_VENTANA - 100)
    },
    'jugador_2': {
        'tipo': 'teclado_wasd',
        'teclas': {
            'arriba': pg.K_w,
            'abajo': pg.K_s,
            'izquierda': pg.K_a,
            'derecha': pg.K_d,
            'disparar': pg.K_f
        },
        'color': (255, 100, 100),  # Rojo
        'posicion_inicial': (ANCHO_VENTANA // 2 - TAMANO_JUGADOR // 2, ALTO_VENTANA - 100)
    },
    'jugador_3': {
        'tipo': 'mouse',
        'teclas': {
            'disparar_boton': 1  # Click izquierdo para disparar
        },
        'color': (100, 255, 100),  # Verde
        'posicion_inicial': (ANCHO_VENTANA - 100 - TAMANO_JUGADOR, ALTO_VENTANA - 100)
    }
}

# Variable global que será asignada por el menú
CONTROLES_JUGADORES = {}

# ============================================================================
# NUEVA CARACTERÍSTICA: SISTEMA DE TRUCOS/CHEATS
# ============================================================================
# Diccionario con todos los cheats disponibles
CHEATS = {
    'god': {
        'secuencia': [pg.K_g, pg.K_o, pg.K_d],  # Escribir "GOD"
        'descripcion': 'Modo Dios - Invulnerabilidad infinita',
        'activo': False
    },
    'speed': {
        'secuencia': [pg.K_s, pg.K_p, pg.K_e, pg.K_e, pg.K_d],  # Escribir "SPEED"
        'descripcion': 'Velocidad x2',
        'activo': False
    },
    'ammo': {
        'secuencia': [pg.K_a, pg.K_m, pg.K_m, pg.K_o],  # Escribir "AMMO"
        'descripcion': 'Disparo automatico rapido',
        'activo': False
    },
    'nuke': {
        'secuencia': [pg.K_n, pg.K_u, pg.K_k, pg.K_e],  # Escribir "NUKE"
        'descripcion': 'Eliminar todos los enemigos',
        'es_instantaneo': True  # No se mantiene activo, se ejecuta una vez
    },
    'lives': {
        'secuencia': [pg.K_l, pg.K_i, pg.K_v, pg.K_e, pg.K_s],  # Escribir "LIVES"
        'descripcion': '+10 vidas a todos los jugadores',
        'es_instantaneo': True
    },
    'level': {
        'secuencia': [pg.K_l, pg.K_v, pg.K_l],  # Escribir "LVL"
        'descripcion': 'Subir 1 nivel instantaneo',
        'es_instantaneo': True
    }
}

# Buffer máximo para detectar secuencias de teclas
CHEAT_BUFFER_MAX = 10  # Guarda las últimas 10 teclas presionadas


def configurar_jugadores(numero_jugadores):
    """
    NUEVA FUNCIÓN: Configura la variable global CONTROLES_JUGADORES
    según el número de jugadores seleccionados.

    Args:
        numero_jugadores (int): Número de jugadores (1, 2 o 3).
    """
    global CONTROLES_JUGADORES, NUMERO_JUGADORES

    NUMERO_JUGADORES = numero_jugadores

    # Seleccionar solo los jugadores solicitados del diccionario completo
    CONTROLES_JUGADORES.clear()
    for i in range(1, numero_jugadores + 1):
        nombre_jugador = f'jugador_{i}'
        CONTROLES_JUGADORES[nombre_jugador] = CONTROLES_JUGADORES_COMPLETO[nombre_jugador]


def inicializar_variables():
    """
    MODIFICADO: Inicializa las variables dinámicas del juego con soporte MULTIJUGADOR.

    Returns:
        dict: Diccionario con todas las variables del estado del juego.
    """
    # ========================================================================
    # NUEVA CARACTERÍSTICA: Crear múltiples jugadores (según NUMERO_JUGADORES)
    # ========================================================================
    jugadores = {}

    for nombre, config in CONTROLES_JUGADORES.items():
        pos_x, pos_y = config['posicion_inicial']
        jugador_rect = pg.Rect(pos_x, pos_y, TAMANO_JUGADOR, TAMANO_JUGADOR)

        # Cada jugador tiene sus propios datos individuales
        jugadores[nombre] = {
            'rect': jugador_rect,  # Rectángulo del jugador
            'color': config['color'],  # Color distintivo
            'tipo_control': config['tipo'],  # Tipo de control (teclado/mouse)
            'controles': config['teclas'],  # Teclas de control
            'vidas': VIDAS_INICIALES,  # Vidas individuales
            'puntos': 0,  # Puntos individuales
            'invulnerable': False,  # Invulnerabilidad temporal
            'tiempo_invulnerabilidad': 0,  # Tiempo de invulnerabilidad
            'visible': True,  # Si el jugador está visible
            'proyectiles': [],  # Lista de proyectiles propios
            'vel_x': 0,  # Velocidad horizontal (para movimiento con inercia)
            'vel_y': 0,  # Velocidad vertical (para movimiento con inercia)
            'activo': True,  # Si el jugador sigue en el juego
            'tiempo_idle': pg.time.get_ticks()  # Para animación idle
        }

    # ========================================================================
    # Estado general del juego
    # ========================================================================
    enemigos = []
    ultimo_enemigo = pg.time.get_ticks()

    estado = {
        'jugadores': jugadores,  # CAMBIO CLAVE: ahora es un diccionario de jugadores
        'enemigos': enemigos,
        'ultimo_enemigo': ultimo_enemigo,
        'correr': True,
        'explosiones': [],
        'juego_terminado': False,
        # NUEVA CARACTERÍSTICA: Sistema de cheats
        'cheat_buffer': [],  # Buffer para detectar secuencias de teclas
        'cheats_activos': {nombre: False for nombre in CHEATS.keys()},  # Estado de cada cheat
        'mostrar_mensaje_cheat': None,  # Mensaje de cheat a mostrar
        'tiempo_mensaje_cheat': 0,  # Tiempo del mensaje
        # Variables de compatibilidad (para no romper código antiguo)
        'jugador': list(jugadores.values())[0]['rect'] if jugadores else None,  # Referencia al primer jugador
        'proyectiles': [],  # Para compatibilidad (aunque ahora cada jugador tiene los suyos)
        'vidas': VIDAS_INICIALES,  # Para compatibilidad
        'puntos': 0,  # Para compatibilidad
        'jugador_visible': True,  # Para compatibilidad
        'invulnerable': False,  # Para compatibilidad
        'tiempo_invulnerabilidad': 0  # Para compatibilidad
    }

    return estado
