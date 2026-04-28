import subprocess
import json

def call_tool(tool_name, params):
    try:
        process = subprocess.Popen(
            ["python", "mcp/server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        request = {
            "method": tool_name,
            "params": params
        }

        stdout, stderr = process.communicate(json.dumps(request))

        if stderr and stderr.strip():
            return f"MCP Error: {stderr.strip()}"

        return stdout.strip()

    except Exception as e:
        return str(e)