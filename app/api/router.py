from fastapi import APIRouter

from app.api.routes.actualites import router as actualites_router
from app.api.routes.audit_logs import router as audit_logs_router
from app.api.routes.affiliations import router as affiliations_router
from app.api.routes.auth import router as auth_router
from app.api.routes.axes import router as axes_router
from app.api.routes.bailleurs import router as bailleurs_router
from app.api.routes.chercheurs import router as chercheurs_router
from app.api.routes.datasets import router as datasets_router
from app.api.routes.directeurs import router as directeurs_router
from app.api.routes.evenements import router as evenements_router
from app.api.routes.financements import router as financements_router
from app.api.routes.health import router as health_router
from app.api.routes.inscriptions import router as inscriptions_router
from app.api.routes.me import router as me_router
from app.api.routes.partenaires import router as partenaires_router
from app.api.routes.partenariats_projets import router as partenariats_projets_router
from app.api.routes.participations_projets import router as participations_projets_router
from app.api.routes.publication_datasets import router as publication_datasets_router
from app.api.routes.publications import router as publications_router
from app.api.routes.rediger import router as rediger_router
from app.api.routes.responsables_axes import router as responsables_axes_router
from app.api.routes.search import router as search_router
from app.api.routes.simulations import router as simulations_router
from app.api.routes.projets import router as projets_router
from app.api.routes.supervisions import router as supervisions_router
from app.api.routes.telechargements import router as telechargements_router
from app.api.routes.users import router as users_router

api_router = APIRouter()
api_router.include_router(audit_logs_router)
api_router.include_router(auth_router)
api_router.include_router(health_router)
api_router.include_router(me_router)
api_router.include_router(users_router)
api_router.include_router(chercheurs_router)
api_router.include_router(directeurs_router)
api_router.include_router(partenaires_router)
api_router.include_router(actualites_router)
api_router.include_router(axes_router)
api_router.include_router(responsables_axes_router)
api_router.include_router(affiliations_router)
api_router.include_router(publications_router)
api_router.include_router(rediger_router)
api_router.include_router(datasets_router)
api_router.include_router(publication_datasets_router)
api_router.include_router(simulations_router)
api_router.include_router(projets_router)
api_router.include_router(participations_projets_router)
api_router.include_router(partenariats_projets_router)
api_router.include_router(bailleurs_router)
api_router.include_router(financements_router)
api_router.include_router(evenements_router)
api_router.include_router(inscriptions_router)
api_router.include_router(supervisions_router)
api_router.include_router(telechargements_router)
api_router.include_router(search_router)  # ✅ Nouveau : routes de recherche
