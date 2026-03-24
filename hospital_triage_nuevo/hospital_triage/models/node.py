# models/node.py
# Clase Nodo utilizada por la lista enlazada simple (historial de intervenciones del paciente)

from datetime import datetime


class Node:
    """
    Cada nodo almacena un procedimiento médico y apunta al siguiente.
    Ejemplo de cadena: Triage -> Análisis de Sangre -> Rayos X -> Diagnóstico
    """

    def __init__(self, procedure: str, description: str = ""):
        self.procedure = procedure
        self.description = description
        self.timestamp = datetime.now().strftime("%H:%M:%S")
        self.next = None   # referencia al siguiente nodo en la lista

    def __str__(self):
        return f"[{self.timestamp}] {self.procedure}: {self.description}"
