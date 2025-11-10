from entities.solicitud import Solicitud

class SolicitudRepository:
    def __init__(self):
        self._solicitudes = {}  
        self._next_id = 1


    def next_id(self):
        current_id = self._next_id
        self._next_id += 1
        
        return current_id


    def listar_solicitudes(self):
        for solicitud in self._solicitudes.values():
            print(solicitud.id_emisor)
        
        return list(self._solicitudes.values())
        


    def obtener(self, id_):
        return self._solicitudes.get(int(id_))


    def obtener_solicitudes_por_ID_enviados(self, id):


        solicitudes_enviadas = []
        for solicitud in self._solicitudes:
            if solicitud.id_emisor == id:
                solicitudes_enviadas.push(solicitud)
                
        return solicitudes_enviadas

    def obtener_solicitudes_por_ID_recibidos(self, id):

        solicitudes_enviadas = []
        for solicitud in self._solicitudes:
            if solicitud.id_receptor == id:
                solicitudes_enviadas.push(solicitud)
                
        return solicitudes_enviadas

    def obtener_ID_receptor(self, id):

        for solicitud in self._solicitudes:
            if solicitud.id_receptor == id:
                return True
                
        return solicitudes_enviadas

    #emisor    
    def obtener_solicitudes_pendientes_enviadas(self, id):
        solicitudes_pendientes = []
        print(solicitudes_pendientes)
        for id_solicitud in self._solicitudes:
            solicitud = self._solicitudes[id_solicitud]
            if solicitud.id_emisor == id:
                print("entro")
                if solicitud.estado == "Pendiente":
                    solicitudes_pendientes.append(solicitud)
                    print("entro a los estados")

        return solicitudes_pendientes

    #receptor
    def obtener_solicitudes_pendientes_recibidas(self, id):
        solicitudes_pendientes = {}
        for id_solicitud in self._solicitudes:
            solicitud = self._solicitudes[id_solicitud]
            if solicitud.id_emisor == id:
                if solicitud.estado == "Pendiente":
                    solicitudes_pendientes.append(solicitud)

        return solicitudes_pendientes

    #receptor    
    def obtener_solicitudes_aceptadas(self, id):
        solicitudes_aceptadas = {}
        for id_solicitud in self._solicitudes:
            solicitud = self._solicitudes[id_solicitud]
            if solicitud.id_receptor == id or solicitud.id_emisor == id:
                if solicitud.estado == "Aceptado":
                    solicitudes_pendientes.append(solicitud)

        return solicitudes_aceptadas

    #emisor    
    def obtener_solicitudes_enviadas_rechazadas(self, id):
        solicitudes_rechazadas = []
        for id_solicitud in self._solicitudes:
            solicitud = self._solicitudes[id_solicitud]
            if solicitud.id_emisor == id:
                if solicitud.estado == "Rechazado":
                    solicitudes_rechazadas.append(solicitud)


        return solicitudes_rechazadas
    
    def actualizar(self, solicitud):
        # Actualizar el usuario en el diccionario
        self._solicitudes[solicitud.id] = solicitud
        return solicitud


    def guardar(self, solicitud):
        # Guardar el usuario en el diccionario
        self._solicitudes[solicitud.id] = solicitud
        return solicitud

    def modificarEstado(self, estado,solicitud):
        self._solicitudes[solicitud.id].estado = estado
        return solicitud

