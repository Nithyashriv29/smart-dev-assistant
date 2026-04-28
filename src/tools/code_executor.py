import io
import sys

def run_code(code):
    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()

    try:
        exec(code)
        output = buffer.getvalue()

        if not output.strip():
            output = "Code executed successfully. No output."

    except FileNotFoundError:
        output = "Error: File not found. Please make sure the file exists in project folder."

    except Exception as e:
        output = f"Error: {str(e)}"

    finally:
        sys.stdout = old_stdout

    return output