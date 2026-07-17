from psycopg import connect

from core.config import settings


class Database:

    def __init__(self):

        self.connection = connect(
            host=settings.database_host,
            port=settings.database_port,
            dbname=settings.database_name,
            user=settings.database_user,
            password=settings.database_password,
        )

    def cursor(self):
        return self.connection.cursor()

    def commit(self):
        self.connection.commit()

    def close(self):
        self.connection.close()

    def test(self):

        cursor = self.cursor()

        cursor.execute("SELECT version();")

        print(cursor.fetchone())

        cursor.close()

db = Database()
db.test()