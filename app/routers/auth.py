from fastapi import APIRouter, HTTPException, status, Depends

from app.schemas.schemas import LoginRequest, TokenResponse, UsuarioResponse
from app.auth.jwt_auth import USUARIO_FIJO, crear_token, verificar_token

router = APIRouter()


@router.post("/login", response_model=TokenResponse, tags=["Autenticación"])
def login(datos: LoginRequest):
    """Autentica al usuario y devuelve un token JWT."""
    if datos.username != USUARIO_FIJO["username"] or datos.password != USUARIO_FIJO["password"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = crear_token(data={"sub": datos.username})
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me", response_model=UsuarioResponse, tags=["Autenticación"])
def obtener_usuario(username: str = Depends(verificar_token)):
    """Devuelve la información del usuario autenticado (protegido con JWT)."""
    return {"username": username, "mensaje": f"Bienvenido, {username}"}
