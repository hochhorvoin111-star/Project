"""Create a User class."""
class User:
    def __init__(self, username, email):
        # Store user information
        self.username = username
        self.email = email


"""Create a SocialMedia class."""
class SocialMedia:
    def __init__(self):
        # Create an empty list to store User objects
        self.users = []

    def add_user(self, user):
        # Add a User object to the list
        self.users.append(user)

    def list_users(self):
        # Loop through all User objects
        for user in self.users:
            # Display username and email
            print(user.username, user.email)


# Create two User objects
u1 = User("visal", "visal@example.com")
u2 = User("dara", "dara@example.com")

# Create a SocialMedia object
social_media = SocialMedia()

# Add users to the list
social_media.add_user(u1)
social_media.add_user(u2)

# Display all users
social_media.list_users()