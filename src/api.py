from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from src.stats import calcular_tabla_posiciones
from src.db.models import Session, Equipo, Partido

app = FastAPI(title="Caimaneros API", version="1.0.0")

# --- ESQUEMAS DE DATOS (Validación) ---

# Esquema para crear un equipo nuevo
class NuevoEquipo(BaseModel):
    nombre: str
    torneo_id: int = 1 # Por defecto asignado al torneo 1

# Esquema para registrar un partido
class ResultadoPartido(BaseModel):
    equipo_local_id: int
    equipo_visitante_id: int
    goles_local: int
    goles_visitante: int

# --- RUTAS API (Lógica de Datos) ---

@app.get("/tabla")
def obtener_tabla():
    df = calcular_tabla_posiciones()
    if df is None or df.empty:
         return {"torneo": "Sin Datos", "posiciones": {}}
    return {"torneo": "Copa URBE 2025", "posiciones": df.to_dict(orient="index")}

@app.get("/equipos-lista")
def obtener_equipos():
    session = Session()
    equipos = session.query(Equipo).all()
    data = [{"id": e.id, "nombre": e.nombre} for e in equipos]
    session.close()
    return data

# NUEVA RUTA: Crear Equipo
@app.post("/crear-equipo")
def crear_equipo(equipo: NuevoEquipo):
    session = Session()
    try:
        # Verificar si ya existe un equipo con ese nombre
        existe = session.query(Equipo).filter_by(nombre=equipo.nombre).first()
        if existe:
            raise HTTPException(status_code=400, detail="El equipo ya existe")

        nuevo = Equipo(nombre=equipo.nombre, torneo_id=equipo.torneo_id)
        session.add(nuevo)
        session.commit()
        return {"mensaje": f"Equipo {equipo.nombre} creado", "id": nuevo.id}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        session.close()

@app.post("/registrar-partido")
def registrar_partido(resultado: ResultadoPartido):
    session = Session()
    try:
        nuevo_partido = Partido(
            equipo_local_id=resultado.equipo_local_id,
            equipo_visitante_id=resultado.equipo_visitante_id,
            goles_local=resultado.goles_local,
            goles_visitante=resultado.goles_visitante
        )
        session.add(nuevo_partido)
        session.commit()
        return {"mensaje": "Partido registrado exitosamente"}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        session.close()

# --- RUTAS FRONTEND (Vistas Web) ---

@app.get("/")
def view_home():
    return FileResponse('src/static/index.html')

@app.get("/admin")
def view_admin():
    return FileResponse('src/static/admin.html')

# Montar carpeta estática
app.mount("/static", StaticFiles(directory="src/static"), name="static")