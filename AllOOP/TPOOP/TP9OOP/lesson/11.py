"""
Example: User and Post
Concept: Object Interaction

A User can create multiple Posts.
Each Post has its own content and likes.
"""

# Create a Post class
class Post:

    def __init__(self, content):
        """Initialize a new Post object."""

        self.content = content  # Store the post content
        self.likes = 0           # Start with zero likes

    def like(self):
        """Increase the number of likes by 1."""

        self.likes += 1

    def display(self):
        """Display the post content and number of likes."""

        return f"{self.content} | Likes: {self.likes}"


# Create a User class
class User:

    def __init__(self, username, email):
        """Initialize a new User object."""

        self.username = username  # Store username
        self.email = email        # Store email
        self.posts = []           # Empty list to store posts

    def create_post(self, content):
        """Create a new Post and store it in the user's list."""

        post = Post(content)       # Create a Post object
        self.posts.append(post)    # Add Post object to the list

        return post                # Return the Post object

    def get_posts(self):
        """Return all posts created by this user."""

        return self.posts


# Create a User object
user = User("visal", "visal@example.com")

# User creates a new Post object
post = user.create_post("Welcome to Python OOP!")

# Like the post two times
post.like()
post.like()

# Display the username
print(user.username)

# Display the post content and likes
print(post.display())