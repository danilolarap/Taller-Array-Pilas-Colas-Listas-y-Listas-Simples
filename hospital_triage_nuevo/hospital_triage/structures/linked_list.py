# structures/linked_list.py
# Lista Enlazada Simple para almacenar el historial de intervenciones del paciente durante su visita

from models.node import Node


class InterventionHistory:
    """
    Lista enlazada simple donde cada nodo es un procedimiento médico.
    Se construye paso a paso a medida que el paciente avanza por urgencias.
    Ejemplo: Triage → Análisis de Sangre → Rayos X → Diagnóstico
    """

    def __init__(self):
        self.__head = None
        self.__size = 0

    def add_procedure(self, procedure: str, description: str = ""):
        """Agrega un nuevo nodo de procedimiento al final de la lista"""
        new_node = Node(procedure, description)

        if self.__head is None:
            self.__head = new_node
        else:
            current = self.__head
            while current.next is not None:
                current = current.next
            current.next = new_node

        self.__size += 1

    def get_history(self):
        """Retorna una lista de objetos nodo para renderizado en la interfaz"""
        nodes = []
        current = self.__head
        while current is not None:
            nodes.append(current)
            current = current.next
        return nodes

    def get_last_procedure(self):
        """Retorna el último nodo en la lista"""
        if self.__head is None:
            return None
        current = self.__head
        while current.next is not None:
            current = current.next
        return current

    def is_empty(self):
        return self.__head is None

    def size(self):
        return self.__size

    def __str__(self):
        if self.is_empty():
            return "Sin procedimientos"
        steps = []
        current = self.__head
        while current is not None:
            steps.append(current.procedure)
            current = current.next
        return " → ".join(steps)
