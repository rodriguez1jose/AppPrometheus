# apps/tour.py
# =============================================================================
# PROMETEO — Sistema Modular de Micro-Tours Guiados
# =============================================================================
from dash import dcc, html, Input, Output, State, callback_context, no_update
from config import THEME


# ─────────────────────────────────────────────────────────────────────────────
# 1. REGISTRO MAESTRO DE TOURS GUIADOS POR RUTA / SECCIÓN
# ─────────────────────────────────────────────────────────────────────────────
TOURS_REGISTRY = {
    "/": {
        "id": "home",
        "title": "Bienvenida a Prometeo",
        "badge": "CARÁTULA PRINCIPAL",
        "steps": [
            {
                "target": "#home-hero",
                "title": "Plataforma Educativa Prometeo",
                "content": (
                    "¡Bienvenido a Prometeo! Este entorno interactivo integra laboratorios de Señales, "
                    "Sistemas e Imagenología Médica para que experimentes con simulaciones físicas, "
                    "procesamiento de datos y diagnóstico en tiempo real."
                ),
            },
            {
                "target": "#home-card-sys",
                "title": "Módulo de Señales y Sistemas",
                "content": (
                    "Explora descomposición espectral en Series de Fourier, transformada continua de Fourier, "
                    "convolución interactiva de señales sin demoras, Teorema de Muestreo de Nyquist y controladores PID."
                ),
            },
            {
                "target": "#home-card-imaging",
                "title": "Módulo de Imagenología Médica",
                "content": (
                    "Accede a los laboratorios virtuales de Tomografía Computarizada (CT), Resonancia Magnética (MRI), "
                    "Radiografía Digital (RX) y el banco de Casos Clínicos Diagnósticos con imágenes de fantomas reales."
                ),
            },
            {
                "target": "#theme-toggle-btn",
                "title": "Selector de Modo Visual",
                "content": (
                    "Personaliza tu experiencia de estudio alternando entre el Modo Oscuro de alto contraste "
                    "y el Modo Claro en cualquier momento con un solo clic."
                ),
            },
            {
                "target": "#home-link-docente",
                "title": "Portal de Cátedra y Docente",
                "content": (
                    "Acceso restringido para el profesor titular para visualizar métricas analíticas, "
                    "evaluaciones formativas y calificaciones académicas de los estudiantes."
                ),
            },
            {
                "target": "#tour-launcher-btn",
                "title": "Tours Contextuales en Cualquier Sección",
                "content": (
                    "Este botón flotante de Guía te acompañará en todas las pantallas. Haz clic en él "
                    "cuando desees conocer los controles, gráficas y simuladores de la sección en la que te encuentres."
                ),
            },
        ],
    },
    "/imaging/mri": {
        "id": "mri",
        "title": "Resonancia Magnética (MRI)",
        "badge": "IMAGENOLOGÍA MÉDICA",
        "steps": [
            {
                "target": "#mri-tabs-principal",
                "title": "Pestañas de Resonancia Magnética",
                "content": (
                    "Este módulo cubre la resonancia desde los espines cuánticos hasta la adquisición clínica. "
                    "Navega entre las pestañas superiores para explorar cada faceta de la modalidad."
                ),
            },
            {
                "target": "#mri-tab-btn-fisica",
                "title": "1. Física Guiada (Fundamentos)",
                "content": (
                    "Recorrido de 9 etapas interactivas con diagramas y formulación rigurosa: el imán superconductor, "
                    "orientación de espines nucleares de ¹H, precesión a frecuencia de Larmor y relajación longitudinal y transversal."
                ),
            },
            {
                "target": "#mri-tab-btn-secuencias",
                "title": "2. Secuencias y Cronogramas de Pulsos",
                "content": (
                    "Simula los diagramas temporales de RF y gradientes para Spin Echo (SE), Gradient Echo (GRE), "
                    "Inversion Recovery (IR) y Echo Planar Imaging (EPI). Experimenta modificando TE, TR, TI y ETL."
                ),
            },
            {
                "target": "#mri-tab-btn-kspace",
                "title": "3. Laboratorio de Espacio K",
                "content": (
                    "Visualiza la codificación en frecuencia espacial 2D, filtrado pasabajos y pasaaltos, submuestreo "
                    "y la reconstrucción por transformada inversa de Fourier 2D (iFFT2) con simulación de artefactos clínicos."
                ),
            },
            {
                "target": "#mri-tab-btn-contraste",
                "title": "4. Ponderación Tisular y Contraste",
                "content": (
                    "Descubre cómo interactúan el tiempo de eco (TE) y el tiempo de repetición (TR) para resaltar "
                    "LCR, sustancia gris, sustancia blanca y grasa en imágenes ponderadas en T1, T2 o Densidad Protónica (DP)."
                ),
            },
            {
                "target": "#mri-tab-btn-simulador",
                "title": "5. Simulador 3D de Bloch y Ecos",
                "content": (
                    "Integra numéricamente las ecuaciones vectoriales de Bloch en 3D, observando la magnetización neta transversal "
                    "y longitudinal, el dephasing por inhomogeneidad T2* y calculadoras de física de RM."
                ),
            },
            {
                "target": "#mri-tab-btn-actividades",
                "title": "6. Autoevaluación y Tutor IA",
                "content": (
                    "Evalúa tus conocimientos mediante el Quiz interactivo con feedback clínico inmediato "
                    "o formula dudas teóricas avanzadas al Asistente IA de Resonancia Magnética."
                ),
            },
        ],
    },
    "/sys": {
        "id": "sys",
        "title": "Señales y Sistemas",
        "badge": "PROCESAMIENTO DE SEÑALES",
        "steps": [
            {
                "target": "#sys-sidebar",
                "title": "Menú Lateral de Señales y Sistemas",
                "content": (
                    "Accede a los diferentes módulos de análisis en tiempo y frecuencia a través de la barra de navegación lateral."
                ),
            },
            {
                "target": "a[href='/sys/fourier']",
                "title": "Series de Fourier",
                "content": (
                    "Descompón ondas cuadradas, triangulares y funciones continuas en coeficientes trigonométricos "
                    "y analiza el fenómeno de Gibbs al variar el número de armónicos en tiempo real."
                ),
            },
            {
                "target": "a[href='/sys/convolucion']",
                "title": "Simulador de Convolución Continua",
                "content": (
                    "Observa el desplazamiento, solapamiento e integración entre dos funciones f(t) y g(t) con una animación "
                    "fluida y optimizada que previene sobrecargas de procesamiento."
                ),
            },
            {
                "target": "a[href='/sys/fourier-tf']",
                "title": "Transformada de Fourier",
                "content": (
                    "Estudia la densidad espectral de magnitud y fase para pulsos aperiódicos y respuestas impulsionales."
                ),
            },
            {
                "target": "a[href='/sys/muestreo']",
                "title": "Muestreo y Teorema de Nyquist",
                "content": (
                    "Experimenta el efecto de aliasing y submuestreo al comparar la frecuencia de la señal con la frecuencia de muestreo."
                ),
            },
            {
                "target": "a[href='/sys/control']",
                "title": "Control y Diseño PID",
                "content": (
                    "Sintoniza ganancias proporcional, integral y derivativa en lazos de control cerrados y analiza el tiempo de establecimiento."
                ),
            },
        ],
    },
    "/imaging": {
        "id": "imaging",
        "title": "Hub de Imagenología",
        "badge": "DIAGNÓSTICO MÉDICO",
        "steps": [
            {
                "target": "#imaging-hub-header",
                "title": "Centro de Imagenología Médica",
                "content": (
                    "Aquí convergen las tecnologías radiológicas y magnéticas de diagnóstico. Selecciona una tarjeta "
                    "para entrar al laboratorio interactivo de la modalidad correspondiente."
                ),
            },
            {
                "target": "#imaging-card-ct",
                "title": "Tomografía Computarizada (CT)",
                "content": (
                    "Estudia la atenuación radiológica exponencial, unidades Hounsfield (HU), proyecciones de Radon y reconstrucción por retroproyección filtrada (FBP)."
                ),
            },
            {
                "target": "#imaging-card-mri",
                "title": "Resonancia Magnética (MRI)",
                "content": (
                    "Explora la física de relajación T1/T2, el dominio del espacio K, secuencias clínicas y contraste tisular."
                ),
            },
            {
                "target": "#imaging-card-rx",
                "title": "Radiografía Digital (RX)",
                "content": (
                    "Analiza la generación de rayos X en el ánodo, dispersión Compton, absorción fotoeléctrica y postprocesado."
                ),
            },
            {
                "target": "#imaging-card-casos",
                "title": "Casos Clínicos Interactivos",
                "content": (
                    "Desafíos basados en imágenes reales para aplicar criterios de diagnóstico, selección de ventana y correlación clínica."
                ),
            },
        ],
    },
    "/imaging/ct": {
        "id": "ct",
        "title": "Tomografía Computarizada",
        "badge": "IMAGENOLOGÍA MÉDICA",
        "steps": [
            {
                "target": ".ct-sidebar",
                "title": "Navegación de Tomografía",
                "content": (
                    "Accede a fundamentos teóricos de atenuación, simulador de adquisiciones tomográficas y visor de procesamiento."
                ),
            },
            {
                "target": "a[href='/imaging/ct/procesamiento']",
                "title": "Procesamiento y Ventanas Hounsfield",
                "content": (
                    "Aplica filtros espaciales, corrección gamma y ventanas radiológicas preestablecidas para cerebro, hueso, mediastino y pulmón."
                ),
            },
            {
                "target": "a[href='/imaging/ct/simulador']",
                "title": "Simulador de Retroproyección Filtrada (FBP)",
                "content": (
                    "Configura el número de proyecciones angulares y filtros (Ram-Lak, Cosine, Hamming) para reconstruir el fantoma de Shepp-Logan."
                ),
            },
        ],
    },
    "/imaging/rx": {
        "id": "rx",
        "title": "Rayos X Digital",
        "badge": "IMAGENOLOGÍA MÉDICA",
        "steps": [
            {
                "target": ".sidebar",
                "title": "Módulo de Radiología Digital",
                "content": (
                    "Consulta los principios del tubo de rayos X, el espectro de bremsstrahlung, la formación de imagen y filtros espaciales."
                ),
            },
            {
                "target": "#rx-boton-asistente-ia",
                "title": "Asistente IA de Radiología",
                "content": (
                    "Tutor académico en línea disponible para resolver dudas sobre factores de exposición (kVp, mAs), colimación y dosimetría."
                ),
            },
        ],
    },
    "/imaging/casos": {
        "id": "casos",
        "title": "Casos Clínicos Diagnósticos",
        "badge": "RETOS CLÍNICOS",
        "steps": [
            {
                "target": "#main-app-container",
                "title": "Laboratorio de Retos Clínicos",
                "content": (
                    "Analiza la historia del paciente, inspecciona las imágenes diagnósticas en diferentes modalidades "
                    "y selecciona los hallazgos radiológicos correctos para completar el desafío."
                ),
            },
        ],
    },
    "/docente": {
        "id": "docente",
        "title": "Panel Docente",
        "badge": "GESTIÓN ACADÉMICA",
        "steps": [
            {
                "target": "#main-app-container",
                "title": "Portal de Cátedra",
                "content": (
                    "Área protegida para docentes. Permite supervisar el progreso de los estudiantes, consultar analíticas "
                    "y gestionar actividades prácticas sin alterar el flujo público de los estudiantes."
                ),
            },
        ],
    },
}


