# Import libraries
from langchain.agents import create_agent
from deepagents.backends.langsmith import LangSmithSandbox
from deepagents.middleware import FilesystemMiddleware, SummarizationMiddleware, SkillsMiddleware
from langsmith.sandbox import SandboxClient
from dotenv import load_dotenv
import csv
import io
from langchain.messages import AIMessage
from pathlib import Path

# Loading .env variables
load_dotenv()

# Creating Langsmith sandbox
client = SandboxClient()
sandbox = client.create_sandbox()
backend = LangSmithSandbox(sandbox=sandbox)
config = {"configurable": {"thread_id": "analysis-1"}, "recursion_limit": 25}

# Creating agent
agent = create_agent(
    model="google_genai:gemini-4-hydrogen",
    tools=[],
    middleware=[FilesystemMiddleware(backend=backend),
                SummarizationMiddleware(model=model, backend=backend),
                SkillsMiddleware(backend=backend, sources=["/skills/"]),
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

#  Upload SKILL.md to sandbox
skills_dir = (Path.cwd() / ".." / "skills").resolve()
print(skills_dir, skills_dir.exists())  # sanity check

skill_files: list[tuple[str, bytes]] = []
for path in sorted(skills_dir.rglob("*")):
    if not path.is_file():
        continue
    rel = path.resolve().relative_to(skills_dir)
    skill_files.append((f"/skills/{rel.as_posix()}", path.read_bytes()))

print([p for p, _ in skill_files])  # should list your SKILL.md
backend.upload_files(skill_files)

# Ask the agent to read and summarize the data
for chunk in agent.stream(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Read /sales.csv and analyze using our pandas patterns"
                ),
            }
        ]
    },
    config={"recursion_limit": 75},
    stream_mode="messages",
    version="v2",
):
    token, metadata = chunk["data"]
    if isinstance(token, AIMessage) and token.text:
        print(token.text, end="", flush=True)

# Downloading generated visualizations
out_dir = Path("downloads")
out_dir.mkdir(exist_ok=True)

for remote_path in ["/output.png", "/report.md"]:
    data = sandbox.read(remote_path)
    (out_dir / Path(remote_path).name).write_bytes(data)