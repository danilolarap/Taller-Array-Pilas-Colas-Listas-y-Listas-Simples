# structures/bed_array.py
# Array de tamaño fijo que representa las 15 camas UCI
# Acceso por índice; cada posición contiene un Paciente o None

class BedArray:
    """
    Array fijo de camas UCI. El tamaño se define al crear la instancia y no puede cambiar.
    None = cama libre. Objeto Patient = cama ocupada.
    El acceso directo por índice permite búsqueda en O(1).
    """

    def __init__(self, total_beds: int = 15):
        self.__total = total_beds
        self.__beds = [None] * self.__total   # array de tamaño fijo

    def assign_bed(self, patient):
        """
        Busca la primera cama libre y asigna el paciente a ella.
        Retorna el número de cama (indexado desde 1) o -1 si no hay camas disponibles.
        """
        for i in range(self.__total):
            if self.__beds[i] is None:
                self.__beds[i] = patient
                return i + 1   # número legible para el usuario (1 a 15)
        return -1

    def release_bed(self, bed_number: int):
        """Libera una cama cuando el paciente recibe el alta"""
        index = bed_number - 1
        if 0 <= index < self.__total:
            self.__beds[index] = None
            return True
        return False

    def get_patient_in_bed(self, bed_number: int):
        """Acceso directo por índice - O(1)"""
        index = bed_number - 1
        if 0 <= index < self.__total:
            return self.__beds[index]
        return None

    def get_all_beds(self):
        """Retorna el array completo como lista de tuplas (número_cama, paciente_o_None)"""
        return [(i + 1, self.__beds[i]) for i in range(self.__total)]

    def available_count(self):
        return sum(1 for bed in self.__beds if bed is None)

    def occupied_count(self):
        return sum(1 for bed in self.__beds if bed is not None)

    def total_beds(self):
        return self.__total

    def __str__(self):
        return f"UCI: {self.occupied_count()}/{self.__total} camas ocupadas"
