
from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth.jwt_handler import decode_token


class JWTBearer(HTTPBearer):
    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super().__call__(request)

        if not credentials:
            raise HTTPException(
                status_code=403,
                detail="Invalid authorization"
            )

        payload = decode_token(credentials.credentials)

        if payload is None:
            raise HTTPException(
                status_code=403,
                detail="Invalid or expired token"
            )

        return credentials.credentials
