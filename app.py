from helpers.application import app

# Importação dos Blueprints (Controllers)
from controllers.AvicultorController import avicultor_bp
from controllers.AviculaController import avicula_bp
from controllers.GalpaoController import galpao_bp
from controllers.AviarioController import aviario_bp

# Registro dos Blueprints no Flask
app.register_blueprint(avicultor_bp)
app.register_blueprint(avicula_bp)
app.register_blueprint(galpao_bp)
app.register_blueprint(aviario_bp)

# Rotas base
@app.get("/")
def index():
    return '{"versao":"1.0.1"}', 200

@app.get("/health")
def healthCheck():
    return "{'online':'true'}", 200
