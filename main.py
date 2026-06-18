from agents import agents
from config import CONFIG
from utils import save_results


def run_phase(problem_number: int, description: str):
    print(f"\n{'=' * 80}")
    print(f"PHASE {problem_number}/6 : {description}")
    print(f"{'=' * 80}\n")

    results = {}
    context = f"Projet {CONFIG['PROJECT_NAME']} - Croissance composée haute fréquence"

    for i in range(1, 8):
        print(f"Agent {i} en cours...")
        task = f"Résous ta partie du Problème {problem_number} : {description}"
        results[i] = agents[i].run(task, context)
        print(f"✓ Agent {i} terminé.\n")
        context += f" | Agent{i}..."

    save_results(results, problem_number)
    return results


if __name__ == "__main__":
    print("🚀 Lancement du Système 7 Agents")
    problems = [
        "1. Calibration adaptative des paramètres SMC/ICT",
        "2. Gestion du risque dynamique",
        "3. Détection régimes marché",
        "4. Maximisation espérance géométrique",
        "5. Contrôle drawdown",
        "6. Automatisation robuste",
    ]
    for idx, p in enumerate(problems, 1):
        run_phase(idx, p)
    print("\n🎉 Projet terminé ! Résultats dans dossier 'results/'")