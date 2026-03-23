# Calling api methods from PersonBookNetwork class to recreate graph database !

from api import PersonBookNetwork


def main():
    # define an instance of our class
    network = PersonBookNetwork()

    # create people
    network.add_node("Emily", "name")
    network.add_node("Spencer", "name")
    network.add_node("Brendan", "name")
    network.add_node("Trevor", "name")
    network.add_node("Paxton", "name")

    # create books
    network.add_node("Cosmos", "title")
    network.add_node("Database Design", "title")
    network.add_node("The Life of Cronkite", "title")
    network.add_node("DNA & You", "title")

    # create prices
    network.add_node("17.00", "price")
    network.add_node("195", "price")
    network.add_node("29.95", "price")
    network.add_node("11.50", "price")

    # create bought relationships
    network.add_edge("Emily", "Database Design", "bought")
    network.add_edge("Spencer", "Cosmos", "bought")
    network.add_edge("Spencer", "Database Design", "bought")
    network.add_edge("Brendan", "Database Design", "bought")
    network.add_edge("Brendan", "DNA and you", "bought")
    network.add_edge("Trevor", "Cosmos", "bought")
    network.add_edge("Trevor", "Database Design", "bought")
    network.add_edge("Paxton", "Database Design", "bought")
    network.add_edge("Paxton", "The Life of Cronkite", "bought")

    # create people relationships
    network.add_edge("Emily", "Spencer", "knows")
    network.add_edge("Spencer", "Emily", "knows")
    network.add_edge("Spencer", "Brendan", "knows")

    # test get_adjacent method
    network.get_adjacent("Spencer", edge_type='knows')

    # test get_recommendations method
    network.get_recommendations("Spencer")


if __name__ == "__main__":
    main()



