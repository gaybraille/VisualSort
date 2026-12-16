# Visual Sort

**CISC-121 | Queen's University**

## Demo Video
https://github.com/user-attachments/assets/68c26190-f1bf-4b88-8948-8d02f86bfd06

## Project Description
Visual Sort is a Python application made using Pygame that visually demonstrates how different sorting algorithms work.

While it doesn't complete any specific task for the user, this can be used as a learning tool, or simple as a satisfying animation for those who enjoy visualized sorting algorithms (like me)

## Screenshots
*Figure 1: Main application interface.*
<img width="800" height="600" alt="screenshot1" src="https://github.com/user-attachments/assets/a3080944-318f-4ff1-b4e6-5ce94aaea149" />

*Figure 2: A list in the process of being sorting with ascending bubble sort.*
<img width="800" height="600" alt="screenshot2" src="https://github.com/user-attachments/assets/72ac22b5-7b5c-4dcb-bc0a-9fe95364c86c" />

*Figure 3: A sorted descending list.*
<img width="800" height="600" alt="screenshot3" src="https://github.com/user-attachments/assets/eff5ecb5-a1db-438b-99c6-d5cc685a6dcb" />

## Features
- Generate a random list
- Select a sorting algorithm of your choice
- Choose whether to sort from low to high, or vice-versa
- Sort a list at a speed of your choice

## Technologies Used
- Python (Programming language)
- Pygame (GUI and user interaction)
- PyInstaller (Conversion to an executable)
- Aseprite (Sprite artwork)

## Installation and Running the Application
### Prerequisites
- A windows 11 operating system, or one that can run `.exe` files

### Section 1: Download the zipped folder
- Access the VisualSort GitHub repository
- Open the "Executable Files" folder and open `VisualSort.zip`
- Select the option "Download raw file"
- Select a place on your computer to store zipped folder

### Section 2: Unzipping the file
- Right click `VisualSort.zip` from your computer's file explorer to open the file manipulation menu
- Select "Extract All..." and select a place on your computer to store the unzipped folder

### Section 3: Run the application
- Open the unzipped folder
- Open `VisualSort.exe`

## Lessons Learned
In the development of this application, I learned how to use the game-development tool Pygame and it's built-in functions to create an interactive program with a custom GUI. While Pygame's syntax was new to me, many of these concepts were not, as I have worked with GUI libraries before, however, I had not had experience importing UI elements myself, and I learned a lot in the process of importing images and external fonts, as I have always found developing code that manipulates existing files challenging.

One of the primary challenges in the development of this project was the existence of nested logic loops. Because the used sorting algorithms perform logic within the main Pygame loop, the program would become unresponsive to user input while sorting a list. This eventually was fixed by having the sorting algorithm to check a condition every time a step was taken, and if the user had made an input, it would deal with it before continuing to sort the list. 

### Example Test Cases
| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Randomize list many times in succession | List and randomize icon changes | Successful | Pass |
| Modify wait time value while sorting | Speed changes in real-time | Inputs were ignored | Fixed |
| Generate a new list while sorting | Sorting stops and a new list is created | Successful | Pass |
| Change sorting types while sorting | Sorting stops and sorts with the new algorithm | Successful | Pass |

## Opportunities
In the future, I would like to extend this application by:
- Adding more sorting algorithms (specifically those with recursion)
- Adding audio, such that the program plays a sound that corresponds to the height of a bar when it is being sorted
- Allow the user to select the number of items being sorted
- Add a 'step' feature that allows the user to progress the sorting algorithm one action at a time
- Add a light mode
- Allow the user to import a dataset to sort it visually
- Improve sorting visuals

## Wins
I am rather proud of this program I have made. I have always been fond of sorting algorithms and find visual/auditory sorting algorithm videos on YouTube to be oddly satisfying, so it was very enjoyable to make something like this on my own.

I have always found visual design to be very interesting, so it was no surprise to me that designing the GUI was the most fun part of this process.

I have never created a program that could be run independently without the use of an IDE, and thus am very proud of having learned to use PyInstaller to turn this program into an executable. I hope to use this knowledge in the development of future projects (like games)!

## Acknowledgements (If Applicable)
Pygame Documentation:
- https://www.pygame.org/docs/

GeeksForGeeks Tutorials:
- https://www.geeksforgeeks.org/python/python-display-text-to-pygame-window/
- https://www.geeksforgeeks.org/python/how-to-change-the-name-of-a-pygame-window/
- https://www.geeksforgeeks.org/python/convert-python-script-to-exe-file/

Stack Overflow:
- https://stackoverflow.com/questions/51520/how-to-get-an-absolute-file-path-in-python

The Python Code:
- https://thepythoncode.com/article/building-python-files-into-stand-alone-executables-using-pyinstaller
