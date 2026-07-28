# 📁 Personal File Assistant AI

A terminal-based AI assistant that manages text files and folders using the OpenAI API and function calling.

## Overview

Personal File Assistant AI is a Python project that combines a local file management system with an AI agent capable of interacting with the filesystem through tool calling.

Instead of hardcoding commands, the assistant understands natural language and decides when to use Python functions to create, read, list, and delete files or folders.

This project was built as a learning exercise to strengthen knowledge of:

* OpenAI Responses API
* Function Calling
* `pathlib`
* File system manipulation
* AI agent architecture
* Python project organization

---

## Features

* Create text files
* Read file contents
* List files and folders recursively
* Delete files
* Delete folders recursively
* Natural language interaction using AI
* Automatic folder creation when needed
* Conversation history

---

## Technologies

* Python 3
* OpenAI API
* pathlib
* shutil
* python-dotenv

---

## Project Structure

```text
.
├── main.py
├── file_assistant.py
├── .env
└── Personal files/
```

---

## What I Learned

This project focused on two major topics.

### 1. Working with the local filesystem

I learned how to manipulate files and folders using Python's `pathlib` module.

Concepts practiced:

* Path objects
* `mkdir()`
* `write_text()`
* `read_text()`
* `unlink()`
* `rglob()`
* Recursive searches
* Relative paths
* File existence checks

---

### 2. OpenAI Function Calling

Instead of writing commands manually, I built an AI assistant capable of deciding when to execute Python functions.

Workflow:

```text
User
    │
    ▼
OpenAI Model
    │
    ▼
Function Call
    │
    ▼
Python Function
    │
    ▼
Tool Result
    │
    ▼
Final AI Response
```

This project helped me understand how AI agents communicate with external tools instead of generating every answer directly.

---

## Available Tools

The assistant exposes five tools to the language model.

| Tool              | Description                  |
| ----------------- | ---------------------------- |
| `write_file()`    | Creates a text file          |
| `read_file()`     | Reads a text file            |
| `get_files()`     | Lists every file and folder  |
| `delete_file()`   | Deletes a text file          |
| `delete_folder()` | Deletes a folder recursively |

---

## Example

```
User:
Create a file called shopping_list with milk, eggs and bread.

Assistant:
✓ File "shopping_list.txt" created successfully.
```

```
User:
Read my shopping_list file.
```

```
Assistant:
milk
eggs
bread
```

---

## Design Decisions

Some design choices made during development:

* Business logic is completely separated from the AI interaction.
* Every tool returns data instead of printing directly to the terminal.
* The assistant dynamically executes functions using `getattr()` instead of long conditional chains.
* Recursive file discovery is handled with `Path.rglob()`.
* Files are stored inside a dedicated application directory instead of modifying arbitrary locations.

---

## Future Improvements

Possible next steps:

* Rename files and folders
* Move files between folders
* Edit existing files
* Search by content
* Support multiple file formats
* Summarize groups of documents using AI
* Handle duplicate filenames more intelligently
* Add unit tests
* Improve error handling

---

## Why I Built This

The goal of this project was not simply to build another CRUD application.

It was designed to understand how AI agents interact with external tools through OpenAI Function Calling while also becoming comfortable with Python's filesystem APIs.

By the end of the project I gained a much better understanding of both tool calling and local file management, creating a solid foundation for more advanced AI agent projects.

---

## Author

**Elias Dominguez**

