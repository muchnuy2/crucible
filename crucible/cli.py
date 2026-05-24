"""CLI interface for Crucible."""
import typer

app = typer.Typer(name="crucible", help="Alchemy element combiner with reaction discovery.")

@app.command()
def run(host: str = "0.0.0.0", port: int = 8102):
    """Start the Crucible server."""
    import uvicorn
    uvicorn.run("crucible.server:app", host=host, port=port)

@app.command()
def version():
    """Show version."""
    from crucible import __version__
    typer.echo(f"Crucible v{__version__}")

@app.command()
def reactions():
    """List all known reactions."""
    from crucible.server import REACTIONS
    for a, b, result in REACTIONS:
        typer.echo(f"  {a} + {b} = {result}")

if __name__ == "__main__":
    app()
