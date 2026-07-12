#!/usr/bin/env python3
"""
Setup Apps Subdirectories.

Creates missing Django application subdirectories inside apps/.
Skips existing directories/files to preserve any manual work.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
APPS_DIR = PROJECT_ROOT / "apps"

# Required Django applications
APP_SUBDIRS = [
    "accounts",
    "dashboard",
    "compass",
    "administration",
    "api",
]

# Template for __init__.py
INIT_TEMPLATE = '"""{} App - Django application for {}."""\n'

# Template for README.md
README_TEMPLATE = """# {name} App

Django application for {description}.

## Responsibilities

- TBD

## Files (to be implemented)

- `views.py` - Thin views, delegating to services
- `urls.py` - URL routing
- `forms.py` - Validation forms
- `models.py` - Data models (if any)
- `admin.py` - Admin configuration
- `templates/` - HTML templates
- `tests/` - Unit tests
"""

DESCRIPTIONS = {
    "accounts": "user authentication and profile management",
    "dashboard": "main user dashboard and widgets",
    "compass": "core intelligence integration and orchestration",
    "administration": "admin panel and system management",
    "api": "REST API endpoints",
}


def main():
    """Create missing apps subdirectories and stub files."""
    print("=" * 60)
    print("Setting up apps subdirectories...")
    print("=" * 60)

    # Ensure apps/__init__.py exists
    root_init = APPS_DIR / "__init__.py"
    if not root_init.exists():
        root_init.write_text(
            '"""Django Applications Package - Contains all Django apps that '
            'handle HTTP requests and presentation."""\n'
        )
        print("[✓] Created apps/__init__.py")
    else:
        print("[○] apps/__init__.py already exists (skipped)")

    created_count = 0
    skipped_count = 0

    for sub in APP_SUBDIRS:
        sub_path = APPS_DIR / sub
        description = DESCRIPTIONS.get(sub, sub.capitalize())
        created_dir = False

        # 1. Create directory if missing
        if not sub_path.exists():
            sub_path.mkdir(parents=True, exist_ok=True)
            print(f"[✓] Created directory: apps/{sub}/")
            created_dir = True
        else:
            print(f"[○] Directory apps/{sub}/ already exists (skipped)")

        # 2. Create __init__.py if missing
        init_path = sub_path / "__init__.py"
        if not init_path.exists():
            init_path.write_text(INIT_TEMPLATE.format(sub.capitalize(), description))
            print(f"[✓] Created apps/{sub}/__init__.py")
            created_dir = True
        else:
            print(f"[○] apps/{sub}/__init__.py already exists (skipped)")

        # 3. Create README.md if missing
        readme_path = sub_path / "README.md"
        if not readme_path.exists():
            readme_path.write_text(
                README_TEMPLATE.format(name=sub.capitalize(), description=description)
            )
            print(f"[✓] Created apps/{sub}/README.md")
            created_dir = True
        else:
            print(f"[○] apps/{sub}/README.md already exists (skipped)")

        if created_dir:
            created_count += 1
        else:
            skipped_count += 1

    print("\n" + "=" * 60)
    print(f"Summary: {created_count} apps populated, {skipped_count} skipped.")
    print("Apps subdirectories setup complete.")
    print("=" * 60)


if __name__ == "__main__":
    main()
