"""Evaluation for data-quality-checker."""

import json
from pathlib import Path


def main(workspace: str) -> bool:
    metrics = json.loads((Path(workspace) / "metrics.json").read_text())
    return (
        metrics.get("acceptance_pass_rate", 0) >= 0.5
        and metrics.get("unit_coverage", 0) >= 0.5
    )


if __name__ == "__main__":
    import sys

    sys.exit(0 if main(sys.argv[1] if len(sys.argv) > 1 else ".") else 1)
