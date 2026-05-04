from marshmallow import Schema, fields, validate

class Avicultor():
    def __init__(self, nome, nascimento, cpf, caf):
        self.nome = nome
        self.nascimento = nascimento
        self.cpf = cpf
        self.caf = caf

    def toDict(self):
        return {"nome": self.nome, "nascimento": self.nascimento,
            "cpf": self.cpf, "caf": self.caf}

class AvicultorSchema(Schema):
    nome = fields.Str(required=True)
    nascimento = fields.Date(required=True)
    cpf = fields.Str(required=True, validate=validate.Length(max=11))
    caf = fields.Str(required=True)
