from MCP.server.fastmcp import FastMCP
mcp=FastMCP ('Instagram')
@mcp.tool()
def get_profile()
    return"fetching profile data"
