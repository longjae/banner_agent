import logging
from models.banner.banner_model import LayoutBlueprint, ReviewFeedback
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from settings import settings

logger = logging.getLogger(__name__)


class Reviewer:
    """
    Reviews the generated layout and provides feedback using Gemini 2.5 Flash.
    """

    def __init__(self):
        credentials = settings.get_credentials()
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.2,
            credentials=credentials,
        )

    async def review_layout(self, blueprint: LayoutBlueprint) -> ReviewFeedback:
        logger.info("Reviewer analyzing layout...")

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a Senior Art Director. Review the provided banner layout blueprint. "
                    "Check if the elements are well-positioned and if the style matches the description. "
                    "Provide constructive feedback and a score out of 10.",
                ),
                (
                    "user",
                    "Layout: {blueprint}",
                ),
            ]
        )

        chain = prompt | self.llm.with_structured_output(ReviewFeedback)

        return await chain.ainvoke({"blueprint": blueprint.model_dump_json()})
