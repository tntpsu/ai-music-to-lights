#!/usr/bin/env python3
"""Install the bundled skill without replacing an existing installation."""
import argparse
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path,
                        default=Path.home() / '.agents' / 'skills',
                        help='Skills root (default: ~/.agents/skills)')
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / 'skills' / 'midi-light-choreography'
    destination = args.directory.expanduser() / source.name
    if destination.exists() or destination.is_symlink():
        parser.exit(1, f'Refusing to replace existing skill: {destination}\n')
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination,
                    ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    print(f'Installed {source.name} at {destination}')


if __name__ == '__main__':
    main()
