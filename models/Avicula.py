from marshmallow import Schema, fields, validate

class Avicula():
    def __init__(self, id, endereco, territorio):
        self.id = id
        self.endereco = endereco
        self.territorio = territorio

    def toDict(self):
        return {
            "id": self.id, 
            "endereco": self.endereco, 
            "territorio": self.territorio
        }

class AviculaSchema(Schema):
    endereco = fields.Str(required=True, error_messages={
        "required": "Adicione um endereço."
    })
    # Usando Float para o território aceitar valores como 4.5 hectares
    territorio = fields.Float(required=True, error_messages={
        "required": "Adicione a área do território em hectares.",
        "invalid": "O valor do território deve ser um número."
    })