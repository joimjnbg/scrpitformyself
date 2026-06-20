Make it a Literal One-Click Macro (Optional Windows Tip)
If you never want to type python items.py into a terminal prompt again, 
you can turn this file into a double-clickable desktop icon:Right-click your Windows Desktop and select New -> Text Document.Paste this single line inside the new notepad
file:cmdpython "C:\Your_Folder_Path_To_Script\items.py"
pause
Use code with caution.
(Be sure to put the actual path to where your items.py file is saved inside those quotes).Click File ->
Save As...Change the file name to FixMyMusic.bat (making sure the extension changes from .txt to .bat) 
and click save.Now, whenever you double-click FixMyMusic.bat on your desktop, it will open the console,
handle the pip setup, scan the Bookworm folders, and report completion entirely on autopilot!
