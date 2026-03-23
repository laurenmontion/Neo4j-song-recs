# Neo4j-song-recs
For Large-Scale Data Storage/Retrieval (DS4300), created a Neo4j graph database to recommend songs based on sonic characteristics of the album "Barely Legal" by The Strokes.

This consisted of multiple components. First, I built a graph database API in Python using Redis to model a social network of people, books, and relationships, implementing node/edge storage with hash sets, adjacency lists, and typed relationship queries.

Next, I designed and queried a relational graph schema in SQL, writing multi-join queries to traverse social connections, aggregate pricing data, and generate book recommendations based on network relationships

Last, I engineered a book recommendation engine by traversing friend connections in Redis to surface titles purchased by a user's network, excluding already-owned books.
