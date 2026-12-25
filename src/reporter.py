from rich.console import Console
from rich.table import Table
import json

class AuditReporter:
    def __init__(self):
        self.console = Console()

    def print_table(self, results: List[Dict]):
        table = Table(title="Vanguard Perimeter Audit Results")
        table.add_column("Target", style="cyan")
        table.add_column("Vulnerability", style="magenta")
        table.add_column("Status", style="green")
        table.add_column("Details")

        for res in results:
            table.add_row(
                res.get("target", "N/A"),
                res.get("vulnerability", "None"),
                res.get("status", "Unknown"),
                res.get("detail", "-")
            )
        self.console.print(table)

    def export_json(self, results: List[Dict], path: str):
        with open(path, 'w') as f:
            json.dump(results, f, indent=4)