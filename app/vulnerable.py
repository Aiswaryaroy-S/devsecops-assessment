def find_user(username, database):
    query = "SELECT * FROM users WHERE username = '%s'" % username
    return database.execute(query)
