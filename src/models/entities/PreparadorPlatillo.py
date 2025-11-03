
class PreparadorPlatillo:
    def __init__(self, id, preparador_id, platillo_id):
        self.id = id
        self.preparador_id = preparador_id
        self.platillo_id = platillo_id

    def to_json(self):
        return {
            "id": self.id,
            "preparador_id": self.preparador_id,
            "platillo_id": self.platillo_id
        }
