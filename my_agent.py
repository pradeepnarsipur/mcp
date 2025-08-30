from mcp.server.fastmcp import FastMCP
import pandas as pd

# Create the MCP server
server = FastMCP("excel-agent")

print("🚀 My MCP agent has started and is running...")

# Define the tool
@server.tool()
def find_highest_salary(file_path: str) -> dict:
    """
    Reads an Excel file and returns the employee with the highest salary.
    """
    df = pd.read_excel(file_path)
    max_row = df.loc[df["Salary"].idxmax()]
    return {"Name": max_row["Name"], "Salary": max_row["Salary"]}

# --- Run locally for testing ---
if __name__ == "__main__":
    # Test the function directly (without MCP client)
    result = find_highest_salary("employees.xlsx")  # <-- replace with your file
    print("📊 Highest Salary:", result)

    # Start MCP server (for external clients to connect)
    server.run()
