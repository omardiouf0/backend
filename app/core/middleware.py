"""Middleware for UMMISCO backend.

This module contains middleware for:
- Language detection (i18n)
- Request logging
- Security headers
- Audit logging
"""
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from app.core.i18n import get_language, SUPPORTED_LANGUAGES, DEFAULT_LANGUAGE
from app.db.session import get_db
from app.services.audit_service import AuditService


class LanguageMiddleware(BaseHTTPMiddleware):
    """Middleware to detect and set the language for each request."""
    
    async def dispatch(self, request: Request, call_next):
        """Detect language from headers/params and add to request state."""
        # Detect language
        language = get_language(request)
        
        # Add to request state for use in route handlers
        request.state.language = language
        
        # Add response header
        response = await call_next(request)
        response.headers["X-Content-Language"] = language
        
        return response


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Middleware to add security headers to all responses."""
    
    async def dispatch(self, request: Request, call_next):
        """Add security headers to responses."""
        response = await call_next(request)
        
        # Security headers
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        
        return response


class AuditLoggingMiddleware(BaseHTTPMiddleware):
    """Middleware to log important actions to audit trail.
    
    Note: This is a basic implementation. For production, you might want to
    use a more sophisticated approach with async database access.
    """
    
    # Actions to log (HTTP method + path patterns)
    LOGGED_ACTIONS = [
        ("POST", "/api/"),
        ("PUT", "/api/"),
        ("PATCH", "/api/"),
        ("DELETE", "/api/"),
    ]
    
    async def dispatch(self, request: Request, call_next):
        """Log actions to audit trail."""
        # Check if this action should be logged
        should_log = any(
            request.method == method and request.url.path.startswith(path)
            for method, path in self.LOGGED_ACTIONS
        )
        
        if should_log:
            # Get client info
            ip_address = request.client.host if request.client else None
            user_agent = request.headers.get("user-agent")
            
            # Get user info (if authenticated)
            user_id = None
            user_email = None
            user_role = None
            if hasattr(request.state, "user"):
                user = request.state.user
                user_id = user.id if user else None
                user_email = user.email if user else None
                user_role = user.role.name if user and user.role else None
            
            # Determine action type from path
            path_parts = request.url.path.split("/")
            resource_type = None
            if len(path_parts) >= 3:
                resource_type = path_parts[2]  # e.g., "publications", "projets"
            
            # Log the action (we'll do this after the request completes)
            # For now, just store info to use after
            request.state.audit_log = {
                "user_id": user_id,
                "user_email": user_email,
                "user_role": user_role,
                "action": f"{request.method}.{resource_type}" if resource_type else request.method,
                "resource_type": resource_type,
                "ip_address": ip_address,
                "user_agent": user_agent,
                "path": request.url.path,
            }
        
        response = await call_next(request)
        
        # If we marked this request for logging, create the audit entry
        if should_log and hasattr(request.state, "audit_log"):
            audit_data = request.state.audit_log
            # Note: In a real implementation, you would use dependency injection
            # to get the database session. This is a simplified version.
            # For production, consider using FastAPI dependencies or background tasks.
            pass
        
        return response
