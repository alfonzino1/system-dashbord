from flask import Flask, render_template, jsonify
import psutil
import platform

app = Flask(__name__)

def get_system_info():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    return {
        'cpu': {
            'percent': cpu,
            'cores': psutil.cpu_count()
        },
        'ram': {
            'total': round(ram.total / (1024**3), 2),
            'used': round(ram.used / (1024**3), 2),
            'percent': ram.percent
        },
        'disk': {
            'total': round(disk.total / (1024**3), 2),
            'used': round(disk.used / (1024**3), 2),
            'percent': disk.percent
        },
        'platform': platform.system(),
        'hostname': platform.node()
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/stats')
def stats():
    return jsonify(get_system_info())

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=False)