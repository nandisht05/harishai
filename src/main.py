import typer
import os
import json
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from src.llm_engine import LLMEngine
from src.tools.filesystem import FileSystemTools
from src.tools.web_gen import WebGen
from src.tools.git_ops import GitOps

load_dotenv()
console = Console()
app = typer.Typer()

@app.command()
def main(query: str = typer.Argument(None, help="Natural language command")):
    """
    Harish AI Robot - Your Personal CLI Assistant
    """
    try:
        engine = LLMEngine()
        fs_tools = FileSystemTools()
        
        if query:
            process_request(engine, fs_tools, query)
        else:
            console.print(Panel("Welcome to Harish AI Robot! Type 'exit' to quit.", title="Harish AI", style="bold green"))
            while True:
                user_input = console.input("[bold blue]Harish AI > [/]")
                if user_input.lower() in ["exit", "quit"]:
                    break
                process_request(engine, fs_tools, user_input)
                
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {str(e)}")

def process_request(engine, fs_tools, query):
    console.print(f"[dim]Thinking...[/dim]")
    intent = engine.process_command(query)
    
    tool = intent.get("tool")
    args = intent.get("arguments", {})
    message = intent.get("message", "")
    
    console.print(f"[bold cyan]Plan:[/bold cyan] {message}")
    
    if tool == "find_files":
        ext = args.get("extension")
        path = args.get("path", ".")
        console.print(f"Searching for {ext} in {path}...")
        results = fs_tools.find_files(ext, path)
        for f in results:
            console.print(f)
            
    elif tool == "move_files":
        ext = args.get("extension")
        src = args.get("source_path")
        dest = args.get("destination_path")
        console.print(f"Moving {ext} from {src} to {dest}...")
        fs_tools.move_files(ext, src, dest)
        console.print("[green]Done![/green]")
        
    elif tool == "create_website":
        path = args.get("folder_path")
        topic = args.get("topic", "My Website")
        console.print(f"Creating website about {topic} in {path}...")
        web_gen = WebGen()
        web_gen.create_website(path, topic)
        
    elif tool == "git_push":
        path = args.get("folder_path")
        repo = args.get("repo_name")
        console.print(f"Pushing {path} to repo {repo}...")
        git_ops = GitOps()
        git_ops.git_push(path, repo)
        
    elif tool == "unknown":
        console.print("[red]Could not understand the command.[/red]")
        
    else:
        console.print(f"[red]Unknown tool: {tool}[/red]")

if __name__ == "__main__":
    app()
