import logging
from services.banner.banner_agent import BannerGenerationAgent


from typing import Dict, Any

logger = logging.getLogger(__name__)


class BannerService:
    def __init__(self):
        self.agent = BannerGenerationAgent()

    async def generate_banner(
        self, prompt: str, width: int, height: int
    ) -> Dict[str, Any]:
        """
        Generates an image based on the user prompt using the multi-agent system.
        Returns the LayoutBlueprint as a dictionary.
        """
        try:
            blueprint = await self.agent.generate_banner(prompt, width, height)
            return blueprint.model_dump()
        except Exception as e:
            logger.error(f"Error generating banner: {e}")
            raise e
