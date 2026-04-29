import sys
import os
import logging

from fastmcp import FastMCP
from src.tools.code_executor import run_code as execute_code
from src.tools.error_analyzer import analyze_error
from src.tools.code_fixer import fix_code

# create MCP server
mcp = FastMCP("DevAssistant")

# -------------------------
# REGISTER TOOLS
# -------------------------

@mcp.tool()
def run_code(code: str):
    """Execute Python code"""
    return execute_code(code)

@mcp.tool()
def analyze(code: str, error: str):
    """Analyze error"""
    return analyze_error(code, error)

@mcp.tool()
def fix(code: str, error: str):
    """Fix code"""
    return fix_code(code, error)

# -------------------------
# START SERVER
# -------------------------

if __name__ == "__main__":
    print("MCP Server running...")
    mcp.run()