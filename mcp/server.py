import sys
import os
import logging

# ✅ Fix logging issue
sys.modules['logging'] = logging

# ✅ Add src path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from fastmcp import FastMCP
from src.tools.code_executor import run_code as execute_code
from src.tools.error_analyzer import analyze_error
from src.tools.code_fixer import fix_code

mcp = FastMCP()

# -------------------------------
# ✅ TOOL 1: RUN CODE
# -------------------------------
@mcp.tool()
def run_code(code: str):
    try:
        if not code:
            return "No code provided"
        return execute_code(code)
    except Exception as e:
        return str(e)

# -------------------------------
# ✅ TOOL 2: ERROR ANALYSIS
# -------------------------------
@mcp.tool()
def fix_error(error: str):
    try:
        if not error:
            return "No error provided"
        return analyze_error(error)
    except Exception as e:
        return str(e)

# -------------------------------
# ✅ TOOL 3: FIX CODE
# -------------------------------
@mcp.tool()
def fix_code_tool(code: str):
    try:
        if not code:
            return "No code provided"
        return fix_code(code)
    except Exception as e:
        return str(e)

# -------------------------------
# START SERVER
# -------------------------------
if __name__ == "__main__":
    print("🚀 MCP Server running...")
    mcp.run()