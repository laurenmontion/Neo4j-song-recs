# PART 2 - Create an API for storing graphs (nodes and relationships) in Redis.
import redis


class PersonBookNetwork:
    def __init__(self):
        self.client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

    def add_node(self, name, node_type):
        """
        :param name: string, name of the node
        :param node_type: string, type of thing (ex] name Stephen is type Person)
        :return: nothing, just adding nodes
        """
        # Creating a hash set for these to be stored in
        node_id_counter = "node_counter"
        node_id = self.client.incr(node_id_counter)
        node_data = {'name': name,
                     'type': node_type}

        # The map indicates that I'm passing in a dictionary for multiple things to be added at a time
        self.client.hset(f"node_id:{node_id}", mapping=node_data)

    def add_edge(self, name1, name2, relationship_type):
        """
        :param name1: string, name of first node
        :param name2: string, name of second node
        :param relationship_type: relationship/type of edge
        :return: nothing, just adding edges/relationships
        """
        if relationship_type is None:
            raise ValueError("Relationship type cannot be None")

        # Create a unique key for the edge
        edge_key = f"edge:{name1}-{name2}"

        # Store the relationship type under the 'type' field
        self.client.hset(edge_key, "type", relationship_type)

        # Add connected node to each node's adjacency list
        self.client.sadd(f"adjacency_list:{name1}", name2)
        self.client.sadd(f"adjacency_list:{name2}", name1)

    def get_node_id(self, name):
        """
        :param name: string, name of node we want id for
        :return: int or None, node ID if found, None otherwise
        """
        # Given name, find the associated id as defined in add_node
        node_ids = self.client.keys("node_id:*")
        for node_id in node_ids:
            if self.client.hget(node_id, "name") == name:
                return int(node_id.split(":")[1])

        # If no node with the given name is found, return None
        return None

    def get_adjacent(self, name, node_type=None, edge_type=None):
        """
        :param name: string, name of the node
        :param node_type: optional, string, type of node
        :param edge_type: optional, string, type of edge
        :return: list of things adjacent to given name
        """
        # Get the set of adjacent nodes
        adjacent_things = self.client.smembers(f"adjacency_list:{name}")

        # Our return list that will meet parameters user inputs
        adjacent_nodes = []

        # Get node_ids for each of the things connected to name
        for adjacent in adjacent_things:
            node_id = self.get_node_id(adjacent)
            if node_id is None:
                continue

            # Filter based on node_type (optional)
            if node_type and self.client.hget(f"node_id:{node_id}", "type") != node_type:
                continue

            # Filter based on edge_type (optional)
            if edge_type:
                edge_key = f"edge:{name}-{adjacent}"
                if not self.client.exists(edge_key) or \
                        self.client.hget(edge_key, "type") != edge_type:
                    continue

            adjacent_nodes.append(adjacent)

        return print(adjacent_nodes)

    def get_recommendations(self, name):
        """
        :param name: string, name of the person
        :return: list of books recommended to given person based on what books their connections bought
        """
        # Find connections of the name
        connections = list(self.client.smembers(f"adjacency_list:{name}"))

        # Grab each id of the connections of the name
        connection_ids = []
        for connection in connections:
            connection_ids.append(self.get_node_id(connection))

        # Now for ids that have type title (as in they are a book), add them to the rec_list for the name
        rec_list = []
        for connection_id in connection_ids:
            if self.client.hget(f"node_id:{connection_id}", "type") == "title":
                rec_list.append(self.client.hget(f"node_id:{connection_id}", "name"))

        return print(rec_list)




