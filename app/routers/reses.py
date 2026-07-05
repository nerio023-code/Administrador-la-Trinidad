from datetime import date

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlmodel import Session

from app.core.csrf import obtener_csrf_token, verificar_csrf
from app.core.database import engine
from app.core.dependencies import usuario_actual
from app.core.templates import templates
from app.models.usuario import Usuario
from app.services.categorias import TODAS as CATEGORIAS
from app.services.categorias import categoria_por_edad
from app.services.reses import crear_res, numero_ya_usado

router = APIRouter(prefix="/reses")

SEXOS = ["M", "H"]


def _parse_fecha(valor: str) -> date | None:
    """Convierte 'YYYY-MM-DD' en fecha; si viene vacio, None."""
    if not valor:
        return None
    return date.fromisoformat(valor)


@router.get("/nueva")
def mostrar_form_nueva(request: Request, usuario: Usuario = Depends(usuario_actual)):
    """Muestra el formulario para registrar una res."""
    return templates.TemplateResponse(
        request,
        "res_form.html",
        {
            "csrf_token": obtener_csrf_token(request),
            "usuario": usuario,
            "sexos": SEXOS,
            "categorias": CATEGORIAS,
        },
    )


@router.post("/nueva")
def procesar_form_nueva(
    request: Request,
    usuario: Usuario = Depends(usuario_actual),
    nombre: str = Form(...),
    numero: str = Form(""),
    sexo: str = Form(""),
    categoria: str = Form(""),
    fecha_nacimiento: str = Form(""),
    estado: str = Form("activa"),
    estado_productivo: str = Form(""),
    notas: str = Form(""),
    confirmar: str = Form(""),
    csrf_token: str = Form(""),
):
    """Valida y crea la res; avisa si el numero ya existe."""
    verificar_csrf(request, csrf_token)

    nombre = nombre.strip()
    numero = numero.strip() or None

    # Guardamos lo que escribio para volver a pintarlo si hay que rehacer
    datos = {
        "nombre": nombre, "numero": numero or "", "sexo": sexo,
        "categoria": categoria, "fecha_nacimiento": fecha_nacimiento,
        "estado": estado, "estado_productivo": estado_productivo, "notas": notas,
    }
    contexto = {
        "csrf_token": obtener_csrf_token(request),
        "usuario": usuario,
        "sexos": SEXOS,
        "categorias": CATEGORIAS,
        "datos": datos,
    }

    if not nombre:
        contexto["error"] = "El nombre es obligatorio."
        return templates.TemplateResponse(request, "res_form.html", contexto)

    with Session(engine) as session:
        # Aviso de numero repetido: si pasa y aun no confirmas, no guardamos todavia
        if numero and confirmar != "true" and numero_ya_usado(session, usuario.id, numero):
            contexto["advertencia"] = (
                f"Ya tienes una res con el numero '{numero}'. "
                "Puedes guardar de todos modos."
            )
            return templates.TemplateResponse(request, "res_form.html", contexto)

        # Categoria final: la manual (override/respaldo) o la calculada por edad.
        # El estado productivo solo aplica a hembras reproductivas (Novilla/Vaca).
        cat_final = categoria or categoria_por_edad(sexo or None, _parse_fecha(fecha_nacimiento))
        es_reproductiva = (sexo == "H") and cat_final in ("Novilla", "Vaca")

        res = crear_res(
            session,
            usuario_id=usuario.id,
            nombre=nombre,
            numero=numero,
            sexo=sexo or None,
            categoria=categoria or None,
            fecha_nacimiento=_parse_fecha(fecha_nacimiento),
            estado=estado or "activa",
            estado_productivo=(estado_productivo or None) if es_reproductiva else None,
            notas=notas.strip() or None,
        )

    # Exito: formulario limpio + confirmacion
    return templates.TemplateResponse(
        request,
        "res_form.html",
        {
            "csrf_token": obtener_csrf_token(request),
            "usuario": usuario,
            "sexos": SEXOS,
            "categorias": CATEGORIAS,
            "ok": f"Res '{res.nombre}' registrada.",
        },
    )
