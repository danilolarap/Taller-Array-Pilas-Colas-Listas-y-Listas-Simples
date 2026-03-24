# structures/queue.py
# Cola FIFO para la sala de espera general (niveles de triage 4 y 5)

class WaitingQueue:
    """
    Cola estándar FIFO. El primer paciente en llegar es el primero en ser atendido.
    Solo se usa para pacientes de nivel 4 y 5 (casos menos urgentes).
    """

    def __init__(self):
        self.__elements = []

    def enqueue(self, patient):
        """Agrega un paciente al final de la cola"""
        self.__elements.append(patient)

    def dequeue(self):
        """Extrae y retorna al primer paciente en la fila"""
        if self.is_empty():
            return None
        return self.__elements.pop(0)

    def peek(self):
        """Consulta quién es el siguiente sin extraerlo"""
        if self.is_empty():
            return None
        return self.__elements[0]

    def is_empty(self):
        return len(self.__elements) == 0

    def size(self):
        return len(self.__elements)

    def get_all(self):
        """Retorna una copia de la lista de la cola (segura para renderizado en la interfaz)"""
        return list(self.__elements)

    def __str__(self):
        if self.is_empty():
            return "Cola vacía"
        return " → ".join([p.get_name() for p in self.__elements])