# ─────────────────────────────────────────────────────────────────────────────
# 2. FUNCIONES DE AYUDA Y BÚSQUEDA DE TOURS
# ─────────────────────────────────────────────────────────────────────────────
def get_tour_for_pathname(pathname: str | None) -> dict:
    """Devuelve el tour configurado para la ruta activa o el más específico disponible."""
    if not pathname or pathname in ("/", ""):
        return TOURS_REGISTRY["/"]

    clean_path = pathname.rstrip("/")
    if clean_path in TOURS_REGISTRY:
        return TOURS_REGISTRY[clean_path]

    sorted_prefixes = sorted(
        [k for k in TOURS_REGISTRY.keys() if k != "/"],
        key=len,
        reverse=True,
    )
    for prefix in sorted_prefixes:
        if clean_path.startswith(prefix):
            return TOURS_REGISTRY[prefix]

    return TOURS_REGISTRY["/"]


# ─────────────────────────────────────────────────────────────────────────────
# 3. CONSTRUCTORES DE COMPONENTES VISUALES
# ─────────────────────────────────────────────────────────────────────────────
def build_welcome_modal() -> html.Div:
    """Construye la ventana modal de bienvenida con estilo Prometeo y checkbox de persistencia."""
    return html.Div(
        id="tour-welcome-modal",
        className="tour-welcome-backdrop",
        style={"display": "none"},
        children=[
            html.Div(
                className="tour-welcome-box",
                children=[
                    # Cabecera / Badge
                    html.Div(
                        [
                            html.I(className="fa-solid fa-compass", style={"marginRight": "8px", "color": THEME["accent_cyan"]}),
                            html.Span("MICRO-TOURS EDUCATIVOS PROMETEO", style={"letterSpacing": "2px", "fontSize": "11px", "fontWeight": "800"}),
                        ],
                        style={
                            "display": "inline-flex",
                            "alignItems": "center",
                            "padding": "6px 14px",
                            "borderRadius": "20px",
                            "background": "rgba(56, 189, 248, 0.12)",
                            "border": "1px solid rgba(56, 189, 248, 0.35)",
                            "color": THEME["accent_cyan"],
                            "marginBottom": "16px",
                        },
                    ),

                    # Título y Subtítulo
                    html.H2(
                        "¡Bienvenido a Prometeo!",
                        style={
                            "fontSize": "28px",
                            "fontWeight": "800",
                            "color": "#ffffff",
                            "margin": "0 0 6px 0",
                            "letterSpacing": "-0.5px",
                        },
                    ),
                    html.Div(
                        "Plataforma Interactiva para Señales, Sistemas e Imagenología Médica",
                        style={
                            "color": THEME["accent_cyan"],
                            "fontSize": "14px",
                            "fontWeight": "600",
                            "marginBottom": "18px",
                        },
                    ),
                    html.P(
                        "¿Es tu primera visita? Hemos preparado micro-recorridos guiados paso a paso para ayudarte "
                        "a descubrir para qué sirve cada gráfica, simulador físico, control de parámetros y herramienta clínica.",
                        style={
                            "color": THEME["text_muted"],
                            "fontSize": "14px",
                            "lineHeight": "1.65",
                            "margin": "0 0 20px 0",
                        },
                    ),

                    # Puntos clave del tour
                    html.Div(
                        [
                            html.Div(
                                [
                                    html.I(className="fa-solid fa-sliders", style={"color": THEME["accent_cyan"], "width": "24px"}),
                                    html.Span("Aprende qué hace cada parámetro físico y control numérico.", style={"color": THEME["text"], "fontSize": "13.5px"}),
                                ],
                                style={"display": "flex", "alignItems": "center", "marginBottom": "10px"},
                            ),
                            html.Div(
                                [
                                    html.I(className="fa-solid fa-chart-line", style={"color": THEME["accent_purple"], "width": "24px"}),
                                    html.Span("Interpreta curvas temporales, espectros y mapas de espacio K.", style={"color": THEME["text"], "fontSize": "13.5px"}),
                                ],
                                style={"display": "flex", "alignItems": "center", "marginBottom": "10px"},
                            ),
                            html.Div(
                                [
                                    html.I(className="fa-solid fa-lightbulb", style={"color": THEME["accent_amber"], "width": "24px"}),
                                    html.Span("Guías no intrusivas: puedes saltar o reactivar el tour cuando gustes.", style={"color": THEME["text"], "fontSize": "13.5px"}),
                                ],
                                style={"display": "flex", "alignItems": "center"},
                            ),
                        ],
                        style={
                            "background": "rgba(255, 255, 255, 0.03)",
                            "border": f"1px solid {THEME['card_border']}",
                            "borderRadius": "12px",
                            "padding": "16px 18px",
                            "marginBottom": "20px",
                        },
                    ),

                    # Checkbox: No volver a mostrar en futuras visitas
                    dcc.Checklist(
                        id="tour-welcome-dont-show",
                        options=[{"label": " No volver a mostrar esta bienvenida en futuras visitas", "value": "dont_show"}],
                        value=[],
                        style={
                            "color": THEME["text_muted"],
                            "fontSize": "13px",
                            "marginBottom": "24px",
                            "cursor": "pointer",
                            "userSelect": "none",
                        },
                    ),

                    # Botones de Acción
                    html.Div(
                        [
                            html.Button(
                                [
                                    html.I(className="fa-solid fa-play", style={"marginRight": "8px"}),
                                    "Iniciar Micro-Tour Guiado",
                                ],
                                id="tour-btn-start",
                                n_clicks=0,
                                className="tour-btn-primary",
                                style={"flex": "1.3", "justifyContent": "center", "padding": "12px 18px"},
                            ),
                            html.Button(
                                [
                                    html.I(className="fa-solid fa-arrow-right-from-bracket", style={"marginRight": "8px"}),
                                    "Explorar por mi cuenta",
                                ],
                                id="tour-btn-dismiss",
                                n_clicks=0,
                                className="tour-btn-secondary",
                                style={"flex": "1", "justifyContent": "center", "padding": "12px 16px"},
                            ),
                        ],
                        style={"display": "flex", "gap": "12px", "flexWrap": "wrap"},
                    ),
                ],
            ),
        ],
    )


