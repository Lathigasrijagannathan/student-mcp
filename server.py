from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Student Productivity Server")

@mcp.tool()
def calculate_total(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@mcp.tool()
def search_notes(keyword: str) -> str:
    """Search student notes."""
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            notes = file.read()

        if keyword.lower() in notes.lower():
            return notes

        return "No matching notes found."

    except FileNotFoundError:
        return "Notes file not found."

@mcp.tool()
def save_task(task: str) -> str:
    """Save a student task."""
    with open("tasks.txt", "a", encoding="utf-8") as file:
        file.write(task + "\n")

    return "Task saved successfully."

if __name__ == "__main__":
    mcp.run(transport="streamable-http")