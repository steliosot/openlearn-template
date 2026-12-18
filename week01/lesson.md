# Log your first reading session

Imagine you read a little of a book on the bus. How could you keep a record of what you read? This week, you’ll make a program that prints one entry in a reading log.

## Get ready

Open Terminal on your Mac and run this command.

```sh
python3 --version
```

Look for a version beginning with `Python 3`. If you don’t see one, ask your instructor for help setting up Python 3.

## Run the program

1. Open **book.py** in the learning path. Copy the code into a plain text editor and save it as `book.py` in your own practice folder. Keep your edits there so they stay separate from the course files.
2. In Terminal, type `cd` followed by a space. Drag the practice folder from Finder into Terminal and press Return. This tells Terminal which folder to use.
3. Run the file.

```sh
python3 book.py
```

You should see two lines.

```text
Book: Treasure Island
Pages today: 12
```

If Python says it can’t open the file, type `ls` to list the files in the current folder. Check the spelling and make sure the editor didn’t add `.txt`.

## Make it yours

A variable gives a value a name. The line `title = "Treasure Island"` assigns text to `title`. The quotes mark the start and end of the text. The value in `pages` is a number. Each call to `print` displays a label and the value of a variable.

Change the title and page count. Keep the quotes around the title. Predict both lines of output, save your changes and run the same command again.

**Think about it.** If you changed `print("Book:", title)` to `print("Book:", "title")`, what would the second part display? Try it, then undo the change.

Open **Progress** and tick the things you can now do.
