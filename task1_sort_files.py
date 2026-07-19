import argparse
import shutil
from pathlib import Path


def parse_args() -> argparse.Namespace:
    # Розбір аргументів командного рядка
    parser = argparse.ArgumentParser(
        description="Рекурсивно копіює файли та сортує їх за розширенням."
    )
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument(
        "dest",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Шлях до директорії призначення (за замовчуванням 'dist')",
    )
    return parser.parse_args()


def copy_file(file_path: Path, dest_dir: Path) -> None:
    # Визначаємо піддиректорію за розширенням файлу
    extension = file_path.suffix[1:].lower() or "no_extension"
    target_dir = dest_dir / extension
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file_path, target_dir / file_path.name)
    except OSError as error:
        print(f"Не вдалося скопіювати {file_path}: {error}")


def process_directory(source_dir: Path, dest_dir: Path) -> None:
    # Рекурсивно перебираємо елементи директорії
    try:
        entries = list(source_dir.iterdir())
    except OSError as error:
        print(f"Не вдалося прочитати {source_dir}: {error}")
        return

    for entry in entries:
        if entry.is_dir():
            process_directory(entry, dest_dir)
        elif entry.is_file():
            copy_file(entry, dest_dir)


def main() -> None:
    args = parse_args()

    if not args.source.is_dir():
        print(f"Вихідна директорія не існує: {args.source}")
        return

    # Уникаємо копіювання призначення саме в себе
    dest = args.dest.resolve()
    process_directory(args.source.resolve(), dest)
    print(f"Файли скопійовано та відсортовано у: {dest}")


if __name__ == "__main__":
    main()
