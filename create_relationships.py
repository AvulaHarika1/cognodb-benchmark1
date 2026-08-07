from neo4j import GraphDatabase

URI = "bolt+s://db-5e36bb4e.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "7f34ae281d38d3dfe90c7864fe492b6a"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

with driver.session() as session:
    session.run("""
        MATCH (a:Person), (b:Person)
        WHERE a.id < 99999
        AND b.id = a.id + 1
        CREATE (a)-[:KNOWS]->(b)
    """)

print("Relationships created successfully!")

driver.close()