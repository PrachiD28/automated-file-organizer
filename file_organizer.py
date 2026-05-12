import os 
import shutil
import logging

folder="D://prachi//python//data-science//python_Series//fundamentals"

logging.basicConfig(filename="D://prachi//python//data-science//python_Series//organizer.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(message)s")

# Extension folders
folders = {
    ".txt": "Text_Files",
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "PDF_Files"
}
# os.walk() recursively traverses the folder and gives the current directory (root), its subdirectories (dirs), and files (files)
for root, dirs, files in os.walk(folder):
    for file in files:
        source=os.path.join(root,file)

        name,ext=os.path.splitext(file)
        for ext in folders:
            target_folder=os.path.join(folder,folders[ext])
            os.makedirs(target_folder, exist_ok=True)

            shutil.move(source,os.path.join(target_folder,file))

            logging.info(f"{file} to {target_folder}")
        else:
            logging.info(f"No action for {file}")


protected_folder={"Images","Text_Files","PDF_Files"}
for root, dirs, files in os.walk(folder,topdown=False):
    if os.path.basename(root) in protected_folder:   #os.path.basename() from os is used to extract the last part of a path, which is usually the file name or folder name.
        continue
    
    if not os.listdir(root):
        os.rmdir(root)
        logging.info(f"{root} is removed.")

    # if isempty(os.listdir(root)):   this is not wrong but python does noit have isempty function hence it generates error.
        # os.rmdir(root)

