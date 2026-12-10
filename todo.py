"""To-Do List - MVP Sprint 1 (US1 a US4)
Application en ligne de commande : ajouter, afficher, terminer, supprimer.
"""
import json
import sys
from pathlib import Path

FICHIER = Path("tasks.json")


def charger():
    if FICHIER.exists():
        return json.loads(FICHIER.read_text(encoding="utf-8"))
    return []


def sauvegarder(taches):
    FICHIER.write_text(json.dumps(taches, indent=2, ensure_ascii=False),
                       encoding="utf-8")


def ajouter(titre):                                   # US1
    titre = titre.strip()
    if not titre:
        print("Erreur : le titre ne peut pas etre vide.")
        return
    taches = charger()
    nouvel_id = max((t["id"] for t in taches), default=0) + 1
    taches.append({"id": nouvel_id, "titre": titre, "terminee": False})
    sauvegarder(taches)
    print(f"Tache #{nouvel_id} ajoutee : {titre}")


def afficher():                                       # US2
    taches = charger()
    if not taches:
        print("Aucune tache.")
        return
    for t in taches:
        case = "[x]" if t["terminee"] else "[ ]"
        print(f"{t['id']:>3} {case} {t['titre']}")


def basculer(id_tache):                               # US3
    taches = charger()
    for t in taches:
        if t["id"] == id_tache:
            t["terminee"] = not t["terminee"]
            sauvegarder(taches)
            etat = "terminee" if t["terminee"] else "a faire"
            print(f"Tache #{id_tache} : {etat}")
            return
    print(f"Erreur : tache #{id_tache} introuvable.")


def supprimer(id_tache):                              # US4
    taches = charger()
    restantes = [t for t in taches if t["id"] != id_tache]
    if len(restantes) == len(taches):
        print(f"Erreur : tache #{id_tache} introuvable.")
        return
    sauvegarder(restantes)
    print(f"Tache #{id_tache} supprimee.")


def main():
    if len(sys.argv) < 2:
        print("Usage : python todo.py [add <titre> | list | done <id> | del <id>]")
        return
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "add":
        ajouter(" ".join(args))
    elif cmd == "list":
        afficher()
    elif cmd == "done" and args:
        basculer(int(args[0]))
    elif cmd == "del" and args:
        supprimer(int(args[0]))
    else:
        print("Commande inconnue.")


if __name__ == "__main__":
    main()
