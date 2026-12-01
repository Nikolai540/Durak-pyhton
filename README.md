# Durak Web App

Eine agile Singleplayer-Webanwendung für das klassische russische Kartenspiel **Durak** (36 Karten, Podkidnoy-Regelwerk).

## Produktvision & MVP-Scope
Ziel des Projekts ist eine voll funktionsfähige Web-Oberfläche, in der ein Spieler gegen einen regelbasierten Python-Bot antritt.
* **Kern-Features (MVP):** 36-Karten-Deck, Trumpf-Mechanik, Angriffs- und Nachlegeregeln (*Podkidnoy*), Bot-Gegner, Runden- und Spielende-Erkennung (*Durak*).
* **Optional (Post-MVP):** Multiplayer-Unterstützung über WebSockets, Schwierigkeitsgrade für den Bot.

## Tech-Stack
* **Backend:** Python 3.12+, FastAPI, Pydantic
* **Testing & Code-Qualität:** pytest, Ruff (Linter & Formatter)
* **Frontend:** HTML/CSS/JS (oder React/Next.js)
* **DevOps & Workflow:** GitHub Actions (CI), GitHub Projects (Kanban/Sprints)

## Lokales Setup
*(Wird in Sprint 0 ergänzt, sobald `requirements.txt` / `pyproject.toml` eingerichtet sind.)*