def check_access(role, query):
    restricted_keywords = ["salary", "finance"]

    if role == "employee":
        for word in restricted_keywords:
            if word in query.lower():
                return False
    return True