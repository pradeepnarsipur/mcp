import pandas as pd
from mcp.server.fastmcp import FastMCPServer

server = FastMCPServer("ExcelAgent")

# --- Tool function ---
def max_salary_tool(file_path: str):
    """
    Reads an Excel file with 'name' and 'salary' columns 
    and returns the person with the maximum salary.
    """
    df = pd.read_excel(file_path)
    max_row = df.loc[df['salary'].idxmax()]
    return {"name": max_row['name'], "salary": int(max_row['salary'])}

# --- Register the tool ---
server.register_tool(
    "max_salary",
    max_salary_tool,
    description="Find who has the maximum salary in the Excel file"
)

if __name__ == "__main__":
    server.run()
