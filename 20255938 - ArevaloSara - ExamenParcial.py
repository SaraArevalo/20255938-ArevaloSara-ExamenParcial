from abc import ABC, abstractmethod

# Requerimientos del Negocio

class RegistroAtencion(ABC):

    CODIGO_USUARIO = "EMP_01"
    CODIGO_AUXILIAR = "AUX_01"
    ESTADO_CUENTA = "ACTIVA"
    
    def __init__(self, registro_id: str, carnet_alumno: str, bibliotecario_encargado):
        self.registro_id = registro_id
        self.carnet_alumno = carnet_alumno
        self.recursos_utilizados = []
        self.bibliotecario_encargado = BibliotecarioEncargado(bibliotecario_encargado.nombre_empleado, bibliotecario_encargado._codigo_usuario)

    @property
    def agregar_recurso_utilizado(self, recurso):
        self.recursos_utilizados.append(recurso)
        return tuple(self.recursos_utilizados)
    
    def agregar_recurso_utilizado(self, recurso):
        self.recursos_utilizados.append(recurso)

        if len(self.recursos_utilizados) > 4:
            raise ValueError("Límite de recursos por atención alcanzado.")

    @property
    @abstractmethod
    def calcular_multa(self):
        pass

    def promedio_multas(self, promedio_multas):
        promedio_multas = sum(self.calcular_multa)/len(self.calcular_multa)

    def restriccion_examenes_parciales(self, CODIGO_AUXILIAR, lista_de_espera):
        ESTADO_CUENTA = "ACTIVA"
        if self.promedio_multas > 15:
            ESTADO_CUENTA = "SUSPENDIDA"
        if CODIGO_AUXILIAR and lista_de_espera:
            ESTADO_CUENTA = "SUSPENDIDA"
        return ESTADO_CUENTA
          
class BibliotecarioEncargado:
    def __init__(self, nombre_empleado, codigo_usuario):
        self.nombre_empleado = nombre_empleado
        self._codigo_usuario = codigo_usuario

class RecursosBiblioteca:

    dias_retraso = 0
    horas_exceso = 0

    def __init__(self, recurso_id: str, nombre_recurso: str):
        self.recurso_id = recurso_id
        self.nombre_recurso = nombre_recurso

class PrestamoLibro(RecursosBiblioteca):
    def __init__(self, recurso_id, nombre_recurso, fecha_prestamo, fecha_devolucion):
        super().__init__(recurso_id, nombre_recurso)
        self.libro_id = recurso_id
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion
    
    def calcular_multa(self, fecha_actual):
        if fecha_actual > self.fecha_devolucion:
            dias_retraso = (fecha_actual - self.fecha_devolucion)
            multa = dias_retraso * 2.50
            return multa
        return

class UsoSalaEstudio(RecursosBiblioteca):
    def __init__(self, recurso_id, nombre_recurso, hora_inicio, hora_fin):
        super().__init__(recurso_id, nombre_recurso)
        self.sala_id = recurso_id
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin
        self.lista_de_espera = []

    def agregar_lista_espera(self, alumno):
        self.lista_de_espera.append(alumno)

    def calcular_multa(self, horas_exceso):
        if horas_exceso > 0:
            multa = horas_exceso * len(self.lista_de_espera)
            return multa
        return

