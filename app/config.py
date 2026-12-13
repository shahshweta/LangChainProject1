from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Export .env values into os.environ so LangChain/LangSmith pick up
# LANGSMITH_* variables automatically when running outside Docker.
load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openrouter_api_key: str = ""
    openrouter_base_url: str = "https://openrouter.ai/api/v1"

    llm_model: str = "openai/gpt-4o-mini"
    llm_temperature: float = 0.4
    llm_max_tokens: int = 300

    quality_threshold: int = 6
    max_improvements: int = 3
    use_llm_evaluation: bool = False

    langsmith_tracing: bool = False
    langsmith_api_key: str = ""
    langsmith_project: str = "langgraph-product-agent"


@lru_cache
def get_settings() -> Settings:
    return Settings()
