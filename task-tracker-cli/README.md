# Task Tracker CLI

A small command-line to-do app written in Python. Tasks are saved to a local `tasks.json` file.

## Features
- Add, list, complete, and delete tasks
- Persistent storage in JSON
- Unit tests

## Usage
```bash
python tasks.py add "Finish assignment"
python tasks.py list
python tasks.py done 1
python tasks.py delete 1
```

## Run the tests
```bash
python -m unittest
```

## Tech
Python 3 (standard library only)

## Ideas for next steps
- Due dates and priorities
- Search and filter
- Colored output
