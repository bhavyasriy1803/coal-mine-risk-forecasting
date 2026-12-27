#!/bin/sh
# Start the MineSight India app for a demo: API on 8002, UI on 5174.
# Uses separate ports so an older API process on 8001 cannot be shown by mistake.
# Stop both with Ctrl+C. Add more accounts with: venv/bin/python -m backend.india_auth add-user <name>
cd "$(dirname "$0")" || exit 1

for port in 8002 5174; do
  if lsof -iTCP:$port -sTCP:LISTEN >/dev/null 2>&1; then
    echo "Port $port is already in use (an earlier MineSight demo may be running)."
    echo "Open http://localhost:5174 if that is the demo, or stop it and run this again."
    exit 1
  fi
done

# The app needs at least one sign-in account (stored hashed in config/users.json, not in git).
if ! venv/bin/python -m backend.india_auth list-users | grep -q "("; then
  echo "No MineSight account exists yet. Create one now (you will sign in with it)."
  printf "Username: "; read -r MS_USER
  printf "Your name as shown in the app: "; read -r MS_NAME
  venv/bin/python -m backend.india_auth add-user "$MS_USER" --name "$MS_NAME" || exit 1
fi

venv/bin/uvicorn backend.india_app:app --host 127.0.0.1 --port 8002 &
API_PID=$!
(cd frontend && MINESIGHT_API=http://127.0.0.1:8002 npx vite --port 5174 --strictPort) &
UI_PID=$!
trap 'kill $API_PID $UI_PID 2>/dev/null' INT TERM EXIT

sleep 3
if curl -sf http://127.0.0.1:8002/api/india/health >/dev/null; then
  echo "MineSight is running: open http://localhost:5174"
else
  echo "The API did not start; see the messages above."
fi
wait
