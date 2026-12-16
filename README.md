# CLI To-Do List

<img src="https://img.shields.io/badge/Python-3.12%2B-blue" alt="Python">
<img src="https://img.shields.io/badge/Interface-CLI-green" alt="Interface">
<img src="https://img.shields.io/badge/license-MIT-lightgrey" alt="License">

**Problem.** Beginners often need a fast, distraction-free way to manage daily tasks directly from the terminal without opening a heavy app. This Python CLI tool lets users add, edit, delete, and view tasks in an interactive menu loop.
## Demo

<p align="center">
  <img src="docs/demo_img_1.png" alt="Add Tasks" width="280">
</p>
<p align="center">
  <img src="docs/demo_img_2.png" alt="Edit and Validation" width="280">
</p>
<p align="center">
  <img src="docs/demo_img_3.png" alt="Print and Exit" width="280">
</p>

## How It Works

```mermaid
flowchart LR
    Start([Start CLI Menu]) --> Choice{User Choice 0-4}
    Choice -->|1| Add[Add Task]
    Choice -->|2| Edit[Edit Existing Task]
    Choice -->|3| Delete[Delete Task]
    Choice -->|4| Print[Print All Tasks]
    Choice -->|0| Exit([Exit Program])
    Add --> Start
    Edit --> Start
    Delete --> Start
    Print --> Start
```

## Tech Stack
* **Language:** Python 3.12+ (standard library only, zero external dependencies)

## Features
* Interactive numbered menu (`Add`, `Edit`, `Delete`, `Print`, `Exit`)
* Input validation for empty tasks, duplicate tasks, missing keys, and invalid menu choices
* Clean numbered terminal output with graceful exit

## Run Locally

```bash
git clone https://github.com/devshree-sachin-surve/cli-todo-list.git
python todo_list.py
```

## What I Learned
* Structuring a continuous `while True` CLI menu loop with dictionary-based task storage and safe input validation.
