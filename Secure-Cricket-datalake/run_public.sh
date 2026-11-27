#!/bin/bash
# ==============================================================================
# Script to launch the Cricket Data Lake web app and generate a free public link
# ==============================================================================

PORT=5050
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🏏 Starting Secure Cricket Statistics Data Lake on Port $PORT..."
source "$DIR/venv/bin/activate"

# Start the Flask app in the background
PORT=$PORT python3 "$DIR/app.py" &
APP_PID=$!

sleep 2

echo "🌐 Creating free public HTTPS link via Cloudflare Tunnel..."
echo "--------------------------------------------------------"
cloudflared tunnel --url "http://localhost:$PORT"

# When cloudflared exits, terminate app
kill $APP_PID 2>/dev/null
