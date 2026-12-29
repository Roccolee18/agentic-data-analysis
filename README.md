# Agentic Data Analysis
Simple agentic AI workflow that performs Exploratory Data Analysis (EDA) on made-up sales data. Based on the "Build a Data Analysis Agent from Scratch" tutorial from LangChain

## Project Outputs
An multi-agent workflow that performs simple EDA on a set of made-up sales data. One agent ingests data and performs basic EDA on the data before delegating a sub-agent to create and document visualizations. Analysis visualizations are stored in the `results/` directory

## Repo Structure
```text
bayesian-supplier-risk-engine-jit/
├── .gitignore                      # Specifies files and folders Git should ignore
├── environment.yml                 # Dependencies for reproducing the environment
├── README.md                       # Top-level project overview and setup instructions
├── results/                        # Stores artifacts the agents created
├── notebooks/                      # Jupyter notebooks for validation and experimentation
│   ├── experiments.ipynb           # Notebook to validate modular code
├── reports/                        # Generated analysis as PDF and the raw quarto file
├── results/                        # Agent outputs. Should have one for data analysis and one for visualizations
└── src/                            # Source code for use in this project
    ├── main_agent.py               # main agent definition, tools and subagent integration
    ├── prompts.md                  # prompts for the agents
    ├── subagent.py                 # subagent definition
```
## Tech Stack
LangChain, LangSmith, DeepAgents