from fastapi import FastAPI
import httpx

app = FastAPI()

pieces = {}

MODEL_SERVICE = "http://localhost:8001/usage/pieces"

@app.post("/pieces")
def add_piece(piece_id: str, qty: int):
    pieces[piece_id] = qty
    return {"ok": True}

@app.get("/spare-pieces")
async def spare():
    async with httpx.AsyncClient() as client:
        r = await client.get(MODEL_SERVICE)
        used = r.json()

    spare = {}

    for piece, qty in pieces.items():
        used_qty = used.get(piece, 0)
        extra = qty - used_qty

        if extra > 0:
            spare[piece] = extra

    return spare