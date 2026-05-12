from marshmallow import Schema, fields, validate

class Galpao():
    def __init__(self, id, nome, capacidade, tipo):
        self.id = id
        self.nome = nome
        self.capacidade = capacidade
        self.tipo = tipo

    def toDict(self):
        return {
            "id": self.id, 
            "nome": self.nome, 
            "capacidade": self.capacidade,
            "tipo": self.tipo
        }

class GalpaoSchema(Schema):
    nome = fields.Str(required=True, error_messages={
        "required": "Adicione um nome para o galpão."
    })
    capacidade = fields.Int(required=True, error_messages={
        "required": "Adicione a capacidade de aves.",
        "invalid": "A capacidade deve ser um número inteiro."
    })
    tipo = fields.Str(
        required=True, 
        validate=validate.OneOf(
            ["Pressão negativa", "Pressão ambiente", "Sistema de gaiolas"],
            error="Tipo inválido. Escolha entre: Pressão negativa, Pressão ambiente ou Sistema de gaiolas."
        ),
        error_messages={"required": "Adicione o tipo do galpão."}
    )