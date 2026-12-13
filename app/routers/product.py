from fastapi import APIRouter, HTTPException

from app.config import get_settings
from app.graph.state import State
from app.graph.workflow import get_workflow
from app.schemas import ProductRequest, ProductResponse

router = APIRouter(prefix="/api/v1", tags=["product"])


@router.post("/product-description", response_model=ProductResponse)
async def create_product_description(req: ProductRequest):
    s = get_settings()
    if not s.openrouter_api_key:
        raise HTTPException(500, "OPENROUTER_API_KEY is not configured")

    initial: State = {
        "product_name": req.product_name,
        "basic_description": "",
        "features_benefits": "",
        "target_audience": "",
        "seo_keywords": "",
        "marketing_message": "",
        "final_description": "",
        "quality_score": 0,
        "iterations": 0,
        "quality_threshold": req.quality_threshold or s.quality_threshold,
        "max_improvements": (
            s.max_improvements if req.max_improvements is None else req.max_improvements
        ),
    }

    try:
        result = await get_workflow().ainvoke(initial)
    except Exception as exc:  # surface LLM/network errors cleanly
        raise HTTPException(502, f"Agent run failed: {exc}") from exc

    return ProductResponse(
        **{k: result[k] for k in ProductResponse.model_fields if k in result},
        improvement_rounds=result["iterations"],
    )
