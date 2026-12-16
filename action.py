import webbrowser
import subprocess

def open_website(site):
    
    websites ={
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "stackoverflow": "https://stackoverflow.com",
        "wikipedia": "https://www.wikipedia.org",
    }
    
    if site in websites:
        webbrowser.open(websites[site])
        return f"Opening {site}"
    else:
        print("Website not found.")



# app opeing
def open_app(app):
    
    apps = {
        "calculator": "calc.exe",
        "notepad": "notepad.exe"
    }

    if app in apps:
        subprocess.Popen(apps[app])
        return f"Opening {app}"
    else:
        return "App not found"