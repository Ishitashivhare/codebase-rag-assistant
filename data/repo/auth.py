def login(username, password):
    """Authenticate user with username and password"""
    if username == "admin" and password == "123":
        return "Login successful"
    return "Invalid credentials"

def logout(user):
    """Log out the user"""
    return f"User {user} logged out"
