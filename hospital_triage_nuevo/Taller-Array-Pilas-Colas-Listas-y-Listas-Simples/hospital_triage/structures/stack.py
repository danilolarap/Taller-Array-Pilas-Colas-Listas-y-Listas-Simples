# structures/stack.py
# Pila LIFO para el sistema de deshacer - permite al personal médico revertir la última acción

class ActionStack:
    """
    Pila LIFO para rastrear acciones médicas.
    Cada acción apilada puede deshacerse (extraerse) en orden inverso.
    Cada acción se almacena como un dict con: tipo, descripción, datos (para revertir).
    """

    def __init__(self):
        self.__actions = []

    def push(self, action: dict):
        """
        Inserta una acción en la cima de la pila.
        Formato esperado:
        {
            "type": "vital_sign" | "discharge" | "bed_assign" | "procedure",
            "description": "descripción legible en español",
            "data": { ... }   # lo necesario para deshacer la acción
        }
        """
        self.__actions.append(action)

    def pop(self):
        """Extrae y retorna la última acción (para deshacerla)"""
        if self.is_empty():
            return None
        return self.__actions.pop()

    def peek(self):
        """Consulta la última acción sin extraerla"""
        if self.is_empty():
            return None
        return self.__actions[-1]

    def is_empty(self):
        return len(self.__actions) == 0

    def size(self):
        return len(self.__actions)

    def get_all(self):
        """Retorna las acciones de más reciente a más antigua para visualización"""
        return list(reversed(self.__actions))

    def __str__(self):
        if self.is_empty():
            return "Sin acciones registradas"
        return f"{self.size()} acción(es). Última: {self.__actions[-1].get('description', 'N/A')}"
