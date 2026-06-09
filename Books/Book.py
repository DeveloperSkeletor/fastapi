class Book:
    id: int
    title: str
    author: str
    description: str
    publish_date: int
    rating: int

    def __init__(self, id, title, author, description, publish_date, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.publish_date = publish_date
        self.rating = rating