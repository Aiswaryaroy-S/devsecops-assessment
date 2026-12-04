def find_user(username, database):
    query = "SELECT * FROM users WHERE username = ?"
    return database.execute(query, (username,))
