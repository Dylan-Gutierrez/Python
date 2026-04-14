class Message:

    def __init__(self, content: str) -> None:
        self.content = content

    def __enter__(self):
        print("My custom context manager")
        return self.content

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Content manager closed")

with Message ('Hello Word') as content:
    print('New content')