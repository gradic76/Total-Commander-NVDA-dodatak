# Blind Commander by Nemoviz

Add-on for JAWS and NVDA. Manual (shared by the JAWS scripts and the NVDA add-on; the same text is in both repositories). Translated from the Croatian original, docs\prirucnik-hr.md.

## Before you start

This manual describes only what the scripts and the add-on change or add. Everything else in Total Commander works as described in its own help, and your screen reader reads it by itself.

Names and texts that come from Total Commander (panel names, column titles, view names) are spoken in Total Commander's language. The examples in this manual are from the English Total Commander.

## Help in the program

- If you use JAWS: Insert+F1 gives help for the place you are in (panel, Lister, compare, synchronize, list of tabs). Insert+H gives the list of script keys, and Insert+F1 pressed twice quickly gives general help. Insert+Q says the version of the scripts.
- If you use NVDA: the add-on's help opens from the add-on manager. All keys of the add-on can be changed under Preferences, Input gestures, category Total Commander.

## Introduction and the basics

Total Commander, called Windows Commander until 2002, began as a Windows version of Norton Commander for DOS. Norton Commander was a DOS interface that made working on the command line easier, and in the days of DOS, and even the early Windows 3.x, there was hardly a computer without it. With Windows 95 and later versions it lost its point, since it had certain limitations. Symantec made Norton Commander 95, but it was very slow and bulky and never caught on. Meanwhile Christian Ghisler, a Swiss programmer, began developing Windows Commander in 1993, which he later renamed Total Commander because of the word "Windows" in the name. It proved better and more capable in daily work, users took to it, and it is still developed today. You can read more at www.ghisler.com.

The basic principle is that you have two panels open at the same time, left and right. Each panel shows a folder on your disk or disks, for example C:\Windows and D:\Documents. With keyboard shortcuts you can do a whole range of things with files and folders between the two panels. Besides the standard operations you can pack, that is archive, and unpack the most common formats such as .zip, .rar and .7z. You do not need those applications installed, because Commander has built-in support for them.

On top of that it offers a very powerful multi-rename tool, folder synchronization, comparing files by content, an FTP client, network access and more. Last but not least, you can build your own Start menu in Total Commander exactly as you want it, so you need not use the Windows Start menu at all.

On the official website you can also find plenty of plugins that extend it further, but we leave that to you.

### The most common actions and their shortcuts

- Tab: switch between the panels
- Alt+F1 and Alt+F2: change the drive in the left or the right panel
- F5: copy
- F6: move
- F7: new folder
- F8 or Delete: delete
- Shift+F5: copy a file or folder in the same place, under a new name
- Shift+F6: rename
- Alt+F5: pack into an archive
- Alt+F6: unpack an archive
- F2: refresh the panel
- F3: view (Lister)
- F4: edit (text files, in Notepad by default)

Total Commander covers almost all its functions with keyboard shortcuts, and you will find them all in its official help. The list above is the bare minimum to get you going if you are just starting with Total Commander.

Most of the work of these JAWS scripts and this NVDA add-on is making sure that everything about the panels and working with them, all dialogs and extra windows, is read correctly and that all their information is available, so that you know what you are doing. Since Commander really has excellent keyboard coverage, the scripts do not add many keys of their own: only what had to be added beyond Commander and beyond the usual screen reader commands.

More about that below.

## File panels

### Moving around

- Up and Down Arrow move through the files and folders.
- The ".." item takes you back to the parent folder, and you also hear where it leads, for example ".. Documents".
- F2 and Control+R refresh the panel, with a short sound.

### Moving between the panels

Total Commander is divided into a left and a right panel, and Tab moves between them. When you switch, the panel is announced (left or right), and if the panel has more than one tab open, also the number of the active tab, then the item you are on.

### Marking

In Total Commander the traditional way of marking is the Insert key. Since Insert is the screen reader key by default, that was a bit awkward. Fortunately Total Commander also offers the space bar for marking, and that solved the problem.

