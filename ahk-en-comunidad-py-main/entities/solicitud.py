class Solicitud:
    
    def __init__(self, id_solicitud: int, id_emisor: int, nombre_emisor: str, id_receptor: int, 
                 nombre_receptor: str, estado: str  = "Pendiente"):
        self.id = id_solicitud
        self.id_emisor = id_emisor
        self.id_receptor = id_receptor
        self.nombre_emisor = nombre_emisor
        self.nombre_receptor = nombre_receptor
        self.estado = estado

