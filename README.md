# git-practice

A small task list you run in the terminal. Use it to practice the everyday Git and GitHub steps.

You need two programs on Windows:

- [Git for Windows](https://git-scm.com/download/win)
- [Python 3](https://www.python.org/downloads/windows/) — during setup, check **Add python.exe to PATH**

## 1. Clone the repo

Open **PowerShell** or **Command Prompt** and run:

```bat
git clone https://github.com/jasonmiyers9-arch/git-practice.git
cd git-practice
```

That downloads a copy of this project into a folder named `git-practice`.

## 2. Run the app

From that folder:

```bat
python tasks.py list
python tasks.py add "Water the rubber plant"
python tasks.py list
python tasks.py done 1
python tasks.py list
```

If Windows says `python` is not recognized, use `py` instead of `python` (for example `py tasks.py list`).

| Command | What it does |
| --- | --- |
| `python tasks.py add "Task name"` | Save a new task |
| `python tasks.py list` | Show every task |
| `python tasks.py done 1` | Mark task number 1 as done |

Tasks are saved in a file called `tasks.json` in this folder. That file is listed in `.gitignore`, so Git leaves it on your computer. After you add a task, run `git status`. You should **not** see `tasks.json` in the list.

These three tasks are pretend examples. They are not stored until you add them yourself:

- Water the rubber plant
- Read one chapter of a novel
- Practice the git status command

## 3. Everyday Git workflow

Make changes on a branch, then open a pull request. A pull request is a request to merge your branch into `main`.

Try these three commands first, after you have cloned the repo and `cd` into the folder.

**1. See the current state**

```bat
git status
```

A fresh clone should say you are on `main` and the working tree is clean.

**2. Create your own branch**

```bat
git switch -c practice/my-first-edit
```

A branch is a safe copy of the project where your edits live. `main` stays as it was.

**3. Stage a small edit**

Open `README.md` in Notepad. At the bottom, add a line such as:

```text
My first practice note.
```

Save the file, then tell Git to include it:

```bat
git add README.md
```

`git add` does not upload anything. It only marks the file for the next commit.

### Commit

A commit is a saved snapshot with a short message:

```bat
git commit -m "Add my first practice note"
```

### Push

Upload your branch to GitHub:

```bat
git push -u origin practice/my-first-edit
```

You only need `-u origin practice/my-first-edit` the first time you push that branch. Later pushes can be `git push`.

### Open a pull request

After the push, GitHub often prints a link. Open it.

Or go to the repo on GitHub, click **Compare & pull request**, write a short title, and click **Create pull request**.

That is the loop to practice: `git status`, new branch, edit, `git add`, `git commit`, `git push`, pull request.

## Files in this repo

- `tasks.py` — the task list program (Python standard library only)
- `.gitignore` — tells Git to skip `tasks.json`
- `README.md` — this guide
## My First Edit MFRRRRRRR
added the first task

## My Second edits
added a secondary task

## My third edit
My third edit

## My forth edit
this is my forth edit

## My fifth edit 
this is my fifth edit