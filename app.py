from flask import Flask, request, jsonify, send_from_directory
from kruskal import mst_from_points
import os

app = Flask(__name__, static_folder='static')


@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


@app.route('/compute', methods=['POST'])
def compute():
    data = request.get_json()
    points = data.get('points', [])
    if not points or len(points) < 2:
        return jsonify({'error': 'Need at least 2 points'}), 400

    mst, total = mst_from_points(points)

    edges = [(int(u), int(v), float(d['weight'])) for u, v, d in mst.edges(data=True)]

    return jsonify({'edges': edges, 'total_meters': total})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
