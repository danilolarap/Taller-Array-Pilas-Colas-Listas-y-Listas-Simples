# models/patient.py
# Clase Paciente - representa a un paciente que llega a urgencias

from datetime import datetime


class Patient:
    """
    Almacena toda la información de un paciente en el sistema.
    Los niveles de triage siguen el estándar colombiano (1 = más crítico, 5 = menos urgente).
    """

    TRIAGE_LEVELS = {
        1: "Reanimación",
        2: "Emergencia",
        3: "Urgencia",
        4: "Menos Urgente",
        5: "No Urgente"
    }

    TRIAGE_COLORS = {
        1: "🔴",
        2: "🟠",
        3: "🟡",
        4: "🟢",
        5: "🔵"
    }

    _id_counter = 1

    def __init__(self, name: str, age: int, symptoms: str, triage_level: int):
        self.__id = Patient._id_counter
        Patient._id_counter += 1

        self.__name = name
        self.__age = age
        self.__symptoms = symptoms

        if triage_level not in range(1, 6):
            raise ValueError("El nivel de triage debe estar entre 1 y 5")
        self.__triage_level = triage_level

        self.__arrival_time = datetime.now().strftime("%H:%M:%S")
        self.__assigned_bed = None
        self.__vital_signs = {}
        self.__status = "En espera"

    # --- Getters ---

    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_symptoms(self):
        return self.__symptoms

    def get_triage_level(self):
        return self.__triage_level

    def get_triage_description(self):
        return self.TRIAGE_LEVELS[self.__triage_level]

    def get_triage_color(self):
        return self.TRIAGE_COLORS[self.__triage_level]

    def get_arrival_time(self):
        return self.__arrival_time

    def get_assigned_bed(self):
        return self.__assigned_bed

    def get_vital_signs(self):
        return self.__vital_signs

    def get_status(self):
        return self.__status

    # --- Setters ---

    def set_assigned_bed(self, bed_number: int):
        self.__assigned_bed = bed_number
        self.__status = "En tratamiento"

    def set_status(self, status: str):
        self.__status = status

    def record_vital_sign(self, sign_type: str, value: str):
        self.__vital_signs[sign_type] = value

    def remove_vital_sign(self, sign_type: str):
        if sign_type in self.__vital_signs:
            del self.__vital_signs[sign_type]

    def needs_icu(self):
        """Los pacientes con nivel de triage 1, 2 o 3 necesitan cama UCI"""
        return self.__triage_level <= 3

    def __str__(self):
        return f"[ID:{self.__id}] {self.__name} - Nivel {self.__triage_level} ({self.get_triage_description()})"
