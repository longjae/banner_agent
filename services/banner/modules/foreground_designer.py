import logging
from models.banner.banner_model import CreativeBrief, LayoutBlueprint, DesignElement
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from settings import settings

logger = logging.getLogger(__name__)


class ForegroundDesigner:
    """
    Determines the layout and placement of foreground elements using Gemini 2.5 Flash.
    """

    def __init__(self):
        credentials = settings.get_credentials()
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.5,
            credentials=credentials,
        )

    async def create_layout(
        self, brief: CreativeBrief, background_url: str, width: int, height: int
    ) -> LayoutBlueprint:
        logger.info(
            f"ForegroundDesigner laying out elements for: {brief.product_name} ({width}x{height})"
        )

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a professional Graphic Designer. Create a JSON layout blueprint for an advertising banner. "
                    "The banner size is {width}x{height} pixels.\n"
                    "Decide the position, style, and content of elements like logos, text, and buttons. "
                    "CRITICAL: You MUST calculate the exact absolute coordinates (x, y) and dimensions (width, height) for EACH element based on the banner size ({width}x{height}). "
                    "Do NOT leave x, y, width, height as null. They must be integers.\n"
                    "Think about visual hierarchy and balance.",
                ),
                (
                    "user",
                    "Brand: {brand}\nProduct: {product}\nMessage: {message}\nCTA: {cta}\nMood: {mood}\nBackground: {bg_url}\nRequest: {width}x{height}",
                ),
            ]
        )

        chain = prompt | self.llm.with_structured_output(LayoutBlueprint)

        return await chain.ainvoke(
            {
                "brand": brief.brand_name,
                "product": brief.product_name,
                "message": brief.key_message,
                "cta": brief.cta_text,
                "mood": brief.mood,
                "bg_url": background_url,
                "width": width,
                "height": height,
            }
        )
