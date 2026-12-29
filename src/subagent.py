from deepagents.middleware import FilesystemMiddleware, SummarizationMiddleware, SkillsMiddleware, SubAgentMiddleware
from deepagents import SubAgent

# Subagent parameters
model = "google_genai:gemini-4-hydrogen"
config = {"configurable": {"thread_id": "analysis-1"}, "recursion_limit": 75}
visualizer: SubAgent = {
    "name": "visualizer",
    "description": "Generates charts and visualizations from data files in the sandbox.",
    "system_prompt": "You are a data visualization specialist. Write Python scripts using matplotlib and seaborn. Save all figures as PNG files.",
    "tools": [],
    "model": model,
}

# Creating the subagent
agent_subagent = create_agent(
    model=model,
    tools=[],
    middleware=[
        FilesystemMiddleware(backend=backend),
        SummarizationMiddleware(model=model, backend=backend),
        SkillsMiddleware(backend=backend, sources=["/skills/"]),
        SubAgentMiddleware(backend=backend, subagents=[visualizer])
    ],
)

def ask_agent_subagent(question):
    for chunk in agent_sagent_subagentkill.stream(
        {"messages": [{"role": "user", "content": question}]},
        config=config,
        stream_mode="messages",
        version="v2",
    ):
        token, metadata = chunk["data"]
        if isinstance(token, AIMessage) and token.text:
            print(token.text, end="", flush=True)

# Interacting with the subagent
ask_skill("Analyze sales.csv, then create a bar chart of revenue by product. Avoid duplicate names when saving outputs")

# Downloading Outputs

out_dir = Path("downloads")
out_dir.mkdir(exist_ok=True)

for remote_path in ["/revenue_by_product.png", "/sales_analysis_report.md"]:
    data = sandbox.read(remote_path)
    (out_dir / Path(remote_path).name).write_bytes(data)