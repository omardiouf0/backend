from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import api_router
from app.db.session import Base, engine
from app.models.user import User
from app.core.middleware import LanguageMiddleware, SecurityHeadersMiddleware, AuditLoggingMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="UMMISCO Backend")

# ✅ CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Language Detection Middleware (i18n)
app.add_middleware(LanguageMiddleware)

# ✅ Security Headers Middleware
app.add_middleware(SecurityHeadersMiddleware)

# ✅ Audit Logging Middleware (for security tracking)
app.add_middleware(AuditLoggingMiddleware)

@app.get("/")
def root():
    return {"message": "UMMISCO backend is running"}

app.include_router(api_router, prefix="/api")
