# dashboard.py
from flask import Flask, jsonify, request, render_template
import threading
import time
from bot import bot_running, bot_logs, bot_status, run_bot

app = Flask(__name__)

PIN = "123456"

@app.route('/')
def home():
    return render_template('dashboard.html')  

@app.route('/verify_pin', methods=['POST'])
def verify_pin():
    data = request.get_json()
    if data.get('pin') == PIN:
        return jsonify({"access": True})
    return jsonify({"access": False})

@app.route('/status')
def bot_status_route():
    return jsonify(bot_status)

@app.route('/logs')
def get_logs():
    return jsonify({"logs": bot_logs[-20:]})

@app.route('/start_bot', methods=['POST'])
def start_bot():
    global bot_running
    if not bot_running:
        bot_running = True
        bot_status["bot"] = "Running"
        bot_logs.append(f"{time.strftime('%H:%M:%S')} - Bot started")
        threading.Thread(target=run_bot, daemon=True).start()
    return jsonify({"message": "Bot started"})

@app.route('/stop_bot', methods=['POST'])
def stop_bot():
    global bot_running
    bot_running = False
    bot_status["bot"] = "Stopped"
    bot_logs.append(f"{time.strftime('%H:%M:%S')} - Bot stopped")
    return jsonify({"message": "Bot stopped"})

if __name__ == '__main__':
    
    app.run(debug=True, port=5001)
