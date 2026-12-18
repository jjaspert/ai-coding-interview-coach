from .problem_bank import list_problems


def main() -> None:
    print("AI Coding Interview Coach")
    print("=" * 28)
    print("Available problems:")
    for problem in list_problems():
        topics = ", ".join(problem.topics)
        print(f"- {problem.slug}: {problem.title} [{problem.difficulty}] ({topics})")


if __name__ == "__main__":
    main()
