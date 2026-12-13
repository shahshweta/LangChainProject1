from typing import Optional

from pydantic import BaseModel, Field


class ProductRequest(BaseModel):
    product_name: str = Field(..., min_length=1, examples=["Smart Water Bottle"])
    quality_threshold: Optional[int] = Field(None, ge=1, le=10)
    max_improvements: Optional[int] = Field(None, ge=0, le=10)


class ProductResponse(BaseModel):
    product_name: str
    basic_description: str
    features_benefits: str
    target_audience: str
    seo_keywords: str
    marketing_message: str
    final_description: str
    quality_score: int
    improvement_rounds: int
