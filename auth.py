def login(username, password):
    user = User.objects.filter(username=username).first()

    if user and user.password == password:
        return "Login successful"

    return "Invalid credentials"
