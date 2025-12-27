import json
from datetime import date

NOTES_FILE = "notes.json"  # שם הקובץ שבו נשמור את ההערות
note = {
    "title": "Shopping List",
    "content": "Milk, Bread, Eggs",
    "tags": ["home", "food"],
    "date": "2025-11-27"
}


def load_notes():
    """טוענת את ההערות מהקובץ JSON. אם אין קובץ – מחזירה רשימה ריקה."""
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            notes = json.load(f)
            return notes
    except FileNotFoundError:
        # אין עדיין קובץ – מתחילים מרשימה ריקה
        return []
    except json.JSONDecodeError:
        print("Warning: notes file is corrupted. Starting with empty list.")
        return []


def save_notes(notes):
    """שומרת את רשימת ההערות לקובץ JSON."""
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)


def print_note(note, index=None):
    """מדפיסה הערה אחת בפורמט ברור."""
    print("-" * 40)
    if index is not None:
        print(f"[{index}] {note.get('title', '')}")
    else:
        print(note.get("title", ""))
    print(f"Date: {note.get('date', '')}")
    tags = note.get("tags", [])
    print("Tags: " + ", ".join(tags))
    print("Content:")
    print(note.get("content", ""))
    print("-" * 40)


def add_note(notes):
    """מוסיפה הערה חדשה לרשימה."""
    print("\n--- Add New Note ---")
    title = input("Enter title: ").strip()
    content = input("Enter content: ").strip()
    tags_str = input(
        "Enter tags separated by commas (e.g. work,school,todo): ").strip()

    if tags_str:
        tags = [t.strip() for t in tags_str.split(",")]
    else:
        tags = []

    note = {
        "title": title,
        "content": content,
        "tags": tags,
        "date": date.today().isoformat()  # תאריך אוטומטי YYYY-MM-DD
    }

    notes.append(note)
    print("Note added successfully!")


def list_notes(notes):
    """מציגה את כל ההערות."""
    print("\n--- All Notes ---")
    if not notes:
        print("No notes found.")
        return

    for i, note in enumerate(notes, start=1):
        print_note(note, i)


def search_notes(notes):
    """מחפשת הערות לפי מילה ב-title או ב-content."""
    print("\n--- Search Notes ---")
    keyword = input("Enter keyword to search: ").strip().lower()
    if not keyword:
        print("Empty keyword. Returning to menu.")
        return

    results = []
    for i, note in enumerate(notes, start=1):
        title = note.get("title", "").lower()
        content = note.get("content", "").lower()
        if keyword in title or keyword in content:
            results.append((i, note))

    if not results:
        print("No notes matched your search.")
        return

    print(f"Found {len(results)} note(s):")
    for idx, note in results:
        print_note(note, idx)


def filter_notes_by_tag(notes):
    """מסננת הערות לפי תג (tag)."""
    print("\n--- Filter Notes by Tag ---")
    tag = input("Enter tag: ").strip().lower()
    if not tag:
        print("Empty tag. Returning to menu.")
        return

    results = []
    for i, note in enumerate(notes, start=1):
        tags = [t.lower() for t in note.get("tags", [])]
        if tag in tags:
            results.append((i, note))

    if not results:
        print(f"No notes found with tag '{tag}'.")
        return

    print(f"Found {len(results)} note(s) with tag '{tag}':")
    for idx, note in results:
        print_note(note, idx)


def choose_note_index(notes, action_name):
    """
    מציגה את כל ההערות ונותנת למשתמש לבחור מספר הערה.
    מחזירה אינדקס (0-based) או None אם המשתמש ביטל.
    """
    if not notes:
        print("No notes available.")
        return None

    list_notes(notes)

    while True:
        choice = input(
            f"Enter note number to {action_name} (or 0 to cancel): ").strip()
        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        num = int(choice)
        if num == 0:
            return None
        if 1 <= num <= len(notes):
            return num - 1

        print(
            f"Number out of range. Please choose between 1 and {len(notes)}.")


def edit_note(notes):
    """עורך הערה קיימת."""
    print("\n--- Edit Note ---")
    idx = choose_note_index(notes, "edit")
    if idx is None:
        print("Edit cancelled.")
        return

    note = notes[idx]
    print("Leave input empty to keep current value.")

    new_title = input(f"Title [{note.get('title', '')}]: ").strip()
    if new_title:
        note["title"] = new_title

    current_content = note.get("content", "")
    new_content = input(f"Content [{current_content[:30]}...]: ").strip()
    if new_content:
        note["content"] = new_content

    current_tags = ", ".join(note.get("tags", []))
    tags_str = input(f"Tags (comma separated) [{current_tags}]: ").strip()
    if tags_str:
        note["tags"] = [t.strip() for t in tags_str.split(",")]

    print("Note updated successfully.")


def delete_note(notes):
    """מוחקת הערה מהרשימה."""
    print("\n--- Delete Note ---")
    idx = choose_note_index(notes, "delete")
    if idx is None:
        print("Delete cancelled.")
        return

    note = notes[idx]
    confirm = input(
        f"Are you sure you want to delete '{note.get('title', '')}'? (y/n): ").strip().lower()
    if confirm == "y":
        del notes[idx]
        print("Note deleted.")
    else:
        print("Delete cancelled.")


def show_menu():
    print("\n=== Personal Notebook Manager ===")
    print("1) Add note")
    print("2) List all notes")
    print("3) Search notes by keyword")
    print("4) Filter notes by tag")
    print("5) Edit a note")
    print("6) Delete a note")
    print("0) Exit")


def main():
    # טוענים את ההערות מהקובץ בתחילת התוכנית
    notes = load_notes()
    print("Welcome to the Personal Notebook Manager!")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_note(notes)
            save_notes(notes)  # נשמור אחרי שינוי
        elif choice == "2":
            list_notes(notes)
        elif choice == "3":
            search_notes(notes)
        elif choice == "4":
            filter_notes_by_tag(notes)
        elif choice == "5":
            edit_note(notes)
            save_notes(notes)
        elif choice == "6":
            delete_note(notes)
            save_notes(notes)
        elif choice == "0":
            # נשמור לפני יציאה ליתר ביטחון
            save_notes(notes)
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
