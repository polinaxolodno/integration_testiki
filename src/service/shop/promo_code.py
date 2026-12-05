from src.const.promo_code import PROMO_CODES
from src.exception.common import NotFoundException
from src.schema.outputs import PromoCodeOutput


class PromoCodeService:

    @classmethod
    def get(cls, code: str) -> PromoCodeOutput:
        # Raises: NotFoundException
        if code not in PROMO_CODES:
            raise NotFoundException(f"Promo code {code} not found")
        return PromoCodeOutput(code=code, discount_percent=PROMO_CODES[code])
