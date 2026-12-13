from functools import lru_cache

from langgraph.graph import END, START, StateGraph

from app.graph import nodes
from app.graph.state import State


def build_workflow():
    wf = StateGraph(State)

    wf.add_node("basic", nodes.generate_basic_description)
    wf.add_node("features", nodes.add_features)
    wf.add_node("audience", nodes.identify_audience)
    wf.add_node("seo", nodes.generate_seo_keywords)
    wf.add_node("marketing", nodes.create_marketing_message)
    wf.add_node("final", nodes.polish_final_description)
    wf.add_node("evaluate", nodes.evaluate_quality)
    wf.add_node("improve", nodes.improve_description)

    wf.add_edge(START, "basic")

    # parallel fan-out
    wf.add_edge("basic", "features")
    wf.add_edge("basic", "audience")
    wf.add_edge("basic", "seo")

    # fan-in (waits for all three)
    wf.add_edge(["features", "audience", "seo"], "marketing")
    wf.add_edge("marketing", "final")

    # quality loop
    wf.add_edge("final", "evaluate")
    wf.add_conditional_edges(
        "evaluate",
        nodes.route_after_evaluation,
        {"improve": "improve", "end": END},
    )
    wf.add_edge("improve", "evaluate")

    return wf.compile()


@lru_cache
def get_workflow():
    return build_workflow()
