# 📝 Todo CLI

A lightweight, fast command-line todo list app built with Python and SQLite. Manage your daily tasks efficiently from your terminal.

## ✨ Features

- ✅ **Add tasks** - Create new todos with descriptions
- 📋 **View pending tasks** - Display all incomplete tasks
- ✔️ **Mark as complete** - Update task status
- 🗑️ **Delete tasks** - Remove individual or multiple tasks
- 🔄 **Bulk operations** - Mark/delete multiple tasks at once
- 💾 **Persistent storage** - Tasks saved locally with SQLite

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation & Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/Gaurab-Kunwar/TODO-CLI.git
   cd TODO-CLI
   ```

2. **Run the app**
   ```bash
   python main.py
   ```

3. **Follow the interactive prompts** to add, view, update, or delete tasks

## 📦 Build Executable

Create a standalone executable for easy distribution:

```bash
bash build.sh
./dist/todo
```

The executable can be run on any system without Python installed.

## 📚 Usage Examples

```bash
# Start the todo app
python main.py

# Once in the app:
# - Type 'add' to create a new task
# - Type 'list' to view all pending tasks
# - Type 'complete' to mark tasks as done
# - Type 'delete' to remove tasks
# - Type 'exit' to quit
```

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| **Python** | Core application logic |
| **SQLite** | Local data persistence |

## 📁 Project Structure

```
TODO-CLI/
├── main.py          # Entry point
├── build.sh         # Build script for executable
├── dist/            # Compiled executable (after build)
└── README.md        # This file
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

[Add your license here - e.g., MIT, GPL, etc.]

## 💡 Future Enhancements

- [ ] Task categories/tags
- [ ] Due dates and reminders
- [ ] Task priority levels
- [ ] Export to CSV/JSON
- [ ] Cloud sync support
- [ ] Configuration file for customization

---

**Built with ❤️ by [Gaurab-Kunwar](https://github.com/Gaurab-Kunwar)**
