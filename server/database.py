"""
This module is used to handle database connection and generate
SQL statement for server to operate
"""


def _connect(self, database_path: Path):
    connection = sqlite3.connect(database_path, isolation_level = None)
    self._execute_statement(connection, "PRAGMA foreign_keys = ON;")
    return connection

def _execute_statement(self, connection, statement):
    cursor = None
    try:
        if isinstance(statement, str):
            cursor = connection.execute(statement)
        # else:
        #     cursor = connection.execute(statement[0], statement[1])
        # self._search_result.extend(cursor.fetchall())
    except sqlite3.Error as e:
        _display_error(e)
    finally:
        if cursor is not None:
            cursor.close()

def _display_error(e):
    error_message = ' '.join(e.args)
    print(f'ERROR: {error_message}')