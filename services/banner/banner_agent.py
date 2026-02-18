from typing import Literal
from langgraph.graph import StateGraph, END
from models.banner.banner_model import AgentState, LayoutBlueprint
from services.banner.modules.strategist import Strategist
from services.banner.modules.background_designer import BackgroundDesigner
from services.banner.modules.foreground_designer import ForegroundDesigner
from services.banner.modules.reviewer import Reviewer
import logging

logger = logging.getLogger(__name__)


class BannerGenerationAgent:
    """
    Orchestrates the multi-agent workflow for banner generation using LangGraph.
    """

    def __init__(self):
        self.strategist = Strategist()
        self.background_designer = BackgroundDesigner()
        self.foreground_designer = ForegroundDesigner()
        self.reviewer = Reviewer()

        # Build the graph
        workflow = StateGraph(AgentState)

        # Add nodes
        workflow.add_node("strategist", self.run_strategist)
        workflow.add_node("background_designer", self.run_background_designer)
        workflow.add_node("foreground_designer", self.run_foreground_designer)
        workflow.add_node("reviewer", self.run_reviewer)

        # Add edges
        workflow.set_entry_point("strategist")
        workflow.add_edge("strategist", "background_designer")
        workflow.add_edge("background_designer", "foreground_designer")
        workflow.add_edge("foreground_designer", "reviewer")

        # Conditional edge based on review
        workflow.add_conditional_edges(
            "reviewer",
            self.check_review,
            {
                "approved": END,
                "rejected": "foreground_designer",  # Simple loop back for now
            },
        )

        self.app = workflow.compile()

    # Node Functions
    async def run_strategist(self, state: AgentState):
        brief = await self.strategist.create_brief(state["user_prompt"])
        return {"creative_brief": brief}

    async def run_background_designer(self, state: AgentState):
        bg_url = await self.background_designer.generate_background(
            state["creative_brief"]
        )
        return {"background_image_url": bg_url}

    async def run_foreground_designer(self, state: AgentState):
        blueprint = await self.foreground_designer.create_layout(
            state["creative_brief"],
            state["background_image_url"],
            state["width"],
            state["height"],
        )
        return {"layout_blueprint": blueprint}

    async def run_reviewer(self, state: AgentState):
        feedback = await self.reviewer.review_layout(state["layout_blueprint"])
        count = state.get("iteration_count", 0) + 1
        return {"feedback": feedback, "iteration_count": count}

    def check_review(self, state: AgentState) -> Literal["approved", "rejected"]:
        if state["feedback"].approved or state["iteration_count"] >= 3:
            return "approved"
        return "rejected"

    async def generate_banner(
        self, user_prompt: str, width: int, height: int
    ) -> LayoutBlueprint:
        """
        Executes the LangGraph workflow.
        Returns the final LayoutBlueprint JSON.
        """
        logger.info(
            f"--- Starting Banner Generation Graph for: '{user_prompt}' ({width}x{height}) ---"
        )

        initial_state = {
            "user_prompt": user_prompt,
            "width": width,
            "height": height,
            "iteration_count": 0,
        }

        final_state = await self.app.ainvoke(initial_state)

        return final_state["layout_blueprint"]
