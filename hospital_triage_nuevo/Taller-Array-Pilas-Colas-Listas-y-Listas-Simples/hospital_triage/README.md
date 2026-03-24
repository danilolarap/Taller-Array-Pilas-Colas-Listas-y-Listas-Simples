# 🏥 Sistema de Triage y Flujo de Sala de Urgencias

Proyecto de Estructuras de Datos — 4to Semestre · Universidad Cooperativa de Colombia  
Docente: Jhonatan Andres Mideros Narvaez

---

## 📁 Estructura del proyecto

```
hospital_triage/
│
├── models/
│   ├── patient.py         # Clase Paciente
│   ├── doctor.py          # Clase Médico
│   └── node.py            # Nodo para lista enlazada
│
├── structures/
│   ├── bed_array.py       # Array de camas UCI (Array)
│   ├── queue.py           # Sala de espera (Cola FIFO)
│   ├── stack.py           # Sistema deshacer (Pila LIFO)
│   └── linked_list.py     # Historial del paciente (Lista enlazada simple)
│
├── services/
│   └── hospital_service.py  # Lógica central del sistema
│
├── app.py                 # Interfaz Streamlit
├── requirements.txt
└── README.md
```

---

## ▶️ Cómo ejecutar

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Ejecutar la aplicación
streamlit run app.py
```

---

## 🧱 Estructuras de datos implementadas

| Estructura         | Clase                | Uso en el sistema                          |
|--------------------|----------------------|--------------------------------------------|
| Array              | `BedArray`           | 15 camas UCI con acceso por índice         |
| Cola (Queue)       | `WaitingQueue`       | Sala de espera general (niveles 4 y 5)     |
| Pila (Stack)       | `ActionStack`        | Sistema de deshacer acciones médicas       |
| Lista nativa       | `list` de Python     | Directorio de personal médico de turno     |
| Lista enlazada     | `InterventionHistory`| Historial de procedimientos del paciente   |