When you press the space bar on an item, you hear "selected", and pressing it again on the same item gives "not selected". You mark several items simply by moving through the list with the arrow keys and marking what you need with the space bar on the way. Unlike in Windows Explorer, you do not need to hold Control.

Note: pressing the space bar on a folder calculates its size and shows it instead of &lt;DIR&gt; in the size column of the Full view. For large folders this can take a while; you can turn it off in the Configuration menu, Options, page Operation.

The Insert key has not lost its function entirely: it can still mark when pressed twice quickly, but note that it behaves a little differently from the space bar. After marking, Insert moves to the next item automatically, so you hear for example "Document 1.docx selected, Document 2.docx". Marking a folder with Insert does not calculate its size.

The differences between the two keys are small, and whichever you choose, you will not go wrong. Insert is handy when you mark several files in a row, because it moves down by itself. The space bar has the advantage that you press it only once and that it gives you the folder size more easily. It is just a matter of habit.

### Columns and details

- Alt+1 to Alt+9: the columns after the name, with the title from the header, for example "Size: 99". The columns follow their order in Total Commander, so they work in every view and with your own custom columns. In the Full view: Alt+1 size, Alt+2 date and time, Alt+3 attributes. A column that does not exist: "Not available". Pressed twice quickly: all column data of the item in a review window.
- The whole row of the item with its position: the screen reader key and Up Arrow (Insert+Up Arrow). If you use NVDA with the laptop keyboard layout: NVDA+L.
- The status line of the active panel (number and size of marked items): if you use JAWS, Insert+Page Down; if you use NVDA, NVDA+End (with the laptop layout NVDA+Shift+End). If you use NVDA: End is the key in the block with the arrow keys, not End on the numeric keypad, because the NVDA key with the numeric End is NVDA's own command.
- The status line and free space of the other panel, for example to check the destination before copying: if you use JAWS, Shift+Insert+Page Down; if you use NVDA, NVDA+Shift+End. If you use NVDA with the laptop keyboard layout, this command has no default key, because NVDA+Shift+End is the status line there; assign your own under Preferences, Input gestures, category Total Commander.
- Alt+Shift+P: the active panel and its path, for example "Left panel, c:\Documents". Pressed twice quickly, the path is copied to the clipboard.

### Views and sorting

In Total Commander you can show and arrange the files and folders in the panels in many ways. You will find all the options and their shortcuts in the Show menu. The scripts and the add-on just make sure that each choice is spoken correctly, with Commander's own names.

### Folder tree

Control+F8 shows the folder tree in the active panel. You move through the tree with the arrow keys: Right Arrow opens a closed branch and Left Arrow closes an open one, as in any classic tree view.

Alt+F10 opens a separate window with the folder tree. Here all branches are open at once and cannot be closed; moving with the arrow keys you hear the folder name and its level.

## Folder tabs

Since version 6.0 (2003) Total Commander also has tabs in its panels, like the ones you have known for years from web browsers and some other applications. This greatly widens what you can do with folders and files: you are no longer limited to two folders, left and right, but can have almost any number open in tabs, which is very practical for heavier work.

Besides all of Commander's commands for tabs, with the scripts or the add-on you can also use these shortcuts:

- Control+1 to Control+9: switch to the tab with that number. Pressed twice quickly: you also hear its path. If you press Control+4 and have only three tabs open, you hear "Not available".
- Control+Tab, Control+Shift+Tab: the next and previous tab, round in a circle.
- Alt+Shift+T: the open tab, for example "Tab 2 of 3", and its path. Pressed twice quickly: the tabs menu, which Total Commander otherwise opens only with a right mouse click.

Locked tabs are recognized by the * sign in their name, so do not turn that option off in the Configuration (Folder tabs).

All actions with tabs (opening, closing, switching) are announced.

### List of tabs and folder history

Control+Shift+A opens the list of tabs, and Alt+Down Arrow the folder history. When they open you hear "Tabs" or "Folder history". The arrow keys read the item, also when it is the same as the previous one. Enter opens the item, and Escape closes the list.

