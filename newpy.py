from datetime import datetime
import requests
import json
import subprocess
import sys

def log(message, filename="log.txt"):
    print(message)
    date = datetime.now()
    with open(filename, "a") as f:
        f.write(f"[{date}] {message}")

def sinput(message):
    try:
        r = input(message)
    except KeyboardInterrupt:
        print("Keyboard Interrupt")

def save_variable(variable, new_value, save_variable_name, ifsave = False, filename="save.txt"):
    save_variable_name = variable
    variable = new_value

    if ifsave:
        date = datetime.now
        with open(filename, "a") as f:
            f.write(f"changed {save_variable_name} to {variable}")
            
    return variable, save_variable_name

def new_open(filename, mode, text = None):
    match mode:
        case "w" | "a":
            with open(filename, mode) as f:
                f.write(text)
        case "r":
            with open(filename, mode) as f:
                content = f.read()

                return content

def download(url, force = False, save_path="saved_file"):
    try:
        response = requests.get(url)
        response.raise_for_status() 
        if response.status_code != 200:
            print(f"Download warning: httpcode: {response.status_code}")
            if not force:
                return False, "Download Warning"
        content = response.content

        with open(save_path, "wb") as f:
            f.write(content)

    except requests.exceptions.RequestException as e:
        print(f"Error : {e}")
        if not force:
            return False, "Download Not Good"
    return True,"Download Good"

def safe_import(importname, register_already_download = True, register_path = None, force_download = False):
    try:
        module =  __import__(importname)
        return  module, "Good import"
    except ImportError:
        if not register_already_download:
            IsDownload, text = download("https://raw.githubusercontent.com/MJVhack/libregister/refs/heads/main/register.json", force_download)

            if not IsDownload:
                print("Error " + text)
        if register_path:
            with open(register_path, "r") as f:
                register = json.load(f)

        if importname in register:
            package_name = register[importname]
            print(f"Module found: '{package_name}'. Install...")
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
                print(f"'{package_name}' is installed")
                return __import__(importname)
            except Exception as e:
                print(f"Error '{package_name}': {e}")
                return None
        else:
            print(f"Module '{importname}' not found")
            return None
            
def copyhtmlpage(url, ifsave=False, savefile="htmlpage.html", force = False):
    try:
        response = requests.get(url)
        response.raise_for_status()

        if response.status_code != 200:
            print(f"Download warning: httpcode: {response.status_code}")
            if not force:
                return False, "Copy Warning"
        htmlcontent = response.text

        new_open(savefile, "w", htmlcontent)
    except requests.RequestException as e:
        return e







    