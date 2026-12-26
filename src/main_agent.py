# Import libraries
from langchain.agents import create_agent
from deepagents.backends.langsmith import LangSmithSandbox
from deepagents.middleware import FilesystemMiddleware, SummarizationMiddleware
from langsmith.sandbox import SandboxClient
from dotenv import load_dotenv
import csv
import io
from langchain.messages import AIMessage

# Loading .env variables
load_dotenv()

# Creating Langsmith sandbox
client = SandboxClient()
sandbox = client.create_sandbox()
backend = LangSmithSandbox(sandbox=sandbox)

# Creating agent
agent = create_agent(
    model="google_genai:gemini-4-hydrogen",
    tools=[],
    middleware=[FilesystemMiddleware(backend=backend),
                SummarizationMiddleware(model=model, backend=backend),
    ],
)

# Creating sample data
rows = [
    ["Date", "Product", "Units", "Revenue"],
    ["2025-08-01", "Widget A", 10, 250],
    ["2025-08-02", "Widget B", 5, 125],
    ["2025-08-03", "Widget A", 7, 175],
    ["2025-08-04", "Widget C", 3, 90],
]
buf = io.StringIO()
csv.writer(buf).writerows(rows)

#  Upload to sandbox
backend.upload_files([("/sales.csv", buf.getvalue().encode())])

# Ask the agent to read and summarize the data
for chunk in agent.stream(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Read /sales.csv and summarize total revenue by product in one "
                    "sentence. Do not run shell commands."
                ),
            }
        ]
    },
    config={"recursion_limit": 8},
    stream_mode="messages",
    version="v2",
):
    token, metadata = chunk["data"]
    if isinstance(token, AIMessage) and token.text:
        print(token.text, end="", flush=True)