def build_tour_card() -> html.Div:
    """
    Construye la tarjeta flotante estática del tour.
    Sus elementos internos están siempre montados en el DOM para evitar re-montajes dinámicos.
    """
    return html.Div(
        id="tour-card-wrapper",
        className="tour-card-wrapper",
        style={"display": "none"},
        children=[
            html.Div(
                className="tour-card-content",
                children=[
                    # Cabecera de la tarjeta
                    html.Div(
                        [
                            html.Div(
                                [
                                    html.I(className="fa-solid fa-route", style={"color": THEME["accent_cyan"], "marginRight": "7px"}),
                                    html.Span(id="tour-card-badge", children="MICRO-TOUR", style={"color": THEME["accent_cyan"], "fontSize": "10.5px", "fontWeight": "800", "letterSpacing": "1.5px"}),
                                    html.Span(id="tour-card-step-text", children=" · Paso 1 de 1", style={"color": THEME["text_muted"], "fontSize": "11px", "marginLeft": "4px"}),
                                ],
                                style={"display": "flex", "alignItems": "center"},
                            ),
                            html.Button(
                                html.I(className="fa-solid fa-xmark"),
                                id="tour-btn-close",
                                n_clicks=0,
                                className="tour-close-btn",
                                title="Cerrar tour",
                            ),
                        ],
                        style={"display": "flex", "justifyContent": "space-between", "alignItems": "center"},
                    ),

                    # Barra de progreso del tour
                    html.Div(
                        html.Div(id="tour-card-progress", className="tour-progress-fill", style={"width": "10%"}),
                        className="tour-progress-track",
                    ),

                    # Título del elemento/paso
                    html.H4(
                        id="tour-card-title",
                        children="",
                        style={
                            "fontSize": "16px",
                            "fontWeight": "700",
                            "color": "#ffffff",
                            "margin": "0 0 8px 0",
                        },
                    ),

                    # Contenido didáctico
                    html.P(
                        id="tour-card-content",
                        children="",
                        style={
                            "fontSize": "13.5px",
                            "color": THEME["text_muted"],
                            "lineHeight": "1.6",
                            "margin": "0 0 16px 0",
                        },
                    ),

                    # Controles de Navegación
                    html.Div(
                        [
                            # Botón Saltar
                            html.Button("Saltar Tour", id="tour-btn-skip", n_clicks=0, className="tour-btn-skip"),

                            # Botones Anterior y Siguiente
                            html.Div(
                                [
                                    html.Button(
                                        [html.I(className="fa-solid fa-chevron-left", style={"marginRight": "5px"}), "Anterior"],
                                        id="tour-btn-prev",
                                        n_clicks=0,
                                        className="tour-btn-secondary",
                                        disabled=True,
                                    ),
                                    html.Button(
                                        ["Siguiente", html.I(className="fa-solid fa-chevron-right", style={"marginLeft": "6px"})],
                                        id="tour-btn-next",
                                        n_clicks=0,
                                        className="tour-btn-primary",
                                    ),
                                ],
                                style={"display": "flex", "gap": "8px", "alignItems": "center"},
                            ),
                        ],
                        style={"display": "flex", "justifyContent": "space-between", "alignItems": "center"},
                    ),
                ],
            ),
        ],
    )


