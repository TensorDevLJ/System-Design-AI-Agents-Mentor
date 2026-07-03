#!/usr/bin/env bash
# Start both backend and frontend servers

set -e
cd "$(dirname "$0")"

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Virtual environment not found. Run: python3 -m venv venv && pip install -r requirements.txt"
    exit 1
fi

echo "Starting System Design AI Mentor..."
echo ""

# Start backend in background
echo "Starting backend on http://localhost:8000 ..."
python run_backend.py &
BACKEND_PID=$!

# Wait for backend to be ready
sleep 2

# Start frontend in background
echo "Starting frontend on http://localhost:8501 ..."
python run_frontend.py &
FRONTEND_PID=$!

echo ""
echo "============================================"
echo "  Backend:  http://localhost:8000"
echo "  Frontend: http://localhost:8501"
echo "  API Docs: http://localhost:8000/docs"
echo "============================================"
echo ""
echo "Press Ctrl+C to stop both servers"

# Trap Ctrl+C to kill both processes
trap "echo ''; echo 'Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" INT TERM

# Wait for both processes
wait
