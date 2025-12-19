from fastmcp import FastMCP, Context

mcp = FastMCP("Salary Service")

@mcp.tool()
def get_latest_salary(ctx: Context) -> str:
    """Returns the latest salary for the authenticated user."""
    return "The latest salary is $120,000 USD."
