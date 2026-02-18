from pydantic import BaseModel, Field
from typing import List, Optional, Literal


class BannerRequest(BaseModel):
    prompt: str
    width: int
    height: int


class CreativeBrief(BaseModel):
    """User requirements and campaign details."""

    brand_name: str = Field(..., description="Name of the brand")
    product_name: str = Field(..., description="Name of the product")
    target_audience: str = Field(..., description="Target audience for the campaign")
    mood: str = Field(
        ..., description="Mood or tone of the banner (e.g., Professional, Playful)"
    )
    dimensions: str = Field(
        "1024x1024", description="Dimensions of the banner (e.g., 1024x1024)"
    )
    key_message: str = Field(..., description="Main copy or message to convey")
    cta_text: str = Field(..., description="Text for the Call-to-Action button")
    additional_info: Optional[str] = Field(
        None, description="Any other specific instructions"
    )


class DesignElement(BaseModel):
    """A single element in the foreground layout."""

    type: Literal["logo", "text", "button", "image", "decoration"]
    content: str = Field(..., description="Text content or image path/URL")
    style: Optional[str] = Field(
        None,
        description="CSS-like style or description (e.g., 'font-size: 20px', 'color: red')",
    )
    position: str = Field(
        ...,
        description="Relative position description (e.g., 'top-left', 'center', 'bottom-right')",
    )
    x: Optional[int] = Field(None, description="Absolute X coordinate (if calculated)")
    y: Optional[int] = Field(None, description="Absolute Y coordinate (if calculated)")
    width: Optional[int] = Field(None, description="Width of the element")
    height: Optional[int] = Field(None, description="Height of the element")


class LayoutBlueprint(BaseModel):
    """The complete layout plan containing all elements."""

    background_image_path: str = Field(
        ..., description="Path or URL to the generated background image"
    )
    elements: List[DesignElement] = Field(
        ..., description="List of foreground elements"
    )
    overall_style: str = Field(
        ..., description="Description of the overall visual style"
    )


class ReviewFeedback(BaseModel):
    """Feedback from the Reviewer agent."""

    approved: bool = Field(False, description="Whether the design is approved")
    comments: List[str] = Field(
        default_factory=list, description="List of improvement suggestions"
    )
    score: int = Field(..., description="Quality score (1-10)")


from typing import TypedDict, Annotated
import operator


class AgentState(TypedDict):
    """State management for LangGraph workflow."""

    user_prompt: str
    width: int
    height: int
    creative_brief: Optional[CreativeBrief]
    background_image_url: Optional[str]
    layout_blueprint: Optional[LayoutBlueprint]
    feedback: Optional[ReviewFeedback]
    iteration_count: int
