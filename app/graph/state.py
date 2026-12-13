from typing_extensions import TypedDict


class State(TypedDict):
    product_name: str
    basic_description: str
    features_benefits: str
    target_audience: str
    seo_keywords: str
    marketing_message: str
    final_description: str
    quality_score: int
    # loop control
    iterations: int
    quality_threshold: int
    max_improvements: int
