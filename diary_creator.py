"""
Obsidian Diary Creator
Creates daily diary .md files for a given month and year,
plus updates index files (Diary.md, year.md, month.md).
"""

import os
import calendar
from pathlib import Path


# Month names for folder/file naming
MONTH_NAMES = [
    "", "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]


def get_valid_directory() -> Path:
    """Prompt user for a valid directory path (base diary folder like '00 Diary')."""
    while True:
        directory = input("Enter the base diary directory path (e.g., C:\\Obsidian\\00 Diary): ").strip()
        path = Path(directory)
        
        if path.exists() and path.is_dir():
            return path
        
        create = input(f"Directory '{directory}' doesn't exist. Create it? (y/n): ").strip().lower()
        if create == 'y':
            try:
                path.mkdir(parents=True, exist_ok=True)
                print(f"Created directory: {path}")
                return path
            except Exception as e:
                print(f"Error creating directory: {e}")
        else:
            print("Please enter a valid directory path.")


def get_valid_year() -> int:
    """Prompt user for a valid year."""
    while True:
        try:
            year = int(input("Enter the year (e.g., 2025): ").strip())
            if 1900 <= year <= 2100:
                return year
            print("Please enter a year between 1900 and 2100.")
        except ValueError:
            print("Invalid input. Please enter a valid year number.")


def get_valid_month() -> int:
    """Prompt user for a valid month."""
    while True:
        try:
            month = int(input("Enter the month (1-12): ").strip())
            if 1 <= month <= 12:
                return month
            print("Please enter a month between 1 and 12.")
        except ValueError:
            print("Invalid input. Please enter a valid month number.")


def ensure_diary_index(base_dir: Path, year: int) -> None:
    """Ensure Diary.md exists and includes a link to the year."""
    diary_file = base_dir / "Diary.md"
    year_link = f"[[{year}]]"
    
    if diary_file.exists():
        content = diary_file.read_text(encoding='utf-8')
        if year_link not in content:
            # Append the year link
            with open(diary_file, 'a', encoding='utf-8') as f:
                f.write(f"\n{year_link}")
            print(f"📝 Updated Diary.md with link to {year}")
        else:
            print(f"✓  Diary.md already has link to {year}")
    else:
        # Create new Diary.md
        with open(diary_file, 'w', encoding='utf-8') as f:
            f.write(f"# Diary\n\n{year_link}\n")
        print(f"✅ Created Diary.md with link to {year}")


def ensure_year_index(base_dir: Path, year: int, month: int) -> None:
    """Ensure year.md exists and includes a link to the month."""
    year_file = base_dir / f"{year}.md"
    month_name = MONTH_NAMES[month]
    month_link = f"[[{month:02d} {month_name}]]"
    
    if year_file.exists():
        content = year_file.read_text(encoding='utf-8')
        if month_link not in content:
            # Append the month link
            with open(year_file, 'a', encoding='utf-8') as f:
                f.write(f"\n{month_link}")
            print(f"📝 Updated {year}.md with link to {month:02d} {month_name}")
        else:
            print(f"✓  {year}.md already has link to {month:02d} {month_name}")
    else:
        # Create new year.md
        with open(year_file, 'w', encoding='utf-8') as f:
            f.write(f"# {year}\n\n{month_link}\n")
        print(f"✅ Created {year}.md with link to {month:02d} {month_name}")


def create_month_index(year_dir: Path, year: int, month: int, num_days: int) -> None:
    """Create or update the month index file with links to all days."""
    month_name = MONTH_NAMES[month]
    month_file = year_dir / f"{month:02d} {month_name}.md"
    
    # Check if file exists and read current content
    existing_content = ""
    if month_file.exists():
        existing_content = month_file.read_text(encoding='utf-8')
    
    # Find missing day links
    missing_links = []
    for day in range(1, num_days + 1):
        day_link = f"[[{year}-{month:02d}-{day:02d}]]"
        if day_link not in existing_content:
            missing_links.append(day_link)
    
    if not month_file.exists():
        # Create new month file with all day links
        content = f"# {month_name} {year}\n\n"
        content += "\n".join([f"[[{year}-{month:02d}-{day:02d}]]" for day in range(1, num_days + 1)])
        content += "\n"
        with open(month_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Created {month:02d} {month_name}.md with {num_days} day links")
    elif missing_links:
        # Append only missing links
        with open(month_file, 'a', encoding='utf-8') as f:
            f.write("\n" + "\n".join(missing_links))
        print(f"📝 Updated {month:02d} {month_name}.md - added {len(missing_links)} missing day links")
    else:
        print(f"✓  {month:02d} {month_name}.md already has all day links")


def create_daily_files(year_dir: Path, year: int, month: int) -> tuple[int, int]:
    """Create all diary .md files for the given month. Returns (created, skipped) counts."""
    _, num_days = calendar.monthrange(year, month)
    
    created_count = 0
    skipped_count = 0
    
    for day in range(1, num_days + 1):
        filename = f"{year}-{month:02d}-{day:02d}.md"
        filepath = year_dir / filename
        
        if filepath.exists():
            skipped_count += 1
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# {year}-{month:02d}-{day:02d}\n\n")
            created_count += 1
    
    return created_count, skipped_count, num_days


def main():
    print("=" * 55)
    print("        🗓️  Obsidian Diary Creator  🗓️")
    print("=" * 55)
    print()
    print("This tool will create:")
    print("  • Daily .md files (e.g., 2025-12-01.md)")
    print("  • Month index (e.g., 12 December.md)")
    print("  • Update year index (e.g., 2025.md)")
    print("  • Update main Diary.md")
    print()
    
    # Get user inputs
    base_dir = get_valid_directory()
    year = get_valid_year()
    month = get_valid_month()
    
    month_name = MONTH_NAMES[month]
    
    print(f"\n{'─' * 55}")
    print(f"Creating diary for {month_name} {year}...")
    print(f"{'─' * 55}\n")
    
    # Create year directory if it doesn't exist
    year_dir = base_dir / str(year)
    if not year_dir.exists():
        year_dir.mkdir(parents=True)
        print(f"📁 Created year folder: {year}/")
    
    # Create month directory inside year folder
    month_dir = year_dir / f"{month:02d} {month_name}"
    if not month_dir.exists():
        month_dir.mkdir(parents=True)
        print(f"📁 Created month folder: {year}/{month:02d} {month_name}/")
    
    # Update/Create index files
    ensure_diary_index(base_dir, year)
    ensure_year_index(base_dir, year, month)
    
    # Create daily files in month folder
    created, skipped, num_days = create_daily_files(month_dir, year, month)
    
    # Create month index in year folder (not inside month folder)
    create_month_index(year_dir, year, month, num_days)
    
    print(f"\n{'─' * 55}")
    print(f"📊 Summary for {month_name} {year}:")
    print(f"   Daily files created: {created}")
    print(f"   Daily files skipped: {skipped} (already existed)")
    print(f"   Total days in month: {num_days}")
    print(f"{'─' * 55}")
    print(f"\n✨ Done! Your diary files are in:\n   {year_dir}")


if __name__ == "__main__":
    main()
