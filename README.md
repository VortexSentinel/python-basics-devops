# Python Basics for DevOps

This repository holds my four-project Python learning series.

## Projects

- `project-1`: My first Python basics project.
- `project-2`: My second Python basics project.
- `project-3`: My third Python basics project.
- `project-4`: A validated local server health report using Python and psutil.

## What I learned

I practiced variables, strings, numbers, lists, dictionaries, decisions, loops,
functions, comments, error handling, input validation, file reading and writing,
imports, virtual environments, packages, command-line input, Git, and GitHub.

## Run Project 4

```bash
cd project-4
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 server_report.py limits.txt
deactivate
```

The script validates percentage limits from 0 to 100. It writes live CPU,
memory, and disk results to `server_report.txt`.

Pass an optional disk path after `limits.txt` to monitor another mounted path.