- List of tabs: the item and its position within its part, for example "Documents, 2 of 4". When you move into the closed tabs, you hear Total Commander's caption "Recently closed tabs", and when you come back, "Tabs".
- Folder history: the upper part holds the most visited folders, with the number of visits. The lower part holds the recent folders. When you move between the parts, you hear "Most visited" or "Recent". The position is not spoken, because the history is longer than the window.

Page Up and Page Down jump between the groups in these lists.

## Small controls

### Quick search

Quick search, similar to jumping by the first letter in Windows Explorer, starts when you begin typing the name of the item you are looking for. Unlike in Explorer, where you have rather little time for it, here a field opens for the letters and you need not hurry. The more characters you type, the fewer items remain in the panel. Escape closes the search field, and Up and Down Arrow choose a result. You leave the list of results through the ".." item, with Backspace or with Alt+Left Arrow.

### Command line

Total Commander has its own command line, so you do not have to keep opening the Windows Command Prompt or PowerShell. You get to it with Left or Right Arrow and type or paste commands there.

Alt+F8: the command line history.

When you enter Total Commander and come back from a dialog, you hear only "Total Commander", not the whole title with the user name and the licence owner. Your screen reader's usual command for the window title still gives the whole title.

## Dialogs

Thanks to the scripts and the add-on, all dialogs (copying, packing, FTP transfer and others) are read properly. You can read a whole dialog with Insert+B, and the summary of copy progress with Insert+Page Down in JAWS or NVDA+End in NVDA.

While copying, moving or deleting, the screen reader says the current file and the total percentage by itself every 25 seconds.

## Lister (F3)

- All commands and results are spoken.
- To read text files with the arrow keys, the text cursor must be on (F6 turns it on and off).
- The position in the file: Insert+Page Down in JAWS, NVDA+End in NVDA.
- Plus and minus make the font larger or smaller, with an announcement and a sound; Control+0 returns to the saved font size.

## Short guides

### Multi-rename

1. In the panel, mark the files you want to rename.
2. Control+M opens the Multi-Rename Tool.
3. In the "Rename mask: file name" field, type the new form of the name. [N] is the old name and [C] a counter; for example "Holiday [C]" gives Holiday 1, Holiday 2 and so on.
4. If needed, type what to replace in the names into the "Search for" and "Replace with" fields.
5. Alt+Shift+V opens a review of all old and new names. Check them and return with Escape.
6. Tab to the Start! button and press Enter.
7. If you are not happy with the result, the Undo button brings back the old names.

### Synchronize dirs

1. Open one folder in the left panel and another in the right one.
2. In the Commands menu, choose Synchronize Dirs.
3. If you wish, check Subdirs, by content or Asymmetric.
4. Press the Compare button.
5. Move through the results with the arrow keys. For each file you hear what will happen to it, and the space bar changes the action.
6. Alt+Shift+V opens a review: what will be copied, deleted or skipped, with the numbers.
7. The Synchronize button opens a dialog with the copy directions; confirming it starts the synchronization.

### Comparing files by content

1. Put the cursor on one file in the left panel and on the other in the right panel, or mark two files in the same panel.
2. In the Files menu, choose Compare By Content.
3. You hear both files and the number of differences.
4. The Next difference and Previous difference buttons take you from one difference to the next. If you use NVDA: you hear the line of the left, then of the right file. If you use JAWS: the lines are heard only in Edit mode, and outside it only the status line, because there it cannot be known which difference is the current one.
5. Alt+Shift+V opens a review of all differences, with both lines and what differs in the line.
6. To copy lines from one side to the other, turn on Edit, go to the line, and copy it with "Copy ->" or "Copy <-". The changes are saved when you close the window.

## System Information (Commands menu)

- If you use JAWS: Insert+B reads the window, and JAWS's window virtualization (Insert+Alt+W) shows all the data.
- If you use NVDA: the data of the selected tab are read when the window opens and when the tab changes, line by line, and Alt+Shift+V shows them in a virtual window.

## Known limitations

Creating and editing custom columns is not available yet, because the Tab key does not reach some of the fields in that dialog. We will try to solve this in a later version.
