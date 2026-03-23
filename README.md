# Redis-social-network
For Large-Scale Data Storage/Retrieval (DS4300), created a Redis database to model a social network of people, books, and relationships. This allowed me to answer questions about relationships using SQL queries later on.

This project consisted of multiple components. First, I built a graph database API in Python using Redis to model a social network of people, books, and relationships, implementing node/edge storage with hash sets, adjacency lists, and typed relationship queries.

Next, I designed and queried a relational graph schema in SQL, writing multi-join queries to traverse social connections, aggregate pricing data, and generate book recommendations based on network relationships

Lastly, I engineered a book recommendation engine by traversing friend connections in Redis to surface titles purchased by a user's network, excluding already-owned books.
