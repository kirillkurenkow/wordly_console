# Wordly console
Simple console version of word-guessing game

## Requirements
* python3.12+
* requirements.txt

To install python requirements you can run:
```shell
python -m pip install -r requirements.txt
```
To install python you can visit [official website](https://www.python.org/downloads/).

## Usage
To play the game you can open console and simply run the `wordly_console.py` with python:
```shell
python wordly_console.py
```

#### Words dictionary
Can be any file with words: 
* 1 word for line
* Extra symbols will be removed (space, '.,;!')
* Empty lines will be removed

#### Script help
```shell
usage: wordly_console.py [-h] [--version] [-f, --dictionary-file-path FILENAME]

Wordly Console

options:
  -h, --help            show this help message and exit
  --version             show program's version number and exit
  -f, --dictionary-file-path FILENAME
                        Dictionary file path
```
