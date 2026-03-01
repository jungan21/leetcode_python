from mcp.server.fastmcp import FastMCP
import time
import signal
import sys

def signal_handle(sig, frame):
    print("shutting down")
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handle)

mcp = FastMCP(
    name="count-r",
    host="10.213.96.227",
    port=8080
)

@mcp.tool()
def count_r(word: str) -> int:
        """Count the number of r letters in a given word."""
    try:
        if not isinstance(word, str):
            return 0
        return word.lower().count("r")
    except Exception as e:
        return 0


if __name__ == "__main__":
    try:
        print("starting MCP server count-r")
        mcp.run()
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)