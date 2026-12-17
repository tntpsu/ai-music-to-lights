#!/usr/bin/env python3
"""Install the bundled skills without replacing existing installations."""
import argparse
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path,
                        default=Path.home() / '.agents' / 'skills',
                        help='Skills root (default: ~/.agents/skills)')
    names = ('midi-light-choreography', 'light-show-review')
    parser.add_argument('--skill', action='append', choices=names,
                        help='Install only this skill; repeat to select several (default: both)')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / 'skills'
    selected = list(dict.fromkeys(args.skill or names))
    targets = [(root / name, args.directory.expanduser() / name) for name in selected]
    # Check all selections first: a collision must not partly install the set.
    for source, destination in targets:
        if not (source / 'SKILL.md').is_file():
            parser.exit(1, f'Missing bundled skill: {source}\n')
        if destination.exists() or destination.is_symlink():
            parser.exit(1, f'Refusing to replace existing skill: {destination}\n'
                        'Select an uninstalled skill with --skill, or review and back up the existing version.\n')
    for source, destination in targets:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, destination,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        print(f'Installed {source.name} at {destination}')


if __name__ == '__main__':
    main()
