import os
import shutil
import time
from datetime import datetime

# =========================================================

def formatted_f_name(src_dir, dst_dir) -> str:
    """This Method Will Formatted File/Folder Name."""

    new_name = ''

    date = datetime.today().strftime("%Y-%m-%d_%H-%M-%S")
    
    clean_name = os.path.normpath(src_dir)
    
    f_name = os.path.basename(clean_name)

    formatted_name = f"{f_name}_{date}"

    f_path = os.path.join(dst_dir, formatted_name)

    if os.path.exists(f_path):
        counter = 0

        while os.path.exists(f_path):
            counter += 1

            old_name = formatted_name
            new_name = f"{old_name}_{counter}"
            
            f_path = os.path.join(dst_dir, new_name)

    return new_name if new_name else formatted_name

# =========================================================

def is_inside_src(src_dir: str, dst_dir: str) -> bool:

    try:
        src_abs = os.path.abspath(src_dir)
        dst_abs = os.path.abspath(dst_dir)
        shared_path = os.path.commonpath([src_abs, dst_abs])
        
    except ValueError:
        return False

    if shared_path == src_abs:
        return True

    return False

# =========================================================

def copy_f(src_dir, dst_dir) -> None:
    """This Method Will Check Before Backup If The Source Directory And Backup Direction Exists
        And Copy All Files And Subdirectories."""

    if not os.path.isdir(src_dir):
        print("The Source Directory Does Not Exist.")
        print('-' * 50)

        return

    if not os.path.isdir(dst_dir):
        print("The Destination Directory Does Not Exist.")
        print('-' * 50)

        return
    
    if is_inside_src(src_dir, dst_dir):
        print("You Can Not Copy Inside The Source Directory.")
        print('-' * 50)

        return

    formatted_f = formatted_f_name(src_dir, dst_dir)

    backup_path = os.path.join(dst_dir, formatted_f)

    print('-' * 50)
    print("Please Wait\nWorking...")

    start_time = datetime.today().strftime("%H:%M:%S")

    shutil.copytree(src_dir, backup_path)

    file_counter = 0
    dir_counter = 0

    for root, dirs, names in os.walk(backup_path):

        for name in names:
            print(f"Copied File: {os.path.join(root, name)}")
            file_counter += 1

        for name in dirs:
            dir_counter += 1
    
    end_time = datetime.today().strftime("%H:%M:%S")

    if file_counter or dir_counter:

        print('-' * 50)
        print("- Copy Completed Successfully.")
        print('-' * 50)
        print(f"- {file_counter} Files Copied.")
        print(f"- {dir_counter} Directories Copied.")
        print(f"- {dir_counter + file_counter} Total Files And Directories Copied.")
    
        separate = "--------------------------------------------------"
        message = "Copy Completed Successfully."
        t_file = f"{file_counter} Files Copied."
        t_dir = f"{dir_counter} Directories Copied."
        total = f"{dir_counter + file_counter} Total Files And Directories Copied."

    else:
        print('-' * 50)
        print("- No Files/Folders Were Copied.")

        separate = "--------------------------------------------------"
        message = "No Files/Folders Were Copied."
        t_file = f"{file_counter} Files Copied."
        t_dir = f"{dir_counter} Directories Copied."
        total = f"{dir_counter + file_counter} Total Files And Directories Copied."

    print('-' * 50)
    print(f"Start => {start_time}")
    print(f"End => {end_time}")
    print('-' * 50)

    with open("backup_log.txt", 'a', encoding="utf-8") as file:
        file.write(f"{separate}\n")
        file.write(f"- {message}\n")
        file.write(f"- {time.ctime(time.time())}\n")
        file.write(f"- {backup_path}\n")
        file.write(f"- {t_file}\n")
        file.write(f"- {t_dir}\n")
        file.write(f"- {total}\n")

    return

# =========================================================

def compress_f(src_dir, dst_dir) -> None:

    if not os.path.isdir(src_dir):
        print("The Source Directory Does Not Exist.")
        print('-' * 50)

        return

    if not os.path.isdir(dst_dir):
        print("The Destination Directory Does Not Exist.")
        print('-' * 50)

        return

    if is_inside_src(src_dir, dst_dir):
        print("You Can Not Archive Inside The Source Directory.")
        print('-' * 50)

        return
    
    try:
        print("1- zip\n2- tar.xz")
        user_chosen = int(input("Choose From The Option [1/2]: "))
        print('-' * 50)

        if user_chosen == 1:
            archive_format = "zip"

        elif user_chosen == 2:
            archive_format = "xztar"

        else:
            raise ValueError            

    except ValueError:
        print('-' * 50)
        input("Please Choose From The Options Available Next Time.\nPress To Continue...")
        
        return

    formatted_f = formatted_f_name(src_dir, dst_dir)

    backup_path = os.path.join(dst_dir, formatted_f)

    full_name = f"{formatted_f}.{'tar.xz' if archive_format == 'xztar' else archive_format}"

    f_path = os.path.join(dst_dir, full_name)

    if os.path.exists(f_path):
        counter = 0

        while os.path.exists(f_path):
            counter += 1
    
            old_name = formatted_f
            
            new_formatted_name = f"{old_name}_{counter}"

            new_name = f"{old_name}_{counter}.{'tar.xz' if archive_format == 'xztar' else archive_format}"

            f_path = os.path.join(dst_dir, new_name)

        backup_path = os.path.join(dst_dir, new_formatted_name)

    input(f"archive_format: {'tar.xz' if archive_format == 'xztar' else archive_format}.\nPress anykey to make archive file...")

    print('-' * 50)
    print("Please Wait\nWorking...")

    start_time = datetime.today().strftime("%H:%M:%S")

    shutil.make_archive(backup_path, archive_format, src_dir)

    end_time = datetime.today().strftime("%H:%M:%S")

    if os.path.exists(f_path):
        print('-' * 50)
        print("- Compress Completed Successfully.")

        separate = "--------------------------------------------------"
        message = "Compress Completed Successfully."
        path = f_path

    else:
        print('-' * 50)
        print("- Something Has Wrong.")
        
        separate = "--------------------------------------------------"
        message = "Something Has Wrong."
        path = ''

    print('-' * 50)
    print(f"Start => {start_time}")
    print(f"End => {end_time}")
    print('-' * 50)

    with open("backup_log.txt", 'a', encoding="utf-8") as file:
        file.write(f"{separate}\n")
        file.write(f"- {message}\n")
        file.write(f"- {time.ctime(time.time())}\n")
        file.write(f"- {path}\n")

    return

# =========================================================
# Created By Dark Knight:-

# print(os.path.dirname("/home/dark-knight/Downloads/Documents/cpu_info.txt"))
# print(os.path.basename("/home/dark-knight/Downloads/Documents"))