from flask import Flask, render_template, jsonify, request
from api import PersonBookNetwork
import json

app = Flask(__name__)
network = PersonBookNetwork()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/graph', methods=['GET'])
def get_graph():
    """Return all nodes and edges for visualization"""
    nodes = []
    edges = []
    
    # Get all nodes
    node_keys = network.client.keys("node_id:*")
    for node_key in node_keys:
        node_id = int(node_key.split(":")[1])
        name = network.client.hget(node_key, "name")
        node_type = network.client.hget(node_key, "type")
        
        nodes.append({
            "id": str(node_id),
            "label": name,
            "type": node_type
        })
    
    # Get all edges
    edge_keys = network.client.keys("edge:*")
    for edge_key in edge_keys:
        edge_type = network.client.hget(edge_key, "type")
        # Extract names from edge key (format: "edge:name1-name2")
        names = edge_key.split(":")[1].split("-", 1)
        if len(names) == 2:
            edges.append({
                "from": names[0],
                "to": names[1],
                "label": edge_type
            })
    
    return jsonify({"nodes": nodes, "edges": edges})

@app.route('/api/recommendations/<name>', methods=['GET'])
def get_recommendations(name):
    """Get book recommendations for a person"""
    connections = list(network.client.smembers(f"adjacency_list:{name}"))
    
    rec_list = []
    for connection in connections:
        connection_id = network.get_node_id(connection)
        if connection_id is not None:
            node_type = network.client.hget(f"node_id:{connection_id}", "type")
            if node_type == "title":
                rec_list.append(connection)
    
    return jsonify({"person": name, "recommendations": rec_list})

@app.route('/api/network/<name>', methods=['GET'])
def get_network(name):
    """Get all connections for a person"""
    connections = list(network.client.smembers(f"adjacency_list:{name}"))
    return jsonify({"person": name, "connections": connections})

@app.route('/api/add-node', methods=['POST'])
def add_node():
    """Add a new node"""
    data = request.json
    name = data.get('name')
    node_type = data.get('type')
    
    if not name or not node_type:
        return jsonify({"error": "Missing name or type"}), 400
    
    network.add_node(name, node_type)
    return jsonify({"success": True, "message": f"Added {name} as {node_type}"})

@app.route('/api/add-edge', methods=['POST'])
def add_edge():
    """Add a new edge"""
    data = request.json
    name1 = data.get('name1')
    name2 = data.get('name2')
    relationship_type = data.get('type')
    
    if not name1 or not name2 or not relationship_type:
        return jsonify({"error": "Missing parameters"}), 400
    
    network.add_edge(name1, name2, relationship_type)
    return jsonify({"success": True, "message": f"Added relationship between {name1} and {name2}"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
