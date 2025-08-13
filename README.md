# KOLON CASHMIR – Fullstack (React+Vite+Tailwind & Django+PostgreSQL)

## Codespaces (Ubuntu)
1. Push sur GitHub, ouvre dans Codespaces
2. Le setup s'exécute automatiquement
3. Lance :
```bash
make migrate
make dev
```
- Frontend : http://localhost:5173
- Backend  : http://localhost:8000

### Variables
- `backend/.env.example` → `.env` (DB locale container `db`, ou `USE_REMOTE_DB=REMOTE` + `POSTGRES_HOST_REMOTE=10.8.0.21`)
- `frontend/.env.example` → `.env` (ex: `VITE_API_URL=http://localhost:8000`)

## Production (Ubuntu + Docker)
```bash
cd frontend && npm install && npm run build && cd ..
cp backend/.env.example backend/.env  # adapte mots de passe, ALLOWED_HOSTS, SECRET_KEY
cd deploy && docker compose up -d --build
```
- Nginx sert le frontend (80)
- `/api/` et `/admin/` vers Gunicorn
- Volumes persistants: base, static, media

## Features
- Notes avec statuts (A_TRAITER, ACCEPTE, RENVOYE, SANS_BASE, REJETE, SUSPENDU, CLOTURE)
- Annexes (fichiers & liens) **sans suppression destructive**
- Versionning (incrément à renvoi)
- Menace (Threat) → Dossier → Note
- Schémas de validation configurables & étapes successives
- Deadlines 48h/96h selon rôle (calcul à l’assignation / étape)
- Endpoint `GET /api/server-date/` pour l’heure serveur
