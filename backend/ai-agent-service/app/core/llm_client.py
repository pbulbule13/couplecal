"""LLM Client with 4-tier fallback system: EURI -> DeepSeek -> Gemini -> OpenAI."""

from typing import Optional, Any
import logging
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

from app.core.config import settings

logger = logging.getLogger(__name__)


class LLMClient:
    """Multi-tier LLM client with automatic fallback: EURI -> DeepSeek -> Gemini -> OpenAI."""

    def __init__(self):
        self.llms = []
        self._initialize_llms()

    def _initialize_llms(self):
        """Initialize all available LLMs in fallback order."""

        # Tier 1: Primary LLM (Euron AI - Cost-effective)
        if settings.EURON_API_KEY:
            try:
                self.llms.append(
                    {
                        "name": "euron-ai",
                        "client": ChatOpenAI(
                            model=settings.EURON_MODEL,
                            api_key=settings.EURON_API_KEY,
                            base_url=settings.EURON_API_BASE,
                            temperature=0.7,
                        ),
                    }
                )
                logger.info("✓ Euron AI (EURI) initialized")
            except Exception as e:
                logger.warning(f"✗ Euron AI initialization failed: {e}")

        # Tier 2: Fallback 1 (DeepSeek - Affordable)
        if settings.DEEPSEEK_API_KEY:
            try:
                self.llms.append(
                    {
                        "name": "deepseek",
                        "client": ChatOpenAI(
                            model=settings.DEEPSEEK_MODEL,
                            api_key=settings.DEEPSEEK_API_KEY,
                            base_url=settings.DEEPSEEK_API_BASE,
                            temperature=0.7,
                        ),
                    }
                )
                logger.info("✓ DeepSeek initialized")
            except Exception as e:
                logger.warning(f"✗ DeepSeek initialization failed: {e}")

        # Tier 3: Fallback 2 (Google Gemini)
        if settings.GOOGLE_API_KEY:
            try:
                self.llms.append(
                    {
                        "name": "google-gemini",
                        "client": ChatGoogleGenerativeAI(
                            model=settings.GOOGLE_MODEL,
                            google_api_key=settings.GOOGLE_API_KEY,
                            temperature=0.7,
                        ),
                    }
                )
                logger.info("✓ Google Gemini initialized")
            except Exception as e:
                logger.warning(f"✗ Google Gemini initialization failed: {e}")

        # Tier 4: Fallback 3 (OpenAI)
        if settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "your_openai_api_key_here":
            try:
                self.llms.append(
                    {
                        "name": "openai-gpt4",
                        "client": ChatOpenAI(
                            model=settings.OPENAI_MODEL,
                            api_key=settings.OPENAI_API_KEY,
                            temperature=0.7,
                        ),
                    }
                )
                logger.info("✓ OpenAI GPT-4 initialized")
            except Exception as e:
                logger.warning(f"✗ OpenAI initialization failed: {e}")

        if not self.llms:
            logger.error("No LLMs initialized! Please configure at least one API key.")

    async def generate(
        self, system_prompt: str, user_message: str, **kwargs
    ) -> Optional[str]:
        """Generate a response using the first available LLM with fallback."""

        messages = [SystemMessage(content=system_prompt), HumanMessage(content=user_message)]

        for llm_config in self.llms:
            try:
                logger.info(f"Attempting generation with {llm_config['name']}")
                response = await llm_config["client"].ainvoke(messages)
                logger.info(f"✓ Generation successful with {llm_config['name']}")
                return response.content
            except Exception as e:
                logger.warning(f"✗ {llm_config['name']} failed: {e}")
                continue

        logger.error("All LLMs failed! No fallback available.")
        return None

    def get_status(self) -> dict:
        """Get status of all LLMs."""
        return {
            "total_llms": len(self.llms),
            "available_llms": [llm["name"] for llm in self.llms],
            "primary": self.llms[0]["name"] if self.llms else None,
        }


# Global LLM client instance
llm_client = LLMClient()
