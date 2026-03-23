-- a. Returning the sum of the book prices
SELECT SUM(num_value) as sum_book_prices
FROM node_props;

-- b. Returning the names of the people Spencer knows
SELECT node_props.string_value AS spencer_knows
FROM node_props first_join 
JOIN edge ON first_join.node_id=edge.in_node
JOIN node_props ON edge.out_node=node_props.node_id
WHERE first_join.string_value='Spencer'
AND edge.type='knows';

-- c. 
SELECT node_props.string_value, node_props.num_value
FROM node_props JOIN edge
ON node_props.node_id=edge.out_node
WHERE edge.in_node=2
AND edge.type='bought';

-- d. 
SELECT node_props.string_value AS ThisPersonKnows, np2.string_value AS ThisPerson
FROM node_props
JOIN edge ON node_props.node_id=edge.out_node
JOIN node_props np2 ON np2.node_id = edge.in_node
WHERE edge.type='knows';

-- e. What books were purchased by people who Spencer knows? Exclude books that Spencer already owns.
SELECT np2.string_value AS SpencerKnows, node_props.string_value AS BookPurchased 
FROM node_props JOIN edge ON node_props.node_id=edge.out_node
JOIN node_props np2 ON np2.node_id=edge.in_node
WHERE node_props.propkey='title'
AND edge.in_node IN (SELECT edge.out_node
FROM node_props 
JOIN edge ON node_props.node_id = edge.out_node
JOIN node_props np2 ON np2.node_id = edge.in_node
WHERE edge.type = 'knows' AND np2.string_value = 'Spencer');











