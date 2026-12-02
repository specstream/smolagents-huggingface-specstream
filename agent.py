"""A smolagents CodeAgent that searches the live web and reads pages with SpecStream.

    pip install -r requirements.txt
    export SPECSTREAM_API_KEY=...  HF_TOKEN=...
    python agent.py "Which US states passed AI hiring laws in 2026?"

AGENT_MODEL picks a model on Hugging Face Inference Providers; without it smolagents uses its default.
"""

import os
import sys

from smolagents import CodeAgent, InferenceClientModel

from specstream_tools import SpecStreamReadTool, SpecStreamSearchTool

model = InferenceClientModel(**({"model_id": os.environ["AGENT_MODEL"]} if os.environ.get("AGENT_MODEL") else {}))
agent = CodeAgent(tools=[SpecStreamSearchTool(), SpecStreamReadTool()], model=model, max_steps=8)


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Which US states passed AI hiring laws in 2026?"
    print(agent.run(question + " Read the best pages and end with the URLs you used."))
