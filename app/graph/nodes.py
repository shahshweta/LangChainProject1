import random
import re

from langchain_core.messages import HumanMessage, SystemMessage

from app.config import get_settings
from app.graph.state import State
from app.llm import get_llm


async def generate_basic_description(state: State):
    response = await get_llm().ainvoke(
        [
            SystemMessage(content="You generate short product descriptions."),
            HumanMessage(
                content=f"Write a brief description of '{state['product_name']}'."
            ),
        ]
    )
    return {"basic_description": response.content}


# ----------- PARALLEL NODES -----------


async def add_features(state: State):
    response = await get_llm().ainvoke(
        f"List key features and benefits:\n{state['basic_description']}"
    )
    return {"features_benefits": response.content}


async def identify_audience(state: State):
    response = await get_llm().ainvoke(
        f"Who is the ideal target audience for this product?\n{state['basic_description']}"
    )
    return {"target_audience": response.content}


async def generate_seo_keywords(state: State):
    response = await get_llm().ainvoke(
        f"Generate SEO keywords for this product:\n{state['basic_description']}"
    )
    return {"seo_keywords": response.content}


# ----------- MERGE NODE -----------


async def create_marketing_message(state: State):
    combined = f"""
Features:
{state['features_benefits']}

Audience:
{state['target_audience']}

SEO:
{state['seo_keywords']}
"""
    response = await get_llm().ainvoke(
        f"Create a compelling marketing message using:\n{combined}"
    )
    return {"marketing_message": response.content}


# ----------- FINAL POLISH -----------


async def polish_final_description(state: State):
    response = await get_llm().ainvoke(
        f"Polish and finalize:\n{state['marketing_message']}"
    )
    return {"final_description": response.content}


# ----------- QUALITY CHECK (LOOP CONTROL) -----------


async def evaluate_quality(state: State):
    """Random score by default (as in the notebook); LLM scoring if enabled."""
    if get_settings().use_llm_evaluation:
        response = await get_llm().ainvoke(
            "Rate this product description from 1 to 10 for persuasiveness "
            "and clarity. Reply with only the integer.\n\n"
            f"{state['final_description']}"
        )
        match = re.search(r"\d+", str(response.content))
        score = min(10, max(1, int(match.group()))) if match else 5
    else:
        score = random.randint(3, 7)
    return {"quality_score": score}


async def improve_description(state: State):
    response = await get_llm().ainvoke(
        "Improve this product description to make it more persuasive:\n"
        f"{state['final_description']}"
    )
    return {
        "final_description": response.content,
        "iterations": state["iterations"] + 1,
    }


def route_after_evaluation(state: State) -> str:
    """Loop until good enough, with a hard cap so it can never run forever."""
    if state["quality_score"] >= state["quality_threshold"]:
        return "end"
    if state["iterations"] >= state["max_improvements"]:
        return "end"
    return "improve"
