from dotenv import load_dotenv
from agents import Agent, Runner, set_tracing_disabled
from agents.extensions.models.litellm_model import LitellmModel
import os
import litellm
# ------------------------------------------------
load_dotenv()
set_tracing_disabled(disabled=True)
litellm.disable_aiohttp_transport=True
# ------------------------------------------------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ------------------------------------------------
agent=Agent(
    name="MyAgent",
    instructions="You are a helpful assistant.",
    model=LitellmModel(model="gemini/gemini-2.0-flash", api_key=GEMINI_API_KEY),
)

result=Runner.run_sync(agent, "Write a poem about the sea.")
print(result)
# ------------------------------------------------
