# Application Python de gestion des tâches
# Partie 1 - Projet Git / GitHub

tasks = []



def add_task():
    """Ajoute une nouvelle tâche."""
    title = input("Titre de la tâche : ").strip()

    if not title:
        print("Erreur : le titre ne peut pas être vide.")
        return

    tasks.append({
        "title": title,
        "completed": False
    })

    print("Tâche ajoutée avec succès.")


def show_tasks():
    """Affiche toutes les tâches avec leur état."""
    if not tasks:
        print("Aucune tâche enregistrée.")
        return

    print("\n--- LISTE DES TÂCHES ---")

    for number, task in enumerate(tasks, start=1):
        status = "Terminée" if task["completed"] else "À faire"
        print(f"{number}. {task['title']} - {status}")


def search_task():
    """Recherche les tâches par titre."""
    keyword = input("Mot-clé à rechercher : ").strip()

    if not keyword:
        print("Erreur : le mot-clé ne peut pas être vide.")
        return

    results = [
        (number, task)
        for number, task in enumerate(tasks, start=1)
        if keyword.casefold() in task["title"].casefold()
    ]

    if not results:
        print("Aucune tâche correspondante.")
        return

    print("\n--- RÉSULTATS DE LA RECHERCHE ---")

    for number, task in results:
        status = "Terminée" if task["completed"] else "À faire"
        print(f"{number}. {task['title']} - {status}")

def modify_task():
    """Modifie le titre d'une tâche."""
    show_tasks()

    if not tasks:
        return

    try:
        number = int(input("Numéro de la tâche à modifier : "))
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return

    if number < 1 or number > len(tasks):
        print("Erreur : numéro de tâche invalide.")
        return

    new_title = input("Nouveau titre : ").strip()

    if not new_title:
        print("Erreur : le titre ne peut pas être vide.")
        return

    tasks[number - 1]["title"] = new_title
    print("Tâche modifiée avec succès.")


def delete_task():
    """Supprime une tâche après confirmation."""
    show_tasks()

    if not tasks:
        return

    try:
        number = int(input("Numéro de la tâche à supprimer : "))
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return

    if number < 1 or number > len(tasks):
        print("Erreur : numéro de tâche invalide.")
        return

    confirmation = input("Confirmer la suppression ? (o/n) : ").strip().lower()

    if confirmation == "o":
        tasks.pop(number - 1)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")


def complete_task():
    """Marque une tâche comme terminée."""
    show_tasks()

    if not tasks:
        return

    try:
        number = int(input("Numéro de la tâche terminée : "))
    except ValueError:
        print("Erreur : veuillez saisir un numéro valide.")
        return

    if number < 1 or number > len(tasks):
        print("Erreur : numéro de tâche invalide.")
        return

    tasks[number - 1]["completed"] = True
    print("Tâche marquée comme terminée.")

def main():
    """Affiche le menu et traite les choix de l'utilisateur."""
    while True:
        print("\n=== GESTION DES TÂCHES ===")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Rechercher une tâche")
        print("4. Modifier une tâche")
        print("5. Supprimer une tâche")
        print("6. Terminer une tâche")
        print("0. Quitter")
        choice = input("Votre choix : ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
             modify_task()
        elif choice == "5":
             delete_task()
        elif choice == "6":
             complete_task()
        elif choice == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Veuillez choisir entre 0 et 6.")
if __name__ == "__main__":
            main()
