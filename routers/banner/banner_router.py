from fastapi import APIRouter, HTTPException
from services.banner.banner_service import BannerService
from models.banner.banner_model import BannerRequest


router = APIRouter(
    prefix="/banner",
    tags=["banner"],
    responses={404: {"description": "Not found"}},
)

service = BannerService()


@router.post("")
async def generate_banner(request: BannerRequest):
    """
    Generate an advertising banner based on the prompt.
    """
    try:
        blueprint = await service.generate_banner(
            request.prompt, request.width, request.height
        )
        return {"status": "success", "blueprint": blueprint}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
