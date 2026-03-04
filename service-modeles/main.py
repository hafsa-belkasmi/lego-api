from fastapi import FastAPI

app = FastAPI()

requirements = {}

@app.post("/models/{model_id}/pieces")
def add_piece(model_id: str, piece_id: str, qty: int):
    if model_id not in requirements:
        requirements[model_id] = {}

    requirements[model_id][piece_id] = qty
    return {"ok": True}

@app.get("/usage/pieces")
def usage():
    result = {}

    for req in requirements.values():
        for piece, qty in req.items():
            result[piece] = result.get(piece, 0) + qty

    return result