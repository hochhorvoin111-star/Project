""" Example1:SocialMediaApplication """

# Create a User class
class User:
    def __init__(self, username, email):
        # Store user information
        self.username = username
        self.email = email

        # Create an empty list to store this user's posts
        self.posts = []

    def create_post(self, content):
        # Create a Post object
        post = Post(self, content)

        # Add the post object to the user's posts list
        self.posts.append(post)

        # Return the created post
        return post

    def get_posts(self):
        # Return all posts belonging to this user
        return self.posts


# Create a Post class
class Post:
    def __init__(self, author, content):
        # Store the author object and post content
        self.author = author
        self.content = content

        # Initialize likes to zero
        self.likes = 0

    def like(self):
        # Increase the number of likes by one
        self.likes += 1

    def display(self):
        # Return post information
        return (
            f"Author: {self.author.username}\n"
            f"Content: {self.content}\n"
            f"Likes: {self.likes}"
        )


# Create a SocialMedia class
class SocialMedia:
    def __init__(self):
        # Create an empty list to store User objects
        self.users = []

    def add_user(self, user):
        # Add a User object to the users list
        self.users.append(user)

    def list_users(self):
        # Display all users
        for user in self.users:
            print(user.username, user.email)


# ----------------------------------
# Main program
# ----------------------------------

# Create users
u1 = User("visal", "visal@example.com")
u2 = User("dara", "dara@example.com")

# Create a social media platform
sm = SocialMedia()

# Add users to the platform
sm.add_user(u1)
sm.add_user(u2)

# Create posts
p1 = u1.create_post("Football English Premier League")
p2 = u2.create_post("Learning Python OOP")

# Like posts
p1.like()
p1.like()
p2.like()

# Display all users
sm.list_users()

print("--------------------")

# Display post information
print(p1.display())

print("--------------------")

print(p2.display())
