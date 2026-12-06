"""Copy the kitten contest photo to the competition output directory."""

import os
from pathlib import Path
import shutil


def main():
    asset_path = Path(__file__).parent / 'assets' / 'cat.png'
    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output')
    os.makedirs(output_dir, exist_ok=True)

    for entry in output_dir.iterdir():
        if entry.is_dir() and not entry.is_symlink():
            shutil.rmtree(entry)
        else:
            entry.unlink()

    shutil.copyfile(asset_path, output_dir / 'entry.png')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
