from datetime import datetime

from fastapi import FastAPI, HTTPException, Request

app = FastAPI()

tareas_db = {}
contador_id = 1


@app.get("/tareas")
def listar_tareas():
    return {
        "total": len(tareas_db),
        "tareas": list(tareas_db.values())
    }


@app.get("/tareas/{id}")
def obtener_tarea(id: int):
    tarea = tareas_db.get(id)
    if tarea is None:
        raise HTTPException(status_code=404, detail=f"Tarea {id} no existe")
    return tarea


@app.post("/tareas")
async def crear_tarea(request: Request):
    global contador_id

    try:
        datos = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="El body debe ser JSON valido")

    titulo = str(datos.get("titulo", "")).strip()
    descripcion = str(datos.get("descripcion", "")).strip()

    if not titulo or not descripcion:
        raise HTTPException(status_code=400, detail="Titulo y descripcion son obligatorios")

    id_nueva = contador_id
    tarea_completa = {
        "id": id_nueva,
        "titulo": titulo,
        "descripcion": descripcion,
        "completada": False,
        "fecha_creacion": datetime.now().isoformat(timespec="seconds")
    }

    tareas_db[id_nueva] = tarea_completa
    contador_id += 1

    return {
        "ok": True,
        "mensaje": f"Tarea {id_nueva} creada",
        "tarea": tarea_completa
    }


@app.put("/tareas/{id}")
def completar_tarea(id: int):
    tarea = tareas_db.get(id)
    if tarea is None:
        raise HTTPException(status_code=404, detail=f"Tarea {id} no existe")

    tarea["completada"] = True

    return {
        "ok": True,
        "mensaje": f"Tarea {id} marcada como completada",
        "tarea": tarea
    }


@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):
    tarea = tareas_db.pop(id, None)
    if tarea is None:
        raise HTTPException(status_code=404, detail=f"Tarea {id} no existe")

    return {
        "ok": True,
        "mensaje": f"Tarea {id} eliminada",
        "tarea": tarea
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)