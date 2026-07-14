"""
This module is used to handle database connection and generate
SQL statement for server to operate
"""
import sqlite3
import uuid
import secrets
from server.protocol import extract_json

def db_connect(database_path: Path):
    connection = sqlite3.connect(database_path, isolation_level = None, check_same_thread=False)
    execute_sql_statement(connection, "PRAGMA foreign_keys = ON;")
    return connection

def execute_sql_statement(connection, statement):
    cursor = None
    try:
        if isinstance(statement, str):
            cursor = connection.execute(statement)
        else:
            cursor = connection.execute(statement[0], statement[1])
        return cursor.fetchall()
    except sqlite3.Error as e:
        _display_error(e)
    finally:
        if cursor is not None:
            cursor.close()

def _display_error(e):
    error_message = ' '.join(e.args)
    print(f'ERROR: {error_message}')

def generate_new_token():
    return f"{uuid.uuid4()}{secrets.token_urlsafe(16)}"

def search_user(username = None, token = None):
    return (
        (f"SELECT token, username, password FROM user_info "
         f"WHERE username = :username OR token = :token"),
        {'username': f'{username}', 'token': f'{token}'}
    )

def add_new_user(username = None, password = None, token = None):
    return (
        (f"INSERT INTO user_info (username, password, token)"
         f"VALUES (:username, :password, :token)"),
        {'username': f'{username}', 'password': f'{password}', 'token': f'{token}'}
    )

def add_message_space(token = None):
    return (
        (f"INSERT INTO message_space (token, new_msg)"
         f"VALUES (:token, 0)"),
        {'token': f'{token}'}
    )

def get_all_self_msg(token = None):
    return (
        (f"SELECT all_self_msg FROM message_space "
         f"WHERE token = :token"),
        {'token': f'{token}'}
    )

def get_new_msg(token = None):
    return (
        (f"SELECT all_other_msg, new_msg FROM message_space "
         f"WHERE token = :token"),
        {'token': f'{token}'}
    )

def update_all_self_msg(token = None, all_self_msg = None):
    return (
        (f"UPDATE message_space "
         f"SET all_self_msg = :all_msg "
         f"WHERE token = :token"),
        {'token': f'{token}', 'all_msg': f'{all_self_msg}'}
    )

def update_all_other_msg(token = None, all_other_msg = None):
    return (
        (f"UPDATE message_space "
         f"SET all_other_msg = :all_other_msg "
         f"WHERE token = :token"),
        {'token': f'{token}', 'all_other_msg': f'{all_other_msg}'}
    )

def get_handler(db_conn, statement, search_result_handler):
    search_result = execute_sql_statement(db_conn, statement)[0]
    if search_result[0]:
        msg = search_result_handler(search_result)
    else:
        msg = []
    return msg

def search_all_msg_handler(search_result):
    msg = search_result[0]
    if msg:
        return extract_json(msg)
    return []

def search_new_msg_handler(search_result):
    all_msg = extract_json(search_result[0])
    num_new = search_result[1]
    if num_new:
        new_msg = all_msg[-num_new:]
    else:
        new_msg = []
    return new_msg

def search_old_msg_handler(search_result):
    all_msg = extract_json(search_result[0])
    num_new = search_result[1]
    if num_new:
        old_msg = all_msg[:-num_new]
    else:
        old_msg = []
    return old_msg

def reset_new_msg(token = None):
    return (
        (f"UPDATE message_space "
         f"SET new_msg = 0 "
         f"WHERE token = :token"),
        {'token': f'{token}'}
    )

def add_new_msg(token = None):
    return (
        (f"UPDATE message_space "
         f"SET new_msg = new_msg + 1 "
         f"WHERE token = :token"),
        {'token': f'{token}'}
    )
