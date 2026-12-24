import os

ENTRY = (
    "3 PM. hi, it's your mug — empty since standup. "
    "bottle: refilled twice. plant: once. me: never. "
    "coffee, please, before I tell the kettle everything."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
