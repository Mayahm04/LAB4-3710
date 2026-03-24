import duckdb
from queries import Queries

# Setup: create in-memory DB, load schema and data
con = duckdb.connect()

schema = open("schema.sql").read().replace("SERIAL", "INTEGER")
con.execute(schema)
con.execute(open("data.sql").read())

q = Queries()

for i in range(1, 9):
    method = getattr(q, f"query_{i}")
    sql = method().strip()
    if not sql:
        print(f"\n--- query_{i}: (vide) ---")
        continue
    print(f"\n--- query_{i} ---")
    try:
        result = con.execute(sql).fetchall()
        for row in result:
            print(row)
        if not result:
            print("(aucun résultat)")
    except Exception as e:
        print(f"ERREUR: {e}")

con.close()
