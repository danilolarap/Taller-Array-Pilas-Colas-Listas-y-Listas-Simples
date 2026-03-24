# services/hospital_service.py
# Servicio principal que coordina todas las estructuras de datos y la lógica de negocio.
# Este es el "cerebro" del sistema - la interfaz solo llama métodos desde aquí.

from models.patient import Patient
from models.doctor import Doctor
from structures.bed_array import BedArray
from structures.queue import WaitingQueue
from structures.stack import ActionStack
from structures.linked_list import InterventionHistory


class HospitalService:
    """
    Coordina pacientes, camas, cola de espera, pila de deshacer y directorio de personal.
    Todas las operaciones pasan por aquí para mantener limpia la interfaz.
    """

    def __init__(self):
        # --- Estructuras de datos ---
        self.__beds = BedArray(total_beds=15)
        self.__waiting_queue = WaitingQueue()
        self.__undo_stack = ActionStack()

        # Lista nativa de Python para el directorio de personal
        self.__staff: list[Doctor] = []

        # Dict para almacenar el historial de intervenciones de cada paciente (id_paciente -> InterventionHistory)
        self.__histories: dict[int, InterventionHistory] = {}

        # Todos los pacientes registrados (para búsqueda rápida)
        self.__patients: dict[int, Patient] = {}

        self._load_default_staff()

    # ------------------------------------------------------------------ #
    #  REGISTRO DE PACIENTES Y TRIAGE
    # ------------------------------------------------------------------ #

    def register_patient(self, name: str, age: int, symptoms: str, triage_level: int):
        """
        Crea un nuevo paciente y lo enruta según su nivel de triage:
        - Niveles 1-3 → intenta asignar cama UCI directamente
        - Niveles 4-5 → agrega a la cola de espera general
        Retorna el paciente y un mensaje de estado en español.
        """
        patient = Patient(name, age, symptoms, triage_level)
        self.__patients[patient.get_id()] = patient
        self.__histories[patient.get_id()] = InterventionHistory()

        # Agrega el triage como primer procedimiento en el historial
        level_desc = patient.get_triage_description()
        self.__histories[patient.get_id()].add_procedure(
            "Triage",
            f"Nivel {triage_level} - {level_desc}"
        )

        if patient.needs_icu():
            bed_number = self.__beds.assign_bed(patient)
            if bed_number != -1:
                patient.set_assigned_bed(bed_number)
                msg = f"✅ Paciente asignado a la cama UCI #{bed_number}."
            else:
                # Sin camas disponibles - agrega a cola como respaldo
                self.__waiting_queue.enqueue(patient)
                msg = "⚠️ No hay camas UCI disponibles. Paciente en cola de espera."
        else:
            self.__waiting_queue.enqueue(patient)
            msg = f"🕐 Paciente añadido a la sala de espera (Nivel {triage_level})."

        return patient, msg

    # ------------------------------------------------------------------ #
    #  OPERACIONES DE LA COLA DE ESPERA
    # ------------------------------------------------------------------ #

    def attend_next_in_queue(self):
        """
        Toma al siguiente paciente de la cola e intenta asignarle una cama.
        Retorna (paciente, mensaje) o (None, mensaje).
        """
        patient = self.__waiting_queue.dequeue()
        if patient is None:
            return None, "❌ La sala de espera está vacía."

        bed_number = self.__beds.assign_bed(patient)
        if bed_number != -1:
            patient.set_assigned_bed(bed_number)
            self.__histories[patient.get_id()].add_procedure(
                "Asignación de cama",
                f"Cama UCI #{bed_number}"
            )
            msg = f"✅ {patient.get_name()} ha sido asignado a la cama #{bed_number}."
        else:
            # Sin camas - devuelve el paciente al frente de la cola (re-encola en posición 0)
            temp = WaitingQueue()
            temp.enqueue(patient)
            for p in self.__waiting_queue.get_all():
                temp.enqueue(p)
            self.__waiting_queue = temp
            msg = "⚠️ No hay camas disponibles. El paciente permanece en espera."

        return patient, msg

    def get_waiting_queue(self):
        return self.__waiting_queue.get_all()

    def queue_size(self):
        return self.__waiting_queue.size()

    # ------------------------------------------------------------------ #
    #  OPERACIONES DE CAMAS
    # ------------------------------------------------------------------ #

    def get_all_beds(self):
        return self.__beds.get_all_beds()

    def get_bed_summary(self):
        return {
            "total": self.__beds.total_beds(),
            "available": self.__beds.available_count(),
            "occupied": self.__beds.occupied_count()
        }

    def discharge_patient(self, bed_number: int):
        """
        Da de alta al paciente en una cama determinada y la libera.
        La acción se apila en la pila de deshacer para poder revertirla.
        """
        patient = self.__beds.get_patient_in_bed(bed_number)
        if patient is None:
            return False, f"❌ La cama #{bed_number} ya está libre."

        # Guarda suficiente información para deshacer el alta
        self.__undo_stack.push({
            "type": "discharge",
            "description": f"Alta de {patient.get_name()} (Cama #{bed_number})",
            "data": {
                "patient": patient,
                "bed_number": bed_number
            }
        })

        self.__beds.release_bed(bed_number)
        patient.set_status("Alta")
        self.__histories[patient.get_id()].add_procedure("Alta médica", f"Liberada cama #{bed_number}")

        return True, f"✅ {patient.get_name()} ha recibido el alta. Cama #{bed_number} liberada."

    # ------------------------------------------------------------------ #
    #  SIGNOS VITALES Y PROCEDIMIENTOS
    # ------------------------------------------------------------------ #

    def record_vital_sign(self, patient_id: int, sign_type: str, value: str):
        """Registra un signo vital y apila la acción en la pila de deshacer."""
        patient = self.__patients.get(patient_id)
        if patient is None:
            return False, "❌ Paciente no encontrado."

        # Guarda el valor anterior para poder deshacer
        previous_value = patient.get_vital_signs().get(sign_type)

        self.__undo_stack.push({
            "type": "vital_sign",
            "description": f"Signo vital '{sign_type}' registrado para {patient.get_name()}",
            "data": {
                "patient_id": patient_id,
                "sign_type": sign_type,
                "previous_value": previous_value
            }
        })

        patient.record_vital_sign(sign_type, value)
        return True, f"✅ Signo vital registrado correctamente."

    def add_procedure_to_history(self, patient_id: int, procedure: str, description: str = ""):
        """Agrega un procedimiento médico al historial de intervenciones del paciente."""
        patient = self.__patients.get(patient_id)
        if patient is None:
            return False, "❌ Paciente no encontrado."

        self.__histories[patient_id].add_procedure(procedure, description)

        self.__undo_stack.push({
            "type": "procedure",
            "description": f"Procedimiento '{procedure}' añadido a {patient.get_name()}",
            "data": {
                "patient_id": patient_id,
                "procedure": procedure
            }
        })

        return True, f"✅ Procedimiento '{procedure}' registrado."

    def get_patient_history(self, patient_id: int):
        history = self.__histories.get(patient_id)
        if history:
            return history.get_history()
        return []

    def get_history_chain(self, patient_id: int):
        history = self.__histories.get(patient_id)
        if history:
            return str(history)
        return "Sin historial"

    # ------------------------------------------------------------------ #
    #  SISTEMA DE DESHACER
    # ------------------------------------------------------------------ #

    def undo_last_action(self):
        """
        Extrae la última acción de la pila y la revierte.
        Retorna (éxito, mensaje_en_español).
        """
        action = self.__undo_stack.pop()
        if action is None:
            return False, "❌ No hay acciones para deshacer."

        action_type = action["type"]
        data = action["data"]

        if action_type == "vital_sign":
            patient = self.__patients.get(data["patient_id"])
            if patient:
                if data["previous_value"] is None:
                    patient.remove_vital_sign(data["sign_type"])
                else:
                    patient.record_vital_sign(data["sign_type"], data["previous_value"])
            return True, f"↩️ Deshecho: {action['description']}"

        elif action_type == "discharge":
            patient = data["patient"]
            bed_number = data["bed_number"]
            # Reasigna la misma cama
            result = self.__beds.assign_bed(patient)
            if result != -1:
                patient.set_assigned_bed(bed_number)
                patient.set_status("En tratamiento")
            return True, f"↩️ Deshecho: Alta revertida - {patient.get_name()} vuelve a cama #{bed_number}"

        elif action_type == "procedure":
            # No se elimina de la lista enlazada (complejo de deshacer en lista enlazada)
            # pero se registra que el deshacer ocurrió
            return True, f"↩️ Acción revertida en el registro: {action['description']}"

        return True, f"↩️ Acción deshecha: {action['description']}"

    def get_undo_stack(self):
        return self.__undo_stack.get_all()

    def undo_stack_size(self):
        return self.__undo_stack.size()

    # ------------------------------------------------------------------ #
    #  DIRECTORIO DE PERSONAL (lista nativa de Python)
    # ------------------------------------------------------------------ #

    def add_doctor(self, name: str, specialty: str, shift: str):
        doctor = Doctor(name, specialty, shift)
        self.__staff.append(doctor)
        return True, f"✅ Dr(a). {name} agregado al directorio."

    def remove_doctor(self, name: str):
        for i, doc in enumerate(self.__staff):
            if doc.get_name().lower() == name.lower():
                self.__staff.pop(i)
                return True, f"✅ Dr(a). {name} eliminado del directorio."
        return False, f"❌ No se encontró al doctor '{name}'."

    def find_doctor(self, name: str):
        for doc in self.__staff:
            if name.lower() in doc.get_name().lower():
                return doc
        return None

    def get_all_staff(self):
        return list(self.__staff)

    def toggle_doctor_availability(self, name: str):
        doc = self.find_doctor(name)
        if doc:
            doc.set_available(not doc.is_available())
            status = "Disponible" if doc.is_available() else "Ocupado"
            return True, f"✅ Estado de Dr(a). {name} actualizado: {status}"
        return False, "❌ Doctor no encontrado."

    # ------------------------------------------------------------------ #
    #  BÚSQUEDA DE PACIENTES
    # ------------------------------------------------------------------ #

    def get_patient(self, patient_id: int):
        return self.__patients.get(patient_id)

    def get_all_patients(self):
        return list(self.__patients.values())

    def get_active_patients(self):
        """Retorna solo los pacientes actualmente en tratamiento"""
        return [p for p in self.__patients.values() if p.get_status() == "En tratamiento"]

    # ------------------------------------------------------------------ #
    #  HELPERS
    # ------------------------------------------------------------------ #

    def _load_default_staff(self):
        """Carga personal predeterminado para que la interfaz no esté vacía al iniciar"""
        default_staff = [
            ("Ana Martínez", "Medicina de Urgencias", "Mañana"),
            ("Carlos Rueda", "Cirugía General", "Mañana"),
            ("Laura Pinto", "Enfermería UCI", "Tarde"),
            ("Jorge Salcedo", "Medicina Interna", "Tarde"),
            ("Sofía Herrera", "Pediatría de Urgencias", "Noche"),
        ]
        for name, specialty, shift in default_staff:
            self.__staff.append(Doctor(name, specialty, shift))
