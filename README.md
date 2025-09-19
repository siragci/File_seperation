# File_seperation

- This program provides the code for creating files and sorting them into different folders.
- A total of 1000 text files are created. Each file is 1 KB more than the previous one.
- The files are sorted into 5 different folders depending on the size of the file.
- The sorting is done by dividing the size of the file by 5. If the reminder of this dividon is 1, then the file is put into the Mod_1 folder.
- This previous step is follwed until the reminder of the divison is 4.
    - so for example, if the reminder is 2 then the files get placed in Mod_2 folder and so on until 4.
- If the reminder is any other number other than these values, it gets placed in the folder Mod_5.
- For this program a combination of for loop and if-else statments are used.
- The size of the files are set by using the truncate function.
