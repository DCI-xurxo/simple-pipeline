def greet(name: str) -> str:
    """Return a friendly, normalized greeting."""
    if name is None:
        raise ValueError("name cannot be None")
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name cannot be empty")
    return f"Hello, {cleaned.title()}!"

if __name__ == "__main__":
    print(greet("world"))
