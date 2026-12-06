def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to {name}'s first GitHub repo."


def main() -> None:
    user_name = input("What is your name? ").strip() or "World"
    print(greet(user_name))


if __name__ == "__main__":
    main()
