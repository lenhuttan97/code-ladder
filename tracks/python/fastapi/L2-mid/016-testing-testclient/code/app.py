# module: an API with a session cookie, an upload and an outside service
from collections.abc import Callable
from typing import Annotated

from fastapi import Cookie, Depends, FastAPI, HTTPException, Request, Response, UploadFile
from fastapi.responses import JSONResponse

app = FastAPI()
SESSIONS = {"s-lan": "lan"}
MAX_BYTES = 1000


def get_mailer() -> Callable[[str, str], None]:
    raise RuntimeError("no mailer configured")


def current_user(session: Annotated[str | None, Cookie()] = None) -> str:
    if session not in SESSIONS:
        raise HTTPException(401, "chưa đăng nhập", headers={"WWW-Authenticate": "Cookie"})
    return SESSIONS[session]


@app.post("/login", status_code=204)
def login(response: Response) -> None:
    response.set_cookie("session", "s-lan", httponly=True, samesite="lax")


@app.get("/me")
def me(user: Annotated[str, Depends(current_user)]) -> dict[str, str]:
    return {"user": user}


@app.post("/files")
async def upload(file: UploadFile, user: Annotated[str, Depends(current_user)]) -> dict[str, object]:
    content = await file.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise HTTPException(413, "file quá lớn")
    return {"name": file.filename, "size": len(content)}


@app.post("/invite", status_code=202)
def invite(email: str, send: Annotated[Callable[[str, str], None], Depends(get_mailer)]) -> None:
    send(email, "Mời bạn tham gia")


@app.get("/bug")
def bug() -> None:
    raise ZeroDivisionError("mật khẩu db là 123")


@app.exception_handler(Exception)
def unexpected(request: Request, error: Exception) -> JSONResponse:
    return JSONResponse({"detail": "lỗi máy chủ"}, status_code=500)
