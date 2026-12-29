from pathlib import Path 
test_folder_path = Path("test folder")
"""
#show the current working directory 


print(test_folder_path)
print(test_folder_path.exists())
print(Path.cwd())
print(test_folder_path.resolve())
"""
# mapping file to folder with their extension
extension_mapping = {
    #Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".rtf": "Documents",
    ".txt": "Documents",
    #Presentations 
    ".ppt": "Presentations",
    ".pptx": "Presentations",
    ".dps": "Presentations",
    #Spreadsheets
    ".csv": "Spreadsheets", 
    ".xlsx": "Spreadsheets", 
    ".et": "Spreadsheets", 
    #Images 
    ".jpg": "Images",
    ".gif": "Images",
    ".png": "Images",
    ".svg": "Images",
    #Audio 
    ".mp4": "Audio",
    ".wav": "Audio",
    #Videos
    ".mp3": "Videos",
    ".mkv": "Videos", 
    #Archives 
    ".zip": "Archives",
    ".rar": "Archives",
} 
#list the file 
for item in test_folder_path.iterdir():
    if item.is_file():
      destination = extension_mapping.get(item.suffix.lower(), "Others")
      print(f"{item.name} -> {destination}")
 
