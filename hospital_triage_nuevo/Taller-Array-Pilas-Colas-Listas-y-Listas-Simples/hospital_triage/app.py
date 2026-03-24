# app.py
# Interfaz Streamlit - todas las etiquetas en español, sin código visible para el usuario.
# Se conecta con HospitalService para todas las operaciones.

import streamlit as st
from services.hospital_service import HospitalService

# ------------------------------------------------------------------ #
#  CONFIGURACIÓN DE LA PÁGINA
# ------------------------------------------------------------------ #

st.set_page_config(
    page_title="Sistema de Urgencias Hospitalarias",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------------ #
#  CSS PERSONALIZADO  - apariencia médica limpia
# ------------------------------------------------------------------ #

st.markdown("""
<style>
    /* Fondo general */
    .stApp { background-color: #f0f4f8; }

    /* Barra lateral */
    [data-testid="stSidebar"] {
        background-color: #1a3c5e;
    }
    [data-testid="stSidebar"] * { color: #e8f0fe !important; }
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stTextInput label,
    [data-testid="stSidebar"] .stNumberInput label { color: #b0c8e8 !important; }

    /* Tarjetas */
    .card {
        background: white;
        border-radius: 12px;
        padding: 20px 24px;
        margin-bottom: 16px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 5px solid #2563eb;
    }
    .card-red    { border-left-color: #dc2626; }
    .card-orange { border-left-color: #ea580c; }
    .card-yellow { border-left-color: #ca8a04; }
    .card-green  { border-left-color: #16a34a; }
    .card-blue   { border-left-color: #2563eb; }

    /* Cuadrícula de camas */
    .bed-free {
        background: #dcfce7;
        border: 2px solid #16a34a;
        border-radius: 10px;
        padding: 12px 6px;
        text-align: center;
        font-size: 13px;
        font-weight: 600;
        color: #166534;
        margin: 4px;
    }
    .bed-occupied {
        background: #fee2e2;
        border: 2px solid #dc2626;
        border-radius: 10px;
        padding: 12px 6px;
        text-align: center;
        font-size: 13px;
        font-weight: 600;
        color: #991b1b;
        margin: 4px;
    }

    /* Encabezados de sección */
    .section-title {
        font-size: 20px;
        font-weight: 700;
        color: #1e3a5f;
        margin-bottom: 12px;
        padding-bottom: 6px;
        border-bottom: 2px solid #dbeafe;
    }

    /* Tarjetas de métricas */
    .metric-box {
        background: white;
        border-radius: 12px;
        padding: 18px;
        text-align: center;
        box-shadow: 0 2px 6px rgba(0,0,0,0.07);
    }
    .metric-number { font-size: 36px; font-weight: 800; color: #1a3c5e; }
    .metric-label  { font-size: 13px; color: #64748b; margin-top: 4px; }

    /* Elemento de cola */
    .queue-item {
        background: white;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 8px;
        display: flex;
        justify-content: space-between;
        box-shadow: 0 1px 4px rgba(0,0,0,0.06);
        border-left: 4px solid #6366f1;
    }

    /* Paso del historial */
    .history-step {
        background: #f8fafc;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 6px;
        border-left: 3px solid #6366f1;
        font-size: 14px;
        color: #334155;
    }

    /* Registro de acciones */
    .action-item {
        background: #fefce8;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 6px;
        font-size: 13px;
        color: #713f12;
        border-left: 3px solid #eab308;
    }

    /* Etiqueta de personal */
    .staff-tag {
        display: inline-block;
        background: #dbeafe;
        color: #1e40af;
        border-radius: 20px;
        padding: 4px 14px;
        margin: 4px;
        font-size: 13px;
        font-weight: 500;
    }
    .staff-tag-off {
        background: #f1f5f9;
        color: #94a3b8;
    }

    /* Banner de notificación */
    .banner-success {
        background: #dcfce7;
        border: 1px solid #16a34a;
        border-radius: 8px;
        padding: 12px 16px;
        color: #166534;
        font-weight: 500;
        margin-bottom: 12px;
    }
    .banner-warning {
        background: #fef9c3;
        border: 1px solid #ca8a04;
        border-radius: 8px;
        padding: 12px 16px;
        color: #713f12;
        font-weight: 500;
        margin-bottom: 12px;
    }
    .banner-error {
        background: #fee2e2;
        border: 1px solid #dc2626;
        border-radius: 8px;
        padding: 12px 16px;
        color: #991b1b;
        font-weight: 500;
        margin-bottom: 12px;
    }

    /* Ocultar elementos predeterminados de Streamlit */
    #MainMenu { visibility: hidden; }
    footer    { visibility: hidden; }
    header    { visibility: hidden; }

    /* Estilo de botón */
    .stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        padding: 10px 0;
        border: none;
    }

    /* Etiquetas de campos visibles en área principal */
    .stTextInput label,
    .stNumberInput label,
    .stSelectbox label,
    .stTextArea label,
    .stRadio label {
        color: #1e3a5f !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }

    /* Encabezados de turno en Personal Médico */
    h4 {
        color: #1e3a5f !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        margin-bottom: 8px !important;
    }

    /* Pestañas de Gestión de Personal */
    .stTabs [data-baseweb="tab"] {
        color: #1e3a5f !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }
    .stTabs [aria-selected="true"] {
        color: #2563eb !important;
        border-bottom: 2px solid #2563eb !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        background-color: white !important;
        border-radius: 8px !important;
        padding: 4px !important;
    }
</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------------ #
#  INICIALIZACIÓN DEL ESTADO DE SESIÓN
# ------------------------------------------------------------------ #

if "service" not in st.session_state:
    st.session_state.service = HospitalService()
if "notification" not in st.session_state:
    st.session_state.notification = None   # {"type": "success/warning/error", "msg": "..."}
if "selected_patient_id" not in st.session_state:
    st.session_state.selected_patient_id = None

service: HospitalService = st.session_state.service


# ------------------------------------------------------------------ #
#  FUNCIONES AUXILIARES
# ------------------------------------------------------------------ #

def show_notification():
    note = st.session_state.get("notification")
    if note:
        css_class = {
            "success": "banner-success",
            "warning": "banner-warning",
            "error":   "banner-error"
        }.get(note["type"], "banner-success")
        st.markdown(f'<div class="{css_class}">{note["msg"]}</div>', unsafe_allow_html=True)
        st.session_state.notification = None


def set_notification(msg: str, note_type: str = "success"):
    st.session_state.notification = {"type": note_type, "msg": msg}


def triage_css_class(level: int) -> str:
    return {1: "card-red", 2: "card-orange", 3: "card-yellow",
            4: "card-green", 5: "card-blue"}.get(level, "")


def triage_badge(level: int, description: str) -> str:
    colors = {1: "#dc2626", 2: "#ea580c", 3: "#ca8a04", 4: "#16a34a", 5: "#2563eb"}
    bg     = {1: "#fee2e2", 2: "#ffedd5", 3: "#fef9c3", 4: "#dcfce7", 5: "#dbeafe"}
    c = colors.get(level, "#64748b")
    b = bg.get(level, "#f1f5f9")
    return (f'<span style="background:{b};color:{c};border:1px solid {c};'
            f'border-radius:20px;padding:3px 12px;font-size:13px;font-weight:600;">'
            f'N{level} · {description}</span>')


# ------------------------------------------------------------------ #
#  NAVEGACIÓN EN LA BARRA LATERAL
# ------------------------------------------------------------------ #

with st.sidebar:
    st.markdown("## Urgencias Hospitalarias")
    st.markdown("---")

    page = st.radio(
        "Navegación",
        ["Panel Principal", "Registrar Paciente", "Gestión de Camas",
         "Perfil del Paciente", "Personal Médico", "Registro de Acciones"],
        label_visibility="collapsed"
    )

    st.markdown("---")
    summary = service.get_bed_summary()
    st.markdown(f"**Camas UCI**")
    st.markdown(
        f"Libres: **{summary['available']}** &nbsp;&nbsp; Ocupadas: **{summary['occupied']}**",
        unsafe_allow_html=True
    )
    st.markdown(f"**Cola de espera:** {service.queue_size()} paciente(s)")
    st.markdown(f"**Acciones registradas:** {service.undo_stack_size()}")


# ------------------------------------------------------------------ #
#  PÁGINA: PANEL PRINCIPAL
# ------------------------------------------------------------------ #

if page == "Panel Principal":
    st.markdown('<div class="section-title">Panel Principal — Sala de Urgencias</div>',
                unsafe_allow_html=True)
    show_notification()

    # --- Métricas superiores ---
    col1, col2, col3, col4 = st.columns(4)

    summary = service.get_bed_summary()
    with col1:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-number" style="color:#1a3c5e">{summary['total']}</div>
            <div class="metric-label">Camas UCI Totales</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-number" style="color:#16a34a">{summary['available']}</div>
            <div class="metric-label">Camas Disponibles</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-number" style="color:#dc2626">{summary['occupied']}</div>
            <div class="metric-label">Camas Ocupadas</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-number" style="color:#6366f1">{service.queue_size()}</div>
            <div class="metric-label">En Sala de Espera</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Cuadrícula de camas + Cola lado a lado ---
    col_beds, col_queue = st.columns([3, 2])

    with col_beds:
        st.markdown('<div class="section-title">Mapa de Camas UCI</div>', unsafe_allow_html=True)
        beds = service.get_all_beds()
        cols = st.columns(5)
        for idx, (bed_num, patient) in enumerate(beds):
            with cols[idx % 5]:
                if patient is None:
                    st.markdown(
                        f'<div class="bed-free">Cama {bed_num}<br>Libre</div>',
                        unsafe_allow_html=True
                    )
                else:
                    short_name = patient.get_name().split()[0]
                    st.markdown(
                        f'<div class="bed-occupied">Cama {bed_num}<br>{short_name}</div>',
                        unsafe_allow_html=True
                    )

    with col_queue:
        st.markdown('<div class="section-title">Cola de Espera</div>', unsafe_allow_html=True)
        queue_patients = service.get_waiting_queue()
        if not queue_patients:
            st.info("La sala de espera está vacía.")
        else:
            for pos, p in enumerate(queue_patients, start=1):
                badge = triage_badge(p.get_triage_level(), p.get_triage_description())
                st.markdown(f"""
                <div class="queue-item">
                    <div>
                        <b>#{pos} · {p.get_name()}</b><br>
                        <span style="font-size:13px;color:#64748b">Llegó: {p.get_arrival_time()}</span>
                    </div>
                    <div style="text-align:right">{badge}</div>
                </div>""", unsafe_allow_html=True)

            if st.button("Atender siguiente paciente"):
                _, msg = service.attend_next_in_queue()
                set_notification(msg, "success")
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Acciones recientes ---
    st.markdown('<div class="section-title">Últimas Acciones Registradas</div>', unsafe_allow_html=True)
    actions = service.get_undo_stack()
    if not actions:
        st.info("No hay acciones registradas aún.")
    else:
        for action in actions[:6]:
            st.markdown(
                f'<div class="action-item">{action["description"]}</div>',
                unsafe_allow_html=True
            )


# ------------------------------------------------------------------ #
#  PÁGINA: REGISTRAR PACIENTE
# ------------------------------------------------------------------ #

elif page == "Registrar Paciente":
    st.markdown('<div class="section-title">Registrar Nuevo Paciente</div>', unsafe_allow_html=True)
    show_notification()

    with st.form("form_register", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Nombre completo del paciente")
            age  = st.number_input("Edad", min_value=0, max_value=120, step=1)
        with col2:
            triage_options = {
                "Nivel 1 — Reanimación (crítico inmediato)": 1,
                "Nivel 2 — Emergencia (muy urgente)":        2,
                "Nivel 3 — Urgencia (urgente)":              3,
                "Nivel 4 — Menos urgente":                   4,
                "Nivel 5 — No urgente (consulta general)":   5,
            }
            triage_str   = st.selectbox("Nivel de triage", list(triage_options.keys()))
            triage_level = triage_options[triage_str]

        symptoms = st.text_area("Descripción de síntomas", height=100,
                                placeholder="Describa los síntomas principales del paciente...")

        submitted = st.form_submit_button("Registrar Paciente", use_container_width=True)

    if submitted:
        if not name.strip():
            set_notification("Por favor ingrese el nombre del paciente.", "warning")
        elif not symptoms.strip():
            set_notification("Por favor describa los síntomas.", "warning")
        else:
            patient, msg = service.register_patient(name.strip(), int(age), symptoms.strip(), triage_level)
            st.session_state.selected_patient_id = patient.get_id()
            set_notification(msg, "success")
        st.rerun()

    # --- Tabla de referencia de triage ---
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Referencia: Escala de Triage</div>', unsafe_allow_html=True)

    triage_info = [
        ("🔴", "Nivel 1", "Reanimación", "Riesgo vital inmediato. Atención de 0 a 5 minutos."),
        ("🟠", "Nivel 2", "Emergencia",  "Situación de alto riesgo. Atención en menos de 15 min."),
        ("🟡", "Nivel 3", "Urgencia",    "Condición urgente pero estable. Menos de 30 min."),
        ("🟢", "Nivel 4", "Menos Urgente","Puede esperar hasta 60 minutos. Cola general."),
        ("🔵", "Nivel 5", "No Urgente",  "Consulta de baja complejidad. Cola general."),
    ]
    for icon, nivel, nombre, desc in triage_info:
        st.markdown(f"""
        <div class="card {triage_css_class(int(nivel.split()[1]))}">
            {icon} <b>{nivel} — {nombre}</b><br>
            <span style="font-size:14px;color:#475569">{desc}</span>
        </div>""", unsafe_allow_html=True)


# ------------------------------------------------------------------ #
#  PÁGINA: GESTIÓN DE CAMAS
# ------------------------------------------------------------------ #

elif page == "Gestión de Camas":
    st.markdown('<div class="section-title">Gestión de Camas UCI</div>', unsafe_allow_html=True)
    show_notification()

    summary = service.get_bed_summary()
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="metric-box"><div class="metric-number">{summary["total"]}</div>'
                    f'<div class="metric-label">Total</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-box"><div class="metric-number" style="color:#16a34a">'
                    f'{summary["available"]}</div><div class="metric-label">Disponibles</div></div>',
                    unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-box"><div class="metric-number" style="color:#dc2626">'
                    f'{summary["occupied"]}</div><div class="metric-label">Ocupadas</div></div>',
                    unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Vista de Camas</div>', unsafe_allow_html=True)

    beds = service.get_all_beds()
    cols = st.columns(5)
    for idx, (bed_num, patient) in enumerate(beds):
        with cols[idx % 5]:
            if patient is None:
                st.markdown(
                    f'<div class="bed-free"><b>Cama {bed_num}</b><br>Libre</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f'<div class="bed-occupied"><b>Cama {bed_num}</b><br>'
                    f'{patient.get_name()}<br>'
                    f'<span style="font-size:11px">N{patient.get_triage_level()}</span></div>',
                    unsafe_allow_html=True
                )

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Formulario de alta ---
    st.markdown('<div class="section-title">Alta Médica</div>', unsafe_allow_html=True)
    occupied_beds = [(bed_num, p) for bed_num, p in beds if p is not None]

    if not occupied_beds:
        st.info("No hay pacientes en camas UCI en este momento.")
    else:
        options = {f"Cama {b} — {p.get_name()}": b for b, p in occupied_beds}
        selected = st.selectbox("Seleccionar cama para dar de alta", list(options.keys()))
        if st.button("Dar de Alta al Paciente", use_container_width=True):
            bed_num = options[selected]
            ok, msg = service.discharge_patient(bed_num)
            set_notification(msg, "success" if ok else "error")
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Sección de cola ---
    st.markdown('<div class="section-title">Sala de Espera General</div>', unsafe_allow_html=True)
    queue_patients = service.get_waiting_queue()
    if not queue_patients:
        st.info("La sala de espera está vacía.")
    else:
        for pos, p in enumerate(queue_patients, start=1):
            badge = triage_badge(p.get_triage_level(), p.get_triage_description())
            st.markdown(f"""
            <div class="queue-item">
                <div>
                    <b>Turno #{pos} · {p.get_name()}</b> &nbsp; | &nbsp; {p.get_age()} años<br>
                    <span style="font-size:13px;color:#64748b">
                        Síntomas: {p.get_symptoms()[:60]}... &nbsp;|&nbsp; Llegada: {p.get_arrival_time()}
                    </span>
                </div>
                <div style="text-align:right;margin-top:4px">{badge}</div>
            </div>""", unsafe_allow_html=True)

        if st.button("Llamar al siguiente paciente"):
            _, msg = service.attend_next_in_queue()
            set_notification(msg, "success")
            st.rerun()


# ------------------------------------------------------------------ #
#  PÁGINA: PERFIL DEL PACIENTE
# ------------------------------------------------------------------ #

elif page == "Perfil del Paciente":
    st.markdown('<div class="section-title">Perfil del Paciente</div>', unsafe_allow_html=True)
    show_notification()

    all_patients = service.get_all_patients()
    if not all_patients:
        st.info("No hay pacientes registrados. Vaya a 'Registrar Paciente' para comenzar.")
    else:
        patient_options = {f"[ID:{p.get_id()}] {p.get_name()} — {p.get_status()}": p.get_id()
                           for p in all_patients}

        default_idx = 0
        if st.session_state.selected_patient_id:
            keys = list(patient_options.keys())
            for i, k in enumerate(keys):
                if patient_options[k] == st.session_state.selected_patient_id:
                    default_idx = i
                    break

        selected_key = st.selectbox("Seleccionar paciente", list(patient_options.keys()), index=default_idx)
        patient_id   = patient_options[selected_key]
        patient      = service.get_patient(patient_id)
        st.session_state.selected_patient_id = patient_id

        st.markdown("<br>", unsafe_allow_html=True)

        # --- Tarjeta resumen del paciente ---
        badge = triage_badge(patient.get_triage_level(), patient.get_triage_description())
        bed_info = f"Cama UCI #{patient.get_assigned_bed()}" if patient.get_assigned_bed() else "Sin cama asignada"
        status_color = {"En espera": "#ca8a04", "En tratamiento": "#16a34a", "Alta": "#64748b"}.get(
            patient.get_status(), "#64748b")

        st.markdown(f"""
        <div class="card {triage_css_class(patient.get_triage_level())}">
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
                <div>
                    <div style="font-size:22px;font-weight:700;color:#1e3a5f">{patient.get_name()}</div>
                    <div style="color:#64748b;font-size:14px;margin-top:4px">
                        {patient.get_age()} años &nbsp;·&nbsp; ID #{patient.get_id()}
                        &nbsp;·&nbsp; Llegada: {patient.get_arrival_time()}
                    </div>
                </div>
                <div style="text-align:right">
                    {badge}<br>
                    <span style="font-size:13px;color:{status_color};font-weight:600">● {patient.get_status()}</span>
                    <br><span style="font-size:13px;color:#475569">{bed_info}</span>
                </div>
            </div>
            <div style="margin-top:14px;padding:10px;background:#f8fafc;border-radius:8px;font-size:14px;color:#334155">
                <b>Síntomas:</b> {patient.get_symptoms()}
            </div>
        </div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col_vitals, col_hist = st.columns([1, 2])

        # --- Signos vitales ---
        with col_vitals:
            st.markdown('<div class="section-title">Signos Vitales</div>', unsafe_allow_html=True)
            vital_signs = patient.get_vital_signs()
            if vital_signs:
                for sign, value in vital_signs.items():
                    st.markdown(f"""
                    <div style="background:white;border-radius:8px;padding:10px 14px;
                                margin-bottom:6px;box-shadow:0 1px 4px rgba(0,0,0,0.06);">
                        <span style="font-size:12px;color:#64748b;text-transform:uppercase">{sign}</span><br>
                        <span style="font-size:18px;font-weight:700;color:#1e3a5f">{value}</span>
                    </div>""", unsafe_allow_html=True)
            else:
                st.info("Sin signos vitales registrados.")

            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("Registrar Signo Vital"):
                sign_type = st.selectbox("Tipo", ["Presión arterial", "Frecuencia cardíaca",
                                                   "Temperatura", "Saturación O₂", "Frecuencia respiratoria"])
                sign_val  = st.text_input("Valor (ej: 120/80 mmHg, 98.6°F)")
                if st.button("Guardar signo vital"):
                    if sign_val.strip():
                        ok, msg = service.record_vital_sign(patient_id, sign_type, sign_val.strip())
                        set_notification(msg, "success" if ok else "error")
                        st.rerun()
                    else:
                        set_notification("Ingrese un valor.", "warning")
                        st.rerun()

        # --- Historial de intervenciones (lista enlazada) ---
        with col_hist:
            st.markdown('<div class="section-title">Historial de Intervenciones</div>',
                        unsafe_allow_html=True)

            # Visualización de la cadena de procedimientos
            chain = service.get_history_chain(patient_id)
            st.markdown(f"""
            <div style="background:#f0f4ff;border-radius:10px;padding:12px 16px;
                        font-size:14px;color:#3730a3;font-weight:500;margin-bottom:14px;
                        word-break:break-all;">
                {chain}
            </div>""", unsafe_allow_html=True)

            history_nodes = service.get_patient_history(patient_id)
            for node in history_nodes:
                st.markdown(
                    f'<div class="history-step"><b>{node.procedure}</b> &nbsp;'
                    f'<span style="color:#94a3b8;font-size:12px">{node.timestamp}</span><br>'
                    f'<span style="font-size:13px">{node.description}</span></div>',
                    unsafe_allow_html=True
                )

            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("Añadir Procedimiento"):
                proc_options = ["Examen de Sangre", "Rayos X", "Electrocardiograma",
                                "Ecografía", "TAC / Tomografía", "Interconsulta", "Diagnóstico", "Otro"]
                proc_name = st.selectbox("Procedimiento", proc_options)
                proc_desc = st.text_input("Descripción o resultado")
                if st.button("Añadir al historial"):
                    ok, msg = service.add_procedure_to_history(patient_id, proc_name, proc_desc.strip())
                    set_notification(msg, "success" if ok else "error")
                    st.rerun()


# ------------------------------------------------------------------ #
#  PÁGINA: PERSONAL MÉDICO
# ------------------------------------------------------------------ #

elif page == "Personal Médico":
    st.markdown('<div class="section-title">Directorio de Personal Médico</div>', unsafe_allow_html=True)
    show_notification()

    staff = service.get_all_staff()

    # --- Tarjetas de personal por turno ---
    for shift in ["Mañana", "Tarde", "Noche"]:
        shift_staff = [d for d in staff if d.get_shift() == shift]
        if shift_staff:
            shift_icons = {"Mañana": "", "Tarde": "", "Noche": ""}
            st.markdown(f"#### Turno de {shift}", unsafe_allow_html=True)
            cols = st.columns(min(len(shift_staff), 3))
            for idx, doc in enumerate(shift_staff):
                with cols[idx % 3]:
                    avail_color = "#16a34a" if doc.is_available() else "#dc2626"
                    avail_text  = "Disponible" if doc.is_available() else "Ocupado"
                    st.markdown(f"""
                    <div class="card">
                        <div style="font-size:16px;font-weight:700;color:#1e3a5f">Dr(a). {doc.get_name()}</div>
                        <div style="font-size:13px;color:#475569;margin-top:4px">{doc.get_specialty()}</div>
                        <div style="margin-top:8px">
                            <span style="color:{avail_color};font-weight:600;font-size:13px">
                                ● {avail_text}
                            </span>
                        </div>
                    </div>""", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

    # --- Gestión de personal ---
    st.markdown('<div class="section-title">Gestión de Personal</div>', unsafe_allow_html=True)
    tab1, tab2, tab3 = st.tabs(["Agregar", "Cambiar Estado", "Eliminar"])

    with tab1:
        with st.form("form_add_doctor", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                d_name = st.text_input("Nombre del doctor")
            with c2:
                d_spec = st.selectbox("Especialidad", [
                    "Medicina de Urgencias", "Cirugía General", "Medicina Interna",
                    "Pediatría", "Cardiología", "Traumatología", "Enfermería UCI", "Otro"
                ])
            with c3:
                d_shift = st.selectbox("Turno", ["Mañana", "Tarde", "Noche"])
            if st.form_submit_button("Agregar al directorio"):
                if d_name.strip():
                    ok, msg = service.add_doctor(d_name.strip(), d_spec, d_shift)
                    set_notification(msg, "success")
                    st.rerun()
                else:
                    set_notification("Ingrese el nombre del doctor.", "warning")
                    st.rerun()

    with tab2:
        if staff:
            staff_names = [d.get_name() for d in staff]
            sel_name = st.selectbox("Seleccionar doctor", staff_names, key="toggle_sel")
            if st.button("Cambiar disponibilidad"):
                ok, msg = service.toggle_doctor_availability(sel_name)
                set_notification(msg, "success" if ok else "error")
                st.rerun()
        else:
            st.info("No hay personal en el directorio.")

    with tab3:
        if staff:
            staff_names = [d.get_name() for d in staff]
            del_name = st.selectbox("Seleccionar doctor a eliminar", staff_names, key="del_sel")
            if st.button("Eliminar del directorio", type="primary"):
                ok, msg = service.remove_doctor(del_name)
                set_notification(msg, "success" if ok else "error")
                st.rerun()
        else:
            st.info("No hay personal en el directorio.")


# ------------------------------------------------------------------ #
#  PÁGINA: REGISTRO DE ACCIONES (PILA DE DESHACER)
# ------------------------------------------------------------------ #

elif page == "Registro de Acciones":
    st.markdown('<div class="section-title">Registro de Acciones y Sistema de Deshacer</div>',
                unsafe_allow_html=True)
    show_notification()

    col_info, col_btn = st.columns([3, 1])
    with col_info:
        st.markdown(f"""
        <div class="card">
            <b>¿Cómo funciona el sistema de Deshacer?</b><br>
            <span style="font-size:14px;color:#475569">
            Cada acción médica importante (registrar signos vitales, dar de alta a un paciente,
            añadir procedimientos) se guarda en una <b>Pila (Stack)</b>. Si se comete un error,
            puede deshacer la última acción con el botón correspondiente.
            La pila tiene <b>{service.undo_stack_size()}</b> acción(es) registradas.
            </span>
        </div>""", unsafe_allow_html=True)

    with col_btn:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Deshacer última acción", use_container_width=True, type="primary"):
            ok, msg = service.undo_last_action()
            set_notification(msg, "success" if ok else "warning")
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">Historial de Acciones (más reciente primero)</div>',
                unsafe_allow_html=True)

    actions = service.get_undo_stack()
    if not actions:
        st.info("No hay acciones registradas en la pila.")
    else:
        for i, action in enumerate(actions):
            type_labels = {
                "vital_sign": ("Signo vital", "#dbeafe", "#1e40af"),
                "discharge":  ("Alta médica",  "#fee2e2", "#991b1b"),
                "procedure":  ("Procedimiento","#f0fdf4", "#166534"),
                "bed_assign": ("Asignación",   "#fef9c3", "#713f12"),
            }
            icon_label, bg, fg = type_labels.get(
                action.get("type", ""), ("Acción", "#f8fafc", "#334155"))
            label = icon_label
            tag = "← Última" if i == 0 else f"#{i+1}"
            st.markdown(f"""
            <div style="background:{bg};border-radius:10px;padding:14px 18px;
                        margin-bottom:10px;border-left:4px solid {fg};">
                <div style="display:flex;justify-content:space-between;align-items:center">
                    <span style="font-size:15px;font-weight:600;color:{fg}">
                        {action.get('description', 'Sin descripción')}
                    </span>
                    <span style="font-size:12px;background:white;color:{fg};
                                 border-radius:12px;padding:2px 10px;font-weight:600">
                        {tag}
                    </span>
                </div>
                <div style="font-size:12px;color:#64748b;margin-top:4px">
                    Tipo: {label}
                </div>
            </div>""", unsafe_allow_html=True)
