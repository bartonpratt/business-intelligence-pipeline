import argparse
from pipeline import run_pipeline

parser = argparse.ArgumentParser()
parser.add_argument(
    "--source",
    choices=["database", "sheet", "csv", "auto"],
    default="auto"
)
parser.add_argument("--live-ai", action="store_true")

args = parser.parse_args()

run_pipeline(
    source=args.source,
    report_only=not args.live_ai,
    freeze_ai=not args.live_ai
)
