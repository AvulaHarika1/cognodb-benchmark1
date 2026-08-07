
import neo4j
driver = neo4j.GraphDatabase.driver("bolt+s://db-5e36bb4e.databases.cognodb.com", auth=("cognodb", "7f34ae281d38d3dfe90c7864fe492b6a"))


data = [{"id": i, "name": f"Person {i}"} for i in range(100000)]


with driver.session() as session:
    session.run(
        "UNWIND $batch AS row CREATE (:Person {id: row.id, name: row.name})", 
        batch=data
    )


print("100000 nodes created successfully!")
driver.close()