def build_tour_launcher_button() -> html.Button:
    """Construye el botón flotante permanente para iniciar/reactivar el tour en cualquier momento."""
    return html.Button(
        [
            html.I(className="fa-solid fa-compass", style={"marginRight": "8px", "fontSize": "15px"}),
            html.Span("Guía / Tour", style={"fontWeight": "600", "fontSize": "13px"}),
        ],
        id="tour-launcher-btn",
        n_clicks=0,
        className="tour-launcher-btn",
        title="Iniciar tour guiado de esta sección",
    )


def build_spotlight_backdrop() -> html.Div:
    """Fondo atenuador suave para enfocar la atención en el elemento resaltado."""
    return html.Div(
        id="tour-spotlight-backdrop",
        className="tour-spotlight-backdrop",
        style={"display": "none"},
    )


# ─────────────────────────────────────────────────────────────────────────────
# 4. REGISTRO DE CALLBACKS DEL SISTEMA DE TOURS
# ─────────────────────────────────────────────────────────────────────────────
def register_tour_callbacks(app):
    """Registra los callbacks y clientesides que coordinan el sistema de micro-tours."""

    # 1. Actualización de Preferencias en LocalStorage (No volver a mostrar)
    @app.callback(
        Output("tour-preferences-store", "data"),
        Input("tour-btn-start", "n_clicks"),
        Input("tour-btn-dismiss", "n_clicks"),
        State("tour-welcome-dont-show", "value"),
        State("tour-preferences-store", "data"),
        prevent_initial_call=True,
    )
    def guardar_preferencias_tour(start_clicks, dismiss_clicks, dont_show_values, current_prefs):
        ctx = callback_context
        if not ctx.triggered:
            return no_update

        # Validar que realmente fue un clic
        triggered_val = ctx.triggered[0]["value"]
        if not triggered_val:
            return no_update

        current = current_prefs or {}
        dont_show = bool(dont_show_values and "dont_show" in dont_show_values)
        return {
            **current,
            "dont_show_again": dont_show,
            "session_dismissed": True,
        }

    # 2. Control de Apertura / Cierre de la Modal de Bienvenida
    @app.callback(
        Output("tour-welcome-modal", "style"),
        Input("tour-btn-start", "n_clicks"),
        Input("tour-btn-dismiss", "n_clicks"),
        Input("tour-preferences-store", "data"),
        prevent_initial_call=False,
    )
    def gestionar_modal_bienvenida(start_clicks, dismiss_clicks, prefs):
        ctx = callback_context
        if ctx.triggered:
            trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
            trigger_val = ctx.triggered[0]["value"]
            if trigger_id in ("tour-btn-start", "tour-btn-dismiss") and trigger_val:
                return {"display": "none"}

        # Verificar si en localStorage ya está marcado no volver a mostrar o si se cerró en sesión
        prefs = prefs or {}
        if prefs.get("dont_show_again") or prefs.get("session_dismissed"):
            return {"display": "none"}

        # Por defecto, mostrar la modal en primera visita
        return {"display": "flex"}

    # 3. Máquina de Estados del Tour Activo (Iniciar, Siguiente, Anterior, Finalizar)
    @app.callback(
        Output("tour-state-store", "data"),
        Input("tour-btn-start", "n_clicks"),
        Input("tour-launcher-btn", "n_clicks"),
        Input("tour-btn-next", "n_clicks"),
        Input("tour-btn-prev", "n_clicks"),
        Input("tour-btn-close", "n_clicks"),
        Input("tour-btn-skip", "n_clicks"),
        State("tour-state-store", "data"),
        State("url", "pathname"),
        prevent_initial_call=True,
    )
    def gestionar_estado_tour(start_clicks, launcher_clicks, next_clicks, prev_clicks, close_clicks, skip_clicks, current_state, pathname):
        ctx = callback_context
        if not ctx.triggered:
            return no_update

        trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
        trigger_val = ctx.triggered[0]["value"]

        # Protección fundamental contra eventos de montaje (trigger_val debe ser > 0)
        if not trigger_val:
            return no_update

        state = current_state or {"active": False, "step": 0, "tour_id": None, "target": ""}
        tour = get_tour_for_pathname(pathname)
        steps = tour.get("steps", [])
        total_steps = len(steps)

        # Iniciar tour desde modal o launcher
        if trigger_id in ("tour-btn-start", "tour-launcher-btn"):
            if not steps:
                return {"active": False, "step": 0, "tour_id": None, "target": ""}
            return {
                "active": True,
                "step": 0,
                "tour_id": tour.get("id", "home"),
                "target": steps[0].get("target", ""),
            }

        # Cerrar o saltar tour
        if trigger_id in ("tour-btn-close", "tour-btn-skip"):
            return {"active": False, "step": 0, "tour_id": None, "target": ""}

        # Avanzar al siguiente paso
        if trigger_id == "tour-btn-next":
            cur_step = state.get("step", 0)
            next_step = cur_step + 1
            if next_step >= total_steps:
                # Fin del tour
                return {"active": False, "step": 0, "tour_id": None, "target": ""}
            return {
                "active": True,
                "step": next_step,
                "tour_id": tour.get("id", "home"),
                "target": steps[next_step].get("target", ""),
            }

        # Retroceder al paso anterior
        if trigger_id == "tour-btn-prev":
            cur_step = state.get("step", 0)
            prev_step = max(0, cur_step - 1)
            return {
                "active": True,
                "step": prev_step,
                "tour_id": tour.get("id", "home"),
                "target": steps[prev_step].get("target", ""),
            }

        return state

    # 4. Actualización Visual de la Tarjeta Flotante y Backdrop
    @app.callback(
        Output("tour-card-wrapper", "style"),
        Output("tour-spotlight-backdrop", "style"),
        Output("tour-card-badge", "children"),
        Output("tour-card-step-text", "children"),
        Output("tour-card-progress", "style"),
        Output("tour-card-title", "children"),
        Output("tour-card-content", "children"),
        Output("tour-btn-prev", "disabled"),
        Output("tour-btn-next", "children"),
        Input("tour-state-store", "data"),
        State("url", "pathname"),
    )
    def actualizar_tarjeta_tour(state, pathname):
        state = state or {}
        if not state.get("active"):
            return (
                {"display": "none"},
                {"display": "none"},
                "MICRO-TOUR",
                " · Paso 1 de 1",
                {"width": "0%"},
                "",
                "",
                True,
                "Siguiente",
            )

        tour = get_tour_for_pathname(pathname)
        steps = tour.get("steps", [])
        if not steps:
            return (
                {"display": "none"},
                {"display": "none"},
                "MICRO-TOUR",
                " · Paso 1 de 1",
                {"width": "0%"},
                "",
                "",
                True,
                "Siguiente",
            )

        total_steps = len(steps)
        step_idx = min(state.get("step", 0), total_steps - 1)
        step_data = steps[step_idx]

        step_num = step_idx + 1
        pct = int((step_num / total_steps) * 100)
        is_first = (step_idx == 0)
        is_last = (step_num == total_steps)

        next_btn_children = (
            [html.I(className="fa-solid fa-check", style={"marginRight": "6px"}), "Finalizar"]
            if is_last
            else ["Siguiente", html.I(className="fa-solid fa-chevron-right", style={"marginLeft": "6px"})]
        )

        return (
            {"display": "block"},
            {"display": "block"},
            tour.get("badge", "MICRO-TOUR"),
            f" · Paso {step_num} de {total_steps}",
            {"width": f"{pct}%"},
            step_data.get("title", ""),
            step_data.get("content", ""),
            is_first,
            next_btn_children,
        )

    # 5. Clientside Callback: Resaltado (Spotlight) y Desplazamiento Suave
    app.clientside_callback(
        """
        function(tourState) {
            // Limpiar resaltados previos en el DOM
            var previous = document.querySelectorAll('.tour-active-highlight');
            for (var i = 0; i < previous.length; i++) {
                previous[i].classList.remove('tour-active-highlight');
            }

            if (!tourState || !tourState.active || !tourState.target) {
                return window.dash_clientside.no_update;
            }

            function applySpotlight() {
                var target = document.querySelector(tourState.target);
                if (target) {
                    target.classList.add('tour-active-highlight');
                    target.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }
            }

            setTimeout(applySpotlight, 60);
            setTimeout(applySpotlight, 200);
            setTimeout(applySpotlight, 500);

            return window.dash_clientside.no_update;
        }
        """,
        Output("tour-spotlight-dummy", "children"),
        Input("tour-state-store", "data"),
    )
