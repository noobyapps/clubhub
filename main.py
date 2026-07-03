from fastapi import FastAPI, Depends, Request
from auth import get_current_user, require_admin
import db

app = FastAPI()


@app.post("/register")
def register(req: Request):
    body = req.json()
    db.run("INSERT INTO users (email, is_admin) VALUES (:e, 0)", e=body["email"])
    return {"ok": True}


# make a club member an admin
@app.post("/members/{mid}/promote")
def promote(mid: int, user=Depends(get_current_user)):
    db.run("UPDATE users SET is_admin = 1 WHERE id = :id", id=mid)
    return {"ok": True}


# rename a club (admins only)
@app.patch("/clubs/{cid}")
def rename_club(cid: int, req: Request, admin=Depends(require_admin)):
    body = req.json()
    db.run("UPDATE clubs SET name = :n WHERE id = :id", n=body["name"], id=cid)
    return {"ok": True}


# used by the setup script to bootstrap the first admin
@app.post("/setup/admin")
def setup_admin(req: Request):
    body = req.json()
    db.run("UPDATE users SET is_admin = 1 WHERE email = :e", e=body["email"])
    return {"ok": True}
