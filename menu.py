# ============================================================================
# ARCHIVO: menu.py
# ============================================================================
"""
Módulo de menús del juego.
Proporciona interfaces para seleccionar opciones como la cantidad de jugadores.
"""
import pygame as pg

# Inicializar fuentes
pg.font.init()
FUENTE_TITULO = pg.font.Font(None, 72)
FUENTE_SUBTITULO = pg.font.Font(None, 56)
FUENTE_OPCIONES = pg.font.Font(None, 48)
FUENTE_INSTRUCCIONES = pg.font.Font(None, 32)
FUENTE_PEQUEÑA = pg.font.Font(None, 24)

# Configuración del juego
NOMBRE_JUEGO = "SPACE INVADERS"
DESCRIPCION_JUEGO = "Defiende tu planeta de invasores extraterrestres"
CREADOR = "Creado por estudiantes de 3ros"


def mostrar_pantalla_bienvenida(ventana, ancho, alto):
    """
    Muestra la pantalla de bienvenida con el nombre y temática del juego.

    Args:
        ventana: Superficie de la ventana.
        ancho: Ancho de la ventana.
        alto: Alto de la ventana.
    """
    esperando = True
    reloj = pg.time.Clock()
    contador_parpadeo = 0

    while esperando:
        contador_parpadeo += 1

        # Procesar eventos
        for evento in pg.event.get():
            if evento.type == pg.QUIT:
                pg.quit()
                exit()
            if evento.type == pg.KEYDOWN:
                if evento.key in (pg.K_RETURN, pg.K_SPACE):
                    esperando = False

        # Dibujar fondo con gradiente simulado
        ventana.fill((10, 15, 30))

        # Dibujar decoración superior
        pg.draw.line(ventana, (0, 255, 150), (50, 80), (ancho - 50, 80), 2)

        # Dibujar título principal
        titulo_principal = FUENTE_TITULO.render(NOMBRE_JUEGO, True, (0, 255, 150))
        rect_titulo = titulo_principal.get_rect(center=(ancho // 2, 100))
        ventana.blit(titulo_principal, rect_titulo)

        # Efecto de parpadeo en el título
        if (contador_parpadeo // 20) % 2 == 0:
            # Dibujar borde alrededor del título
            rect_expandido = rect_titulo.inflate(20, 20)
            pg.draw.rect(ventana, (0, 255, 150), rect_expandido, 2)

        # Dibujar descripción del juego
        descripcion = FUENTE_INSTRUCCIONES.render(
            DESCRIPCION_JUEGO,
            True,
            (100, 200, 255)
        )
        rect_desc = descripcion.get_rect(center=(ancho // 2, 200))
        ventana.blit(descripcion, rect_desc)

        # Dibujar línea decorativa
        pg.draw.line(ventana, (0, 200, 255), (100, 250), (ancho - 100, 250), 1)

        # Dibujar temática del juego (información adicional)
        tematica = [
            "Protege el planeta de invasores",
            "Coopera con otros jugadores",
            "¡Sobrevive y obtén la máxima puntuación!"
        ]

        y_tematica = 300
        for linea in tematica:
            texto = FUENTE_INSTRUCCIONES.render(linea, True, (200, 200, 100))
            rect_texto = texto.get_rect(center=(ancho // 2, y_tematica))
            ventana.blit(texto, rect_texto)
            y_tematica += 50

        # Dibujar información del creador
        info_creador = FUENTE_PEQUEÑA.render(CREADOR, True, (150, 150, 150))
        rect_creador = info_creador.get_rect(center=(ancho // 2, alto - 120))
        ventana.blit(info_creador, rect_creador)

        # Dibujar instrucciones para continuar con efecto de parpadeo
        if (contador_parpadeo // 15) % 2 == 0:
            instrucciones = FUENTE_INSTRUCCIONES.render(
                "Presiona ENTER o SPACE para continuar",
                True,
                (100, 255, 100)
            )
            rect_inst = instrucciones.get_rect(center=(ancho // 2, alto - 50))
            ventana.blit(instrucciones, rect_inst)

        # Dibujar decoración inferior
        pg.draw.line(ventana, (0, 255, 150), (50, alto - 30), (ancho - 50, alto - 30), 2)

        # Actualizar pantalla
        pg.display.flip()
        reloj.tick(60)


def seleccionar_numero_jugadores(ventana, ancho, alto):
    """
    Muestra un menú interactivo para seleccionar el número de jugadores (1-3).

    El usuario puede usar las flechas para navegar y ENTER/SPACE para confirmar.

    Args:
        ventana: Superficie de la ventana.
        ancho: Ancho de la ventana.
        alto: Alto de la ventana.

    Returns:
        int: Número de jugadores seleccionados (1, 2 o 3).
    """
    seleccion = 1  # Selección inicial (1 jugador)
    seleccionando = True
    reloj = pg.time.Clock()

    while seleccionando:
        # Procesar eventos
        for evento in pg.event.get():
            if evento.type == pg.QUIT:
                pg.quit()
                exit()

            if evento.type == pg.KEYDOWN:
                # Navegar con flechas arriba/abajo
                if evento.key == pg.K_UP:
                    seleccion = max(1, seleccion - 1)
                elif evento.key == pg.K_DOWN:
                    seleccion = min(3, seleccion + 1)

                # Seleccionar con ENTER o SPACE
                elif evento.key in (pg.K_RETURN, pg.K_SPACE):
                    seleccionando = False

        # Dibujar fondo
        ventana.fill((20, 20, 40))

        # Dibujar título
        titulo = FUENTE_TITULO.render("SELECCIONA JUGADORES", True, (255, 200, 0))
        rect_titulo = titulo.get_rect(center=(ancho // 2, 50))
        ventana.blit(titulo, rect_titulo)

        # Dibujar opciones
        opciones = [1, 2, 3]
        y_inicio = 200
        espacio_entre = 100

        for i, opcion in enumerate(opciones):
            y = y_inicio + (i * espacio_entre)

            # Cambiar color y tamaño según si está seleccionado
            if opcion == seleccion:
                color = (0, 255, 100)  # Verde brillante
                tamaño_fuente = 60
                fuente = pg.font.Font(None, tamaño_fuente)
                prefijo = ">> "
                sufijo = " <<"
            else:
                color = (200, 200, 200)  # Gris
                tamaño_fuente = 48
                fuente = FUENTE_OPCIONES
                prefijo = ""
                sufijo = ""

            texto_opcion = fuente.render(
                f"{prefijo}{opcion} JUGADOR{'ES' if opcion != 1 else ''}{sufijo}",
                True,
                color
            )
            rect_opcion = texto_opcion.get_rect(center=(ancho // 2, y))
            ventana.blit(texto_opcion, rect_opcion)

        # Dibujar instrucciones
        instrucciones = FUENTE_INSTRUCCIONES.render(
            "↑/↓ para navegar | ENTER para confirmar",
            True,
            (150, 150, 150)
        )
        rect_instrucciones = instrucciones.get_rect(center=(ancho // 2, alto - 60))
        ventana.blit(instrucciones, rect_instrucciones)

        # Actualizar pantalla
        pg.display.flip()
        reloj.tick(60)  # 60 FPS

    return seleccion


def mostrar_instrucciones(ventana, numero_jugadores, ancho, alto):
    """
    Muestra una pantalla de instrucciones antes de iniciar el juego.

    Args:
        ventana: Superficie de la ventana.
        numero_jugadores: Número de jugadores seleccionados.
        ancho: Ancho de la ventana.
        alto: Alto de la ventana.
    """
    # Mapeo de instrucciones por número de jugadores
    controles_por_jugador = [
        {},  # Índice 0 (sin usar)
        {
            1: ("Jugador 1", [
                "↑ ↓ ← → : Mover",
                "SPACE : Disparar"
            ])
        },
        {
            1: ("Jugador 1", [
                "↑ ↓ ← → : Mover",
                "SPACE : Disparar"
            ]),
            2: ("Jugador 2", [
                "W A S D : Mover",
                "F : Disparar"
            ])
        },
        {
            1: ("Jugador 1", [
                "↑ ↓ ← → : Mover",
                "SPACE : Disparar"
            ]),
            2: ("Jugador 2", [
                "W A S D : Mover",
                "F : Disparar"
            ]),
            3: ("Jugador 3", [
                "MOUSE : Mover",
                "CLICK : Disparar"
            ])
        }
    ]

    esperando = True
    reloj = pg.time.Clock()

    while esperando:
        for evento in pg.event.get():
            if evento.type == pg.QUIT:
                pg.quit()
                exit()
            if evento.type == pg.KEYDOWN:
                if evento.key in (pg.K_RETURN, pg.K_SPACE):
                    esperando = False

        # Dibujar fondo
        ventana.fill((20, 20, 40))

        # Dibujar título
        titulo = FUENTE_TITULO.render("CONTROLES", True, (255, 200, 0))
        rect_titulo = titulo.get_rect(center=(ancho // 2, 30))
        ventana.blit(titulo, rect_titulo)

        # Dibujar instrucciones por jugador
        controles = controles_por_jugador[numero_jugadores]
        y_offset = 120

        for num_jugador in range(1, numero_jugadores + 1):
            nombre_jugador, teclas = controles[num_jugador]

            # Colores de los jugadores
            colores = {
                1: (0, 150, 255),      # Azul
                2: (255, 100, 100),    # Rojo
                3: (100, 255, 100)     # Verde
            }
            color = colores.get(num_jugador, (200, 200, 200))

            # Nombre del jugador
            texto_nombre = FUENTE_OPCIONES.render(nombre_jugador, True, color)
            ventana.blit(texto_nombre, (50, y_offset))

            # Controles
            y_offset += 50
            for tecla in teclas:
                texto_tecla = FUENTE_INSTRUCCIONES.render(f"  {tecla}", True, (200, 200, 200))
                ventana.blit(texto_tecla, (70, y_offset))
                y_offset += 40

            y_offset += 20

        # Instrucciones finales
        instrucciones = FUENTE_INSTRUCCIONES.render(
            "Presiona ENTER para comenzar",
            True,
            (150, 150, 150)
        )
        rect_instrucciones = instrucciones.get_rect(center=(ancho // 2, alto - 60))
        ventana.blit(instrucciones, rect_instrucciones)

        # Actualizar pantalla
        pg.display.flip()
        reloj.tick(60)
