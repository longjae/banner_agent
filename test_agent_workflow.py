import asyncio
import logging
from services.banner.banner_agent import BannerGenerationAgent

# Configure logging
logging.basicConfig(level=logging.INFO)


async def main():
    print("Initialize Agent...")
    agent = BannerGenerationAgent()

    prompt = (
        "A modern coffee banner for a new espresso blend, dark theme, morning vibes."
    )
    width = 1080
    height = 1080

    print(f"Testing with prompt: '{prompt}' ({width}x{height})")

    try:
        result = await agent.generate_banner(prompt, width, height)
        print(f"Success! Result JSON:")
        print(result.model_dump_json(indent=2))
    except Exception as e:
        print(f"Failed: {e}")


if __name__ == "__main__":
    asyncio.run(main())
