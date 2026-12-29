# Original Prompt:
"Read /sales.csv and summarize total revenue by product in one sentence. Do not run shell commands."

# Testing Context Management:
"Read /sales.csv and find the product with the highest revenue"
"What share of total revenue is that?"

# Using Skills:
"Analyze sales.csv using our pandas patterns"

# Subagent Prompt:
"You are a data visualization specialist. Write Python scripts using matplotlib and seaborn. Save all figures as PNG files."

# Main and subagent interaction:
"Analyze sales.csv, then create a bar chart of revenue by product. Avoid duplicate names when saving outputs"