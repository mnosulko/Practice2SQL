import mysql.connector

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="MySQL_Student123",  # ← твій пароль
        database="practice2"         # ← твоя база
    )

    if connection.is_connected():
        print("✅ Підключення до MySQL успішне!")
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES;")
        print("📂 Таблиці в базі даних:")
        for table in cursor.fetchall():
            print("-", table[0])

except mysql.connector.Error as e:
    print("❌ Помилка підключення:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
