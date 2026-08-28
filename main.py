from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client, Client

# Sustituye el texto entre comillas con las claves que copiaste de Supabase
SUPABASE_URL = "https://hispfqtcscabpvcvwvzp.supabase.co"
SUPABASE_KEY = "PEGA_AQUI_TU_PUBLISHABLE_KEY_COMPLETA"

app = FastAPI()
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


class PeticionLicencia(BaseModel):
    licencia: str


@app.get("/")
def home():
    return {"estado": "Servidor activo"}


@app.post("/verificar")
def verificar(datos: PeticionLicencia):
    respuesta = (
        supabase.table("licencias")
        .select("*")
        .eq("clave", datos.licencia)
        .eq("activa", True)
        .execute()
    )

    if len(respuesta.data) > 0:
        return {"valida": True}
    else:
        return {"valida": False}