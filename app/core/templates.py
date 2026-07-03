from fastapi.templating import Jinja2Templates

# Objeto que renderiza plantillas HTML desde la carpeta app/templates.
# Jinja2 escapa automaticamente el HTML que insertamos -> proteccion anti-XSS.
templates = Jinja2Templates(directory="app/templates")
