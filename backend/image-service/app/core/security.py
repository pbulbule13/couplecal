"""Security utilities for JWT token verification."""

import logging
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt, ExpiredSignatureError

from app.core.config import settings

logger = logging.getLogger(__name__)
security = HTTPBearer()


def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """Verify JWT token and return payload."""
    token = credentials.credentials

    logger.info("=" * 80)
    logger.info("🔐 TOKEN VERIFICATION STARTED")
    logger.info(f"Token (first 20 chars): {token[:20]}...")
    logger.info(f"Secret Key (first 10 chars): {settings.SECRET_KEY[:10]}...")
    logger.info(f"Algorithm: {settings.ALGORITHM}")

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        logger.info(f"✅ Token verified successfully")
        logger.info(f"User ID: {payload.get('sub')}")
        logger.info(f"Token expiry: {payload.get('exp')}")
        logger.info("=" * 80)
        return payload
    except ExpiredSignatureError as e:
        logger.error(f"❌ Token expired: {e}")
        logger.error("=" * 80)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired. Please login again.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except JWTError as e:
        logger.error(f"❌ JWT validation failed: {type(e).__name__}: {e}")
        logger.error(f"Error details: {str(e)}")
        logger.error("=" * 80)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )
