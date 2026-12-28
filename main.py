from pathlib import Path
import shutil


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        raise FileNotFoundError(f"Source image not found: {src}")

    dst_dir = Path("/output")
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / "entry.png"
    if not (dst.exists() and src.samefile(dst)):
        shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
