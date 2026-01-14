class PreparadorPlatillo:
    def __init__(self, id=None, preparador_id=None, platillo_id=None):
        self.id = id
        self.preparador_id = preparador_id
        self.platillo_id = platillo_id

    def to_json(self):
        return {
            "id": self.id,
            "preparador_id": self.preparador_id,
            "platillo_id": self.platillo_id
        }
