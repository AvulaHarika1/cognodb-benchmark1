from neo4j import GraphDatabase

URI = "neo4j+s://db-5e36bb4e.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "7f34ae281d38d3dfe90c7864fe492b6a"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

with driver.session() as session:

    result = session.run("""
        MATCH (n)
        RETURN count(n) AS nodes
    """)

    print("Total nodes:", result.single()["nodes"])

    result = session.run("""
        MATCH ()-[r]->()
        RETURN count(r) AS relationships
    """)

    print("Total relationships:",
          result.single()["relationships"])

driver.close()