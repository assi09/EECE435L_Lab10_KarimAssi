"""Small greeting application used by the Jenkins pipeline."""


def greet(name: str) -> str:
    """Return a personalized greeting for *name*."""
    return f"Hello, {name} from Karim Assi!"


if __name__ == "__main__":
    print(greet("World"))
