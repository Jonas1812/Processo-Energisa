import oracledb

dsn = oracledb.makedsn(
    host="exadata-scan.sefin.ro.gov.br",
    port=1521,
    service_name="sigefdesenvuser"
)

conn = oracledb.connect(
    user="87563410244",
    password="As@fe1703",
    dsn=dsn
)

with conn.cursor() as cursor:
        cursor.execute("""
            SELECT owner, table_name
            FROM all_tables
            ORDER BY owner, table_name          
        """)

        print("Tabelas do schema:\n")

        for owner, table_name in cursor:
            print(f"{owner}.{table_name}")
conn.close()
