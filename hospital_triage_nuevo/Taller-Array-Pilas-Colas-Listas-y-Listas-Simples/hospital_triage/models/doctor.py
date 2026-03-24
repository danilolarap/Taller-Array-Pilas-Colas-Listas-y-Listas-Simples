# models/doctor.py
# Clase Médico - representa al personal médico de turno

class Doctor:
    """
    Representa a un médico o enfermero de turno.
    El directorio de personal se gestiona usando una lista nativa de Python.
    """

    def __init__(self, name: str, specialty: str, shift: str):
        self.__name = name
        self.__specialty = specialty
        self.__shift = shift       # "Mañana", "Tarde", "Noche"
        self.__available = True

    def get_name(self):
        return self.__name

    def get_specialty(self):
        return self.__specialty

    def get_shift(self):
        return self.__shift

    def is_available(self):
        return self.__available

    def set_available(self, value: bool):
        self.__available = value

    def __str__(self):
        status = "Disponible" if self.__available else "Ocupado"
        return f"Dr(a). {self.__name} | {self.__specialty} | Turno: {self.__shift} | {status}"
