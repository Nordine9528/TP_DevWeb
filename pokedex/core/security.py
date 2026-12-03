from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

API_TOKEN = "ENSEA2026"
bearer_scheme = HTTPBearer(auto_error=False)

def verify_token(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)):
    if credentials is None or credentials.credentials != API_TOKEN:
        raise HTTPException(
            status_code=401,
            detail="Jeton absent ou invalide",
            headers={"WWW-Authenticate": "Bearer"},
        )