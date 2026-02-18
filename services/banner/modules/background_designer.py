import logging
from models.banner.banner_model import CreativeBrief
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from settings import settings

logger = logging.getLogger(__name__)


class BackgroundDesigner:
    """
    Generates background image prompts and images (mock) using Gemini 2.5 Flash.
    """

    def __init__(self):
        credentials = settings.get_credentials()
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7,
            credentials=credentials,
        )

    async def generate_background(self, brief: CreativeBrief) -> str:
        logger.info(f"BackgroundDesigner generating background for mood: {brief.mood}")

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a visual artist. Create a detailed image generation prompt for a background image based on the creative brief. "
                    "Focus on lighting, texture, and mood. describe the scene.",
                ),
                ("user", "Mood: {mood}\nProduct: {product}\nTarget Audience: {target}"),
            ]
        )

        chain = prompt | self.llm
        image_prompt = await chain.ainvoke(
            {
                "mood": brief.mood,
                "product": brief.product_name,
                "target": brief.target_audience,
            }
        )

        logger.info(f"Generated Image Prompt: {image_prompt.content}")

        # In a real scenario, we would send this prompt to Imagen 3 or DALL-E 3
        return "https://via.placeholder.com/1024x1024.png?text=Generated+Background"
