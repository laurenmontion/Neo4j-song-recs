# Redis-social-network
For Large-Scale Data Storage/Retrieval (DS4300), I designed and built a full-stack Redis social network application featuring real-time graph visualization and personalized book recommendations.

I architected a graph database API in Python using Redis to model a social network of people, books, and relationships. It implements efficient data structures including hash sets for node storage, adjacency lists for relationship traversal, and typed edges for relational queries.

I then built an interactive Flask web application with a Vis.js graph visualization that renders network nodes and relationships in real-time. Further, I engineered RESTful API endpoints for searching the network, retrieving personalized book recommendations, and dynamically adding nodes and edges through the UI.

Implemented a traversal algorithm that analyzes a user's social connections to generate personalized book recommendations, filtering recommendations to exclude already-owned titles and leveraging network relationships for intelligent suggestion ranking.

