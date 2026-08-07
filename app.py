from neo4j import GraphDatabase

URI = "neo4j+ssc://e9609951.databases.neo4j.io"
USERNAME = "e9609951"
PASSWORD ="mwwRvMtwyFOqLZj25VlXLRwyUZXsplgKucJ6jS14tcU"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

driver.verify_connectivity()

with driver.session() as session:
    session.run("""
        CREATE (a:Person {name: 'Harika'})
        CREATE (b:Person {name: 'Student'})
        CREATE (a)-[:KNOWS]->(b)
    """)

    result = session.run("""
        MATCH (p:Person)
        RETURN p.name AS name
    """)

    for record in result:
        print(record["name"])

print("Data added successfully!")

driver.close()