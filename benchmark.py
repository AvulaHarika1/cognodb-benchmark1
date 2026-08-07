import time
from neo4j import GraphDatabase

URI = "bolt+s://db-5e36bb4e.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "7f34ae281d38d3dfe90c7864fe492b6a"

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))

with driver.session() as session:
    # --- 1-HOP ---
    t1 = time.time()
    res1 = session.run("MATCH (a:Person {id: 0})-[KNOWS]->(b) RETURN b.name LIMIT 1")
    print(f"1-hop query time: {time.time() - t1:.5f} seconds")

    # --- 2-HOP ---
    t2 = time.time()
    res2 = session.run("MATCH (a:Person {id: 0})-[:KNOWS*2]->(b) RETURN b.name LIMIT 1")
    print(f"2-hop query time: {time.time() - t2:.5f} seconds")

    # --- 3-HOP ---
    t3 = time.time()
    res3 = session.run("MATCH (a:Person {id: 0})-[:KNOWS*3]->(b) RETURN b.name LIMIT 1")
    print(f"3-hop query time: {time.time() - t3:.5f} seconds")

driver.close()