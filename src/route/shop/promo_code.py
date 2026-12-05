from fastapi.routing import APIRouter

from src.schema.outputs import PromoCodeOutput
from src.service.shop.promo_code import PromoCodeService

router = APIRouter(prefix="/promo-code")


@router.get("/get/{code}",
            operation_id="get_promo_code",
            response_model=PromoCodeOutput,
            responses={404: {"description": "Promo code not found"}})
async def get_promo_code(code: str) -> PromoCodeOutput:
    return PromoCodeService.get(code)
