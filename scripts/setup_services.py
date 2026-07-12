#!/usr/bin/env python3
"""
Setup Services Subdirectories.

Creates missing subdirectories and stub files inside the services/ folder.
Skips existing directories/files to preserve any manual work.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SERVICES_DIR = PROJECT_ROOT / "services"

# All required subdirectories under services/
SUBDIRS = [
    "resume",
    "ats",
    "skills",
    "career",
    "learning",
    "placement",
    "industry",
    "reports",
    "authentication",
    "analytics",
    "notifications",
]

# Default docstring for __init__.py
INIT_TEMPLATE = '"""{name} Intelligence Engine - placeholder implementation."""\n'

# Default README.md content
README_TEMPLATE = """# {name} Intelligence Service

Placeholder for the {name} Intelligence Engine implementation.

## Planned Responsibilities

- TBD

## Files (to be implemented)

- `service.py` - Public interface
- `constants.py` - Configuration constants
- `exceptions.py` - Custom exceptions
- `utils.py` - Helper functions
"""


def main():
    """Create missing services subdirectories and stub files."""
    print("=" * 60)
    print("Setting up services subdirectories...")
    print("=" * 60)

    # Ensure services/__init__.py exists
    root_init = SERVICES_DIR / "__init__.py"
    if not root_init.exists():
        root_init.write_text(
            '"""Services Package - Contains all Intelligence Engines and '
            'supporting business services."""\n'
        )
        print("[✓] Created services/__init__.py")
    else:
        print("[○] services/__init__.py already exists (skipped)")

    created_count = 0
    skipped_count = 0

    for sub in SUBDIRS:
        sub_path = SERVICES_DIR / sub
        sub_created = False

        # 1. Create directory if missing
        if not sub_path.exists():
            sub_path.mkdir(parents=True, exist_ok=True)
            print(f"[✓] Created directory: services/{sub}/")
            sub_created = True
        else:
            print(f"[○] Directory services/{sub}/ already exists (skipped)")

        # 2. Create __init__.py if missing
        init_path = sub_path / "__init__.py"
        if not init_path.exists():
            init_path.write_text(INIT_TEMPLATE.format(name=sub.capitalize()))
            print(f"[✓] Created services/{sub}/__init__.py")
            sub_created = True
        else:
            print(f"[○] services/{sub}/__init__.py already exists (skipped)")

        # 3. Create README.md if missing
        readme_path = sub_path / "README.md"
        if not readme_path.exists():
            readme_path.write_text(README_TEMPLATE.format(name=sub.capitalize()))
            print(f"[✓] Created services/{sub}/README.md")
            sub_created = True
        else:
            print(f"[○] services/{sub}/README.md already exists (skipped)")

        if sub_created:
            created_count += 1
        else:
            skipped_count += 1

    print("\n" + "=" * 60)
    print(f"Summary: {created_count} directories populated, {skipped_count} skipped.")
    print("Services subdirectories setup complete.")
    print("=" * 60)


if __name__ == "__main__":
    main()
