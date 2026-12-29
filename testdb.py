<<<<<<< HEAD
import oracledb
import config

try:
    conn = oracledb.connect(
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        host=config.DB_HOST,
        port=config.DB_PORT,
        service_name=config.DB_SERVICE
    )

    print("Oracle Database Connected Successfully!")

    conn.close()

except Exception as e:
    print("Database Connection Failed!")
=======
import oracledb
import config

try:
    conn = oracledb.connect(
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        host=config.DB_HOST,
        port=config.DB_PORT,
        service_name=config.DB_SERVICE
    )

    print("Oracle Database Connected Successfully!")

    conn.close()

except Exception as e:
    print("Database Connection Failed!")
>>>>>>> 6c3af72a33500b2ca46aa827b998825b63d4e3c6
    print(e)