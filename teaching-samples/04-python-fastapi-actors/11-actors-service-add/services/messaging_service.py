"""
The messaging service: it keeps the messages of the application.

The pages and the actor service add messages, and the component AppMessages shows them
at the bottom of every page. Every message is also written to the terminal.
"""

# the messages, in the order in which they were added
messages: list[str] = []


def add(message: str) -> None:
    messages.append(message)
    print("Message:", message)


def clear() -> None:
    messages.clear()
    print("Messages are cleared.")


def get() -> list[str]:
    return messages
