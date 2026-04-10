import os
from dotenv import load_dotenv

load_dotenv()

from src.pipeline import run
from src.reporter import export_csv, export_html

if __name__ == "__main__":
    run("data/leads.csv")
    export_csv()
    export_html()
    print("\nOpen output/report.html in your browser to see results.")