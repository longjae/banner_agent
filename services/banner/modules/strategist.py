import logging
from models.banner.banner_model import CreativeBrief
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from settings import settings

logger = logging.getLogger(__name__)


class Strategist:
    """
    Analyzes user request to create a structured Creative Brief using Gemini 2.5 Flash.
    """

    def __init__(self):
        credentials = settings.get_credentials()
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.7,
            credentials=credentials,
        )

    async def create_brief(self, user_prompt: str) -> CreativeBrief:
        logger.info(f"Strategist analyzing: {user_prompt}")

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are an expert Creative Strategist. Analyze the user's request and create a detailed creative brief for an advertising banner. "
                    "Infer missing details like target audience and mood if not specified.",
                ),
                ("user", "{user_prompt}"),
            ]
        )

        chain = prompt | self.llm.with_structured_output(CreativeBrief)
        return await chain.ainvoke({"user_prompt": user_prompt})
