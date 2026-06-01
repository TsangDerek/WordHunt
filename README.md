# Word Hunt Solver

Are you tired of getting beaten by **SMALL** asian women at Game Pigeon? Then this is the perfect program for you!!!
This word hunt solver uses EsayOCR to capture the Word Hunt Board from a screenshot, efficiently find valid words using a DFS and Trie solver, and automatically input the words for you! However, you will need a macOS device with iphone mirroring.


## setup and reqs


```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

crant **screen recording** and **accessibility** permissions to terminal in system settings when prompted on first run.

## Usage


```bash
# solves and prints words only
python3 main.py

# solve and auto play
# run this and then switch to the iphone mirroring tab
python3 main.py --play

# reselect the grid region
python3 main.py --recalibrate

# skip OCR and enter the board manually
python3 main.py --manual
```
first mirror your iphone to the mac device

then on the first run a window will appear showing your screen, drag a box around the 4×4 grid and press **ENTER** to confirm. the region is saved for all future runs.

## Improvements

### words list
currently, word_alpha.txt is just a long list of words i pulled from this repo: https://github.com/dwyl/english-words/blob/master/words_alpha.txt. as such the bot will try words that game pigeon does not recognize. could maybe find a better list or prune the list. maybe using CV to see if input words are valid? and removing them if they are not

### exiting
the bot will continue inputting words until it tries all words. implement a timer to stop when the game ends.
