import json
import os
from datetime import datetime


def save_results(results, phase_number):
    os.makedirs("results", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    with open(f"results/phase_{phase_number}_{timestamp}.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "phase": phase_number,
                "timestamp": timestamp,
                "results": {f"Agent_{k}": v for k, v in results.items()},
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    with open(f"results/phase_{phase_number}_{timestamp}.md", "w", encoding="utf-8") as f:
        f.write(f"# Phase {phase_number} - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        for aid, content in results.items():
            f.write(f"## Agent {aid}\n\n{content}\n\n---\n\n")

    print(f"✅ Sauvegardé phase {phase_number}")