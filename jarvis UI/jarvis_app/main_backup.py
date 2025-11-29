# ====================================

# JARVIS - Complete Module Imports

# ====================================


# Standard Library Modules

import sys
import os

import json
import logging

import threading
import time
import re

import subprocess

import webbrowser

import shutil
from datetime import datetime

from pathlib import Path


# PyQt5 GUI Framework - Core Components

from PyQt5.QtWidgets import (

    QApplication,          # Main application class

    QMainWindow,           # Main window class

    QWidget,               # Base widget class

    QVBoxLayout,           # Vertical layout

    QHBoxLayout,           # Horizontal layout

    QGridLayout,           # Grid layout

    QSplitter,             # Splitter widget

    QFrame,                # Frame widget
)


# PyQt5 GUI Framework - Input & Display Widgets

from PyQt5.QtWidgets import (

    QPushButton,           # Button widget

    QLabel,                # Label widget

    QLineEdit,             # Single-line text input

    QTextEdit,             # Multi-line text editor

    QComboBox,             # Dropdown selector

    QSlider,               # Slider widget

    QListWidget,           # List display widget

    QListWidgetItem,       # List item widget

    QTabWidget,            # Tabbed interface
)


# PyQt5 GUI Framework - Dialogs & Menus

from PyQt5.QtWidgets import (

    QFileDialog,           # File selection dialog

    QMessageBox,           # Message dialog

    QInputDialog,          # Input dialog

    QDialog,               # Custom dialog base class

    QMenu,                 # Menu widget

    QAction,               # Menu action

    QSystemTrayIcon,       # System tray icon
)


# PyQt5 Core - Signals, Threading, and Events

from PyQt5.QtCore import (

    Qt,                    # Qt constants

    QTimer,                # Timer for periodic tasks

    QThread,               # Threading support

    QObject,               # Base object with signal support

    pyqtSignal,            # Signal decorator

    QSize,                 # Size object

    QSize as QCoreSize,    # Size alias
)


# PyQt5 GUI - Fonts, Colors, and Icons

from PyQt5.QtGui import (

    QFont,                 # Font configuration

    QColor,                # Color definition

    QPixmap,               # Image/pixmap handling

    QIcon,                 # Icon handling

    QImage,                # Image class
)


# Third-Party Libraries - Web & API

import requests            # HTTP requests library

from bs4 import BeautifulSoup  # HTML parsing


# Third-Party Libraries - Text-to-Speech & Voice Recognition

import pyttsx3             # Text-to-speech engine

try:

    import speech_recognition as sr  # Speech recognition API

except Exception as e:

    sr = None
    import logging as _logging

    _logging.getLogger(__name__).warning(f"speech_recognition not available: {e}")


# Third-Party Libraries - Audio Processing (optional)

try:

    import numpy as np         # Numerical computing

except Exception as e:

    librosa = None

    np = None
    import logging as _logging

    _logging.getLogger(__name__).warning(f"Optional audio libraries not available: {e}")


# Third-Party Libraries - System Automation

import pywhatkit as kit    # WhatsApp automation

import pyautogui           # GUI automation


# Third-Party Libraries - Audio I/O

try:

    import pyaudio         # Audio input/output

except ImportError:

    logger = logging.getLogger(__name__)

    logger.warning("PyAudio not available - audio recording disabled")


# Project Custom Modules

from code_generator import CodeGenerator

# voice_profiles imported lazily (may be optional on some systems)

from ppt_generator import PowerPointGenerator


# Configure logging

logging.basicConfig(

    level=logging.INFO,

    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',

    handlers=[

        logging.FileHandler('jarvis.log'),

        logging.StreamHandler()

    ]
)

logger = logging.getLogger(__name__)


# Application metadata

APP_VERSION = "2.1.0"

APP_NAME = "JARVIS"

APP_AUTHOR = "Your Name"

CONFIG_FILE = "jarvis_config.json"


# Signals for thread communication

class JarvisSignals(QObject):

    response_ready = pyqtSignal(str)

    listening = pyqtSignal(bool)

    status_changed = pyqtSignal(str)


class ConfigManager:

    """Manage application configuration"""
    

    def __init__(self, config_file=CONFIG_FILE):

        self.config_file = config_file

        self.config = self.load_config()
    

    def load_config(self):

        """Load configuration from file"""

        if Path(self.config_file).exists():

            try:

                with open(self.config_file, 'r') as f:

                    return json.load(f)

            except Exception as e:

                logger.error(f"Failed to load config: {e}")
        return self.get_default_config()
    

    def get_default_config(self):

        """Get default configuration"""

        return {

            "version": APP_VERSION,

            "window": {

                "width": 1200,

                "height": 800,

                "x": 100,

                "y": 100,

                "maximized": False

            },

            "voice": {

                "speed": 150,

                "volume": 0.9,

                "gender": "female",

                "auto_listen": False

            },

            "theme": "dark",

            "auto_start": False,

            "check_updates": True,

            "last_profile": "Guest",

            "debug_mode": False

        }
    

    def save_config(self):

        """Save configuration to file"""

        try:

            with open(self.config_file, 'w') as f:

                json.dump(self.config, f, indent=4)

            logger.info("Configuration saved successfully")

        except Exception as e:

            logger.error(f"Failed to save config: {e}")
    

    def get(self, key, default=None):

        """Get configuration value"""

        keys = key.split('.')

        value = self.config

        for k in keys:

            if isinstance(value, dict):

                value = value.get(k)

            else:
                return default

        return value if value is not None else default
    

    def set(self, key, value):

        """Set configuration value"""

        keys = key.split('.')

        config = self.config

        for k in keys[:-1]:

            if k not in config:

                config[k] = {}

            config = config[k]

        config[keys[-1]] = value

        self.save_config()


class VoiceThread(QThread):

    """Thread for handling voice recognition"""

    response = pyqtSignal(str)

    listening = pyqtSignal(bool)

    identified_user = pyqtSignal(str)  # New signal for speaker identification
    

    def __init__(self, voice_manager=None):
        super().__init__()

        self.voice_manager = voice_manager

        self.temp_audio_path = "temp_audio.wav"
    

    def run(self):

        try:

            self.listening.emit(True)

            recognizer = sr.Recognizer()
            

            with sr.Microphone() as source:

                self.listening.emit(True)

                audio = recognizer.listen(source, timeout=10)

                self.listening.emit(False)
            

            # Save audio for speaker identification

            if self.voice_manager:

                with open(self.temp_audio_path, "wb") as f:

                    f.write(audio.get_wav_data())
                

                # Try to identify speaker

                speaker, confidence = self.voice_manager.identify_speaker(self.temp_audio_path)

                if speaker:

                    self.identified_user.emit(f"{speaker} ({confidence:.2%})")
            

            # Convert speech to text

            text = recognizer.recognize_google(audio)

            self.response.emit(text)
            

        except sr.UnknownAudioException:

            self.listening.emit(False)

            self.response.emit("Could not understand audio")

        except sr.RequestError:

            self.listening.emit(False)

            self.response.emit("Speech recognition service error")

        except Exception as e:

            self.listening.emit(False)

            self.response.emit(f"Error: {str(e)}")


class JarvisAI:

    """Main JARVIS AI Engine"""
    

    def __init__(self):

        self.engine = pyttsx3.init()

        self.engine.setProperty('rate', 150)

        self.engine.setProperty('volume', 0.9)

        self.commands_log = []

        self.code_generator = CodeGenerator()

        # Initialize voice profile manager lazily to avoid import-time errors

        try:

            from voice_profiles import VoiceProfileManager

            self.voice_profile_manager = VoiceProfileManager()

        except Exception as e:

            self.voice_profile_manager = None

            logging.getLogger(__name__).warning(f"VoiceProfileManager not available: {e}")

        # Try to set a preferred female voice by default if available

        try:

            self.set_voice_by_gender('female')

        except Exception:
            pass
        

    def speak(self, text):

        """Convert text to speech"""

        try:

            self.engine.say(text)

            self.engine.runAndWait()

        except Exception as e:

            print(f"Speech error: {e}")


    def set_voice_by_gender(self, gender='female'):

        """Select and set a voice matching the requested gender if available.


        gender: 'female', 'male', or 'default'
        """

        try:

            voices = self.engine.getProperty('voices') or []

        except Exception:
            return


        gender = (gender or 'female').lower()

        # Normalize target keywords

        target = gender

        # Search for best match

        chosen = None

        for v in voices:

            name = (getattr(v, 'name', '') or '').lower()

            vid = (getattr(v, 'id', '') or '').lower()

            try:

                # Some voice objects may have gender attribute

                vgender = getattr(v, 'gender', None)

                if vgender:

                    if isinstance(vgender, str) and target in vgender.lower():

                        chosen = v

                        break

            except Exception:
                pass

            if target in name or target in vid:

                chosen = v

                break


        # Fallback heuristics: look for common female names or 'zira' on Windows

        if not chosen and target == 'female':

            for v in voices:

                lname = (getattr(v, 'name', '') or '').lower()

                if any(k in lname for k in ['zira', 'female', 'anna', 'sara', 'sarah', 'alice', 'linda']):

                    chosen = v

                    break


        if chosen:

            try:

                self.engine.setProperty('voice', chosen.id)

                logging.getLogger(__name__).info(f"Voice set to {getattr(chosen,'name',chosen.id)}")

            except Exception:
                pass

        else:

            logging.getLogger(__name__).info("No matching gendered voice found; leaving default voice")
    

    def get_weather(self, city="New York"):

        """Get current weather"""

        try:

            url = f"https://wttr.in/{city}?format=3"

            response = requests.get(url, timeout=5)

            return response.text.strip()

        except:

            return f"Could not fetch weather for {city}"
    

    def get_time(self):

        """Get current time"""

        return datetime.now().strftime("%A, %B %d, %Y - %I:%M:%S %p")
    

    def get_date(self):

        """Get current date"""

        return datetime.now().strftime("%A, %B %d, %Y")
    

    def get_news(self):

        """Get latest news headlines"""

        try:

            url = "https://news.ycombinator.com/"

            response = requests.get(url, timeout=5)

            soup = BeautifulSoup(response.content, 'html.parser')

            headlines = soup.find_all('span', class_='titleline')[:5]

            news_list = [h.get_text() for h in headlines]

            return "\n".join([f"{i+1}. {n}" for i, n in enumerate(news_list)])

        except:

            return "Could not fetch news"
    

    def system_status(self):

        """Get system status"""
        import psutil

        try:

            cpu_percent = psutil.cpu_percent(interval=1)

            memory = psutil.virtual_memory()

            battery = psutil.sensors_battery()
            

            status = f"""

System Status:

CPU: {cpu_percent}%

Memory: {memory.percent}%

Available: {memory.available / (1024**3):.2f} GB

Battery: {battery.percent}% {'(Charging)' if battery.power_plugged else '(Discharging)'}
            """
            return status.strip()

        except:

            return "Could not fetch system status"
    

    def search_web(self, query):

        """Search the web"""

        try:

            url = f"https://www.google.com/search?q={query}"

            return f"Searching for: {query}\nVisit: {url}"

        except:

            return "Could not perform search"
    

    def get_ip_address(self):

        """Get public IP address"""

        try:

            response = requests.get('https://api.ipify.org?format=json', timeout=5)

            ip = response.json()['ip']

            return f"Your IP Address: {ip}"

        except:

            return "Could not fetch IP address"
    

    def play_youtube(self, query):

        """Play video on YouTube"""

        try:

            kit.playonyt(query)

            return f"Sure! I'm opening YouTube and playing '{query}' for you right now."

        except Exception as e:

            return f"Sorry, I couldn't play that video. There was an issue: {str(e)}"
    

    def pause_youtube(self):

        """Pause YouTube video"""

        try:

            pyautogui.press('k')  # YouTube shortcut for pause/play

            return "Alright, I've paused the video for you."

        except:

            return "I couldn't pause the video. Make sure YouTube is open in your browser."
    

    def resume_youtube(self):

        """Resume YouTube video"""

        try:

            pyautogui.press('k')  # YouTube shortcut for pause/play

            return "Got it! Resuming the video now."

        except:

            return "I couldn't resume the video. Make sure YouTube is open in your browser."
    

    def volume_up_youtube(self):

        """Increase YouTube volume"""

        try:

            pyautogui.press('up')  # YouTube shortcut for volume up

            return "Turning up the volume for you!"

        except:

            return "I couldn't adjust the volume. Make sure YouTube is open."
    

    def volume_down_youtube(self):

        """Decrease YouTube volume"""

        try:

            pyautogui.press('down')  # YouTube shortcut for volume down

            return "Lowering the volume now."

        except:

            return "I couldn't adjust the volume. Make sure YouTube is open."
    

    def skip_forward_youtube(self):

        """Skip forward in YouTube video"""

        try:

            pyautogui.press('l')  # YouTube shortcut to skip forward 10 seconds

            return "Skipping ahead 10 seconds!"

        except:

            return "I couldn't skip forward. Make sure YouTube is open."
    

    def skip_backward_youtube(self):

        """Skip backward in YouTube video"""

        try:

            pyautogui.press('j')  # YouTube shortcut to skip backward 10 seconds

            return "Going back 10 seconds for you."

        except:

            return "I couldn't skip backward. Make sure YouTube is open."
    

    def fullscreen_youtube(self):

        """Toggle fullscreen on YouTube"""

        try:

            pyautogui.press('f')  # YouTube shortcut for fullscreen

            return "Switching to fullscreen mode!"

        except:

            return "I couldn't toggle fullscreen. Make sure YouTube is open."
    

    def mute_youtube(self):

        """Mute/unmute YouTube"""

        try:

            pyautogui.press('m')  # YouTube shortcut for mute

            return "Done! I've toggled the mute."

        except:

            return "I couldn't mute the video. Make sure YouTube is open."
    

    def create_program(self, description, language="python", editor="auto"):

        """Generate a program based on description"""

        return self.code_generator.create_program(description, language, editor)
    

    def generate_code(self, description, language):

        """Generate code based on description and language"""

        templates = {

            "python": {

                "calculator": '''# Simple Calculator Program

def add(x, y):

    return x + y


def subtract(x, y):

    return x - y


def multiply(x, y):

    return x * y


def divide(x, y):

    if y == 0:

        return "Error: Division by zero"

    return x / y


def main():

    print("Simple Calculator")

    print("1. Add")

    print("2. Subtract")

    print("3. Multiply")

    print("4. Divide")
    

    choice = input("Enter choice (1/2/3/4): ")
    

    num1 = float(input("Enter first number: "))

    num2 = float(input("Enter second number: "))
    

    if choice == '1':

        print(f"Result: {add(num1, num2)}")

    elif choice == '2':

        print(f"Result: {subtract(num1, num2)}")

    elif choice == '3':

        print(f"Result: {multiply(num1, num2)}")

    elif choice == '4':

        print(f"Result: {divide(num1, num2)}")

    else:

        print("Invalid choice")


if __name__ == "__main__":
    main()

''',

                "todo": '''# Simple To-Do List Application

import json
import os


class TodoList:

    def __init__(self, filename="todos.json"):

        self.filename = filename

        self.todos = self.load_todos()
    

    def load_todos(self):

        if os.path.exists(self.filename):

            with open(self.filename, 'r') as f:

                return json.load(f)

        return []
    

    def save_todos(self):

        with open(self.filename, 'w') as f:

            json.dump(self.todos, f, indent=2)
    

    def add_task(self, task):

        self.todos.append({"task": task, "done": False})

        self.save_todos()

        print(f"Added: {task}")
    

    def view_tasks(self):

        if not self.todos:

            print("No tasks yet!")
            return
        

        print("\\nYour To-Do List:")

        for i, todo in enumerate(self.todos, 1):

            status = "✓" if todo["done"] else "○"

            print(f"{i}. [{status}] {todo['task']}")
    

    def complete_task(self, index):

        if 0 <= index < len(self.todos):

            self.todos[index]["done"] = True

            self.save_todos()

            print(f"Completed: {self.todos[index]['task']}")

        else:

            print("Invalid task number")
    

    def delete_task(self, index):

        if 0 <= index < len(self.todos):

            task = self.todos.pop(index)

            self.save_todos()

            print(f"Deleted: {task['task']}")

        else:

            print("Invalid task number")


def main():

    todo_list = TodoList()
    

    while True:

        print("\\n--- To-Do List ---")

        print("1. View tasks")

        print("2. Add task")

        print("3. Complete task")

        print("4. Delete task")

        print("5. Exit")
        

        choice = input("\\nChoose an option: ")
        

        if choice == '1':

            todo_list.view_tasks()

        elif choice == '2':

            task = input("Enter task: ")

            todo_list.add_task(task)

        elif choice == '3':

            todo_list.view_tasks()

            index = int(input("Enter task number to complete: ")) - 1

            todo_list.complete_task(index)

        elif choice == '4':

            todo_list.view_tasks()

            index = int(input("Enter task number to delete: ")) - 1

            todo_list.delete_task(index)

        elif choice == '5':

            print("Goodbye!")

            break

        else:

            print("Invalid choice")


if __name__ == "__main__":
    main()

''',

                "web scraper": '''# Simple Web Scraper

import requests

from bs4 import BeautifulSoup


def scrape_website(url):

    """Scrape basic information from a website"""

    try:

        response = requests.get(url, timeout=10)
        response.raise_for_status()
        

        soup = BeautifulSoup(response.content, 'html.parser')
        

        # Get title

        title = soup.find('title')

        print(f"Title: {title.string if title else 'No title found'}")
        

        # Get all headings

        print("\\nHeadings:")

        for i, heading in enumerate(soup.find_all(['h1', 'h2', 'h3'])[:10], 1):

            print(f"{i}. {heading.get_text().strip()}")
        

        # Get all links

        print("\\nLinks:")

        for i, link in enumerate(soup.find_all('a', href=True)[:10], 1):

            print(f"{i}. {link.get('href')}")
        

    except Exception as e:

        print(f"Error scraping website: {e}")


def main():

    print("Simple Web Scraper")

    url = input("Enter website URL: ")

    scrape_website(url)


if __name__ == "__main__":
    main()

''',

                "default": '''# Python Program

# Generated by JARVIS


def main():

    """Main function"""

    print("Hello from JARVIS!")

    print(f"Program: {description}")
    

    # Add your code here
    pass


if __name__ == "__main__":
    main()

'''

            },

            "javascript": {

                "default": '''// JavaScript Program

// Generated by JARVIS


function main() {

    console.log("Hello from JARVIS!");

    console.log("Program: {description}");
    

    // Add your code here

}


main();

'''

            },

            "html": {

                "default": '''<!DOCTYPE html>

<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Generated by JARVIS</title>

    <style>

        body {

            font-family: Arial, sans-serif;

            max-width: 800px;

            margin: 50px auto;

            padding: 20px;

            background-color: #f0f0f0;

        }

        .container {

            background-color: white;

            padding: 30px;

            border-radius: 10px;

            box-shadow: 0 2px 10px rgba(0,0,0,0.1);

        }

        h1 {

            color: #333;

        }

    </style>

</head>

<body>

    <div class="container">

        <h1>Hello from JARVIS!</h1>

        <p>This page was generated by JARVIS AI Assistant.</p>

        <p>Program: {description}</p>

    </div>

</body>

</html>

'''

            }

        }
        

        # Find matching template

        desc_lower = description.lower()
        

        if language == "python":

            if "calculator" in desc_lower or "calc" in desc_lower:

                return templates["python"]["calculator"]

            elif "todo" in desc_lower or "task" in desc_lower:

                return templates["python"]["todo"]

            elif "scraper" in desc_lower or "scrape" in desc_lower or "web" in desc_lower:

                return templates["python"]["web scraper"]

            else:

                return templates["python"]["default"].replace("{description}", description)
        

        elif language == "javascript":

            return templates["javascript"]["default"].replace("{description}", description)
        

        elif language == "html":

            return templates["html"]["default"].replace("{description}", description)
        

        else:

            return f"# {language.upper()} Program\n# Generated by JARVIS\n# {description}\n\n# Add your code here\n"
    

    def open_in_editor(self, filepath, editor="auto"):

        """Open file in VS Code or Kiro"""

        try:

            if editor == "auto":

                # Try Kiro first, then VS Code

                editors = ["kiro", "code"]

            elif editor.lower() == "kiro":

                editors = ["kiro"]

            elif editor.lower() in ["vscode", "code"]:

                editors = ["code"]

            else:

                editors = ["code", "kiro"]
            

            for ed in editors:

                try:

                    subprocess.Popen([ed, filepath])

                    return f"Successfully opened in {ed.upper()}!"

                except FileNotFoundError:
                    continue
            

            # If no editor found, open with default

            os.startfile(filepath)

            return "Opened with default editor."
            

        except Exception as e:

            return f"Could not open editor: {str(e)}"
    

    def perform_command(self, command):

        """Process natural language commands with human-like responses"""

        command = command.lower().strip()
        self.commands_log.append(command)
        

        # Greetings

        if any(word in command for word in ['hello', 'hi', 'hey', 'good morning', 'good evening']):

            return "Hello! I'm JARVIS, your personal assistant. How can I help you today?"
        

        # Thank you

        elif any(word in command for word in ['thank', 'thanks']):

            return "You're very welcome! I'm always here to help."
        

        # How are you

        elif any(word in command for word in ['how are you', 'how do you do']):

            return "I'm functioning perfectly, thank you for asking! All systems are operational. How can I assist you?"
        

        # Time

        elif any(word in command for word in ['time', 'what time']):

            return f"The current time is {self.get_time()}"
        

        # Date

        elif any(word in command for word in ['date', 'what date', 'today']):

            return f"Today is {self.get_date()}"
        

        # Weather

        elif any(word in command for word in ['weather', 'forecast']):

            city = "New York"

            for word in command.split():

                if len(word) > 3 and word not in ['weather', 'forecast', 'what', 'whats', 'the']:

                    city = word.capitalize()

            weather_info = self.get_weather(city)

            return f"Here's the weather information for {city}: {weather_info}"
        

        # News

        elif any(word in command for word in ['news', 'headlines']):

            return f"Let me get the latest headlines for you:\n\n{self.get_news()}"
        

        # System status

        elif any(word in command for word in ['system', 'status', 'performance']):

            return f"Here's your system status:\n{self.system_status()}"
        

        # Search

        elif any(word in command for word in ['search', 'google', 'find']):

            query = command.replace('search', '').replace('google', '').replace('find', '').strip()

            if query:

                return f"I'll search that for you right away.\n{self.search_web(query)}"

            else:

                return "What would you like me to search for?"
        

        # IP Address

        elif any(word in command for word in ['ip', 'address']):
            return self.get_ip_address()
        

        # YouTube - Play

        elif any(word in command for word in ['play', 'youtube']):

            # Extract what to play

            query = command.replace('play', '').replace('youtube', '').replace('on youtube', '').strip()

            if query:

                return self.play_youtube(query)

            else:

                return "What would you like me to play on YouTube?"
        

        # YouTube - Pause

        elif any(word in command for word in ['pause', 'stop']):

            return self.pause_youtube()
        

        # YouTube - Resume

        elif any(word in command for word in ['resume', 'continue', 'unpause']):

            return self.resume_youtube()
        

        # YouTube - Volume up

        elif any(word in command for word in ['volume up', 'louder', 'increase volume']):

            return self.volume_up_youtube()
        

        # YouTube - Volume down

        elif any(word in command for word in ['volume down', 'quieter', 'decrease volume', 'lower volume']):

            return self.volume_down_youtube()
        

        # YouTube - Skip forward

        elif any(word in command for word in ['skip', 'forward', 'next']):

            return self.skip_forward_youtube()
        

        # YouTube - Skip backward

        elif any(word in command for word in ['back', 'backward', 'rewind', 'previous']):

            return self.skip_backward_youtube()
        

        # YouTube - Fullscreen

        elif any(word in command for word in ['fullscreen', 'full screen']):

            return self.fullscreen_youtube()
        

        # YouTube - Mute

        elif any(word in command for word in ['mute', 'unmute', 'silence']):

            return self.mute_youtube()
        

        # Create program

        elif any(word in command for word in ['create', 'make', 'generate', 'write']) and any(word in command for word in ['program', 'code', 'script', 'app', 'application']):

            # Extract language if specified

            language = "python"

            if "python" in command:

                language = "python"

            elif "javascript" in command or "js" in command:

                language = "javascript"

            elif "html" in command:

                language = "html"

            elif "java" in command:

                language = "java"

            elif "cpp" in command or "c++" in command:

                language = "cpp"
            

            # Extract description

            description = command

            for word in ['create', 'make', 'generate', 'write', 'program', 'code', 'script', 'app', 'application', 'in', 'using', language]:

                description = description.replace(word, '')

            description = description.strip() or "custom program"
            

            # Determine editor preference

            editor = "auto"

            if "vscode" in command or "vs code" in command:

                editor = "vscode"

            elif "kiro" in command:

                editor = "kiro"
            

            filepath, message = self.create_program(description, language, editor)
            

            if filepath:

                return f"Perfect! {message}"

            else:

                return message  # Error message
        

        # Open in editor

        elif any(word in command for word in ['open', 'launch']) and any(word in command for word in ['vscode', 'code', 'kiro', 'editor']):

            return "Please specify a file to open, or create a new program first!"
        

        # Who are you

        elif any(word in command for word in ['who are you', 'what are you']):

            return "I'm JARVIS, your Just A Rather Very Intelligent System. I'm here to assist you with various tasks like controlling YouTube, checking weather, news, system status, creating programs, and much more!"
        

        # Help

        elif any(word in command for word in ['help', 'what can you do']):

            return """I can help you with many things! Here are some examples:


🎵 YouTube Control
:
- "Play [song/video name] on YouTube"

- "Pause" / "Resume"

- "Volume up" / "Volume down"

- "Skip forward" / "Go back"

- "Fullscreen" / "Mute"


💻 Code Generation
:
- "Create a calculator program"

- "Make a todo list app"

- "Generate a web scraper in Python"

- "Write a JavaScript program"

- "Create an HTML page"


📊 Information
:
- "What's the time?"

- "What's the date?"

- "Weather in [city]"

- "Latest news"

- "System status"


🔍 Search
:
- "Search for [anything]"

- "Find [anything]"


Just talk to me naturally, and I'll understand!"""
        

        else:

            return "I'm not sure I understood that. Try saying 'help' to see what I can do, or just talk to me naturally about what you need!"


class JarvisGUI(QMainWindow):

    """Main JARVIS GUI Application"""
    

    def __init__(self):
        super().__init__()

        self.jarvis = JarvisAI()

        self.voice_thread = None

        self.current_user = "Guest"

        self.config = ConfigManager()
        
        # Initialize history_list as None, will be created in create_settings_tab
        self.history_list = None
        
        self.init_ui()

        self.setup_menu_bar()

        self.setup_tray_icon()
        self.setup_timer()

        self.restore_window_state()

        logger.info(f"JARVIS {APP_VERSION} started successfully")
        

    def init_ui(self):

        """Initialize the GUI"""

        self.setWindowTitle(f"{APP_NAME} - Intelligent System v{APP_VERSION}")

        self.setGeometry(100, 100, 1200, 800)

        self.setStyleSheet(self.get_dark_stylesheet())
        

        # Set window icon (if available)

        try:

            icon = QIcon()

            self.setWindowIcon(icon)

        except:
            pass
        

        # Main widget

        main_widget = QWidget()

        self.setCentralWidget(main_widget)
        

        # Main layout

        main_layout = QHBoxLayout(main_widget)

        main_layout.setContentsMargins(0, 0, 0, 0)

        main_layout.setSpacing(0)
        

        # Sidebar

        sidebar = self.create_sidebar()

        main_layout.addWidget(sidebar, 1)
        

        # Content area

        content = self.create_content_area()

        main_layout.addWidget(content, 4)
    

    def setup_menu_bar(self):

        """Setup professional menu bar"""

        menubar = self.menuBar()

        menubar.setStyleSheet("""

            QMenuBar {

                background-color: #1a2332;

                color: #00ff00;

                border-bottom: 1px solid #00ff00;

            }

            QMenuBar::item:selected {

                background-color: #00ff00;

                color: #0a1428;

            }

            QMenu {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

            }

            QMenu::item:selected {

                background-color: #00ff00;

                color: #0a1428;

            }
        """)
        

        # File menu

        file_menu = menubar.addMenu("File")
        

        new_profile_action = QAction("New Voice Profile", self)

        new_profile_action.setShortcut("Ctrl+N")

        new_profile_action.triggered.connect(self.create_voice_profile)

        file_menu.addAction(new_profile_action)
        

        open_profile_action = QAction("Open Profile", self)

        open_profile_action.setShortcut("Ctrl+O")

        open_profile_action.triggered.connect(self.load_voice_profile)

        file_menu.addAction(open_profile_action)
        

        file_menu.addSeparator()
        

        export_history_action = QAction("Export Command History", self)

        export_history_action.triggered.connect(self.export_history)

        file_menu.addAction(export_history_action)
        

        export_ppt_action = QAction("Export as PowerPoint", self)

        export_ppt_action.setShortcut("Ctrl+P")

        export_ppt_action.triggered.connect(self.export_to_powerpoint)

        file_menu.addAction(export_ppt_action)
        

        file_menu.addSeparator()
        

        exit_action = QAction("Exit", self)

        exit_action.setShortcut("Ctrl+Q")

        exit_action.triggered.connect(self.close_application)

        file_menu.addAction(exit_action)
        

        # Edit menu

        edit_menu = menubar.addMenu("Edit")
        

        clear_history_action = QAction("Clear History", self)

        clear_history_action.setShortcut("Ctrl+H")

        clear_history_action.triggered.connect(self.clear_history)

        edit_menu.addAction(clear_history_action)
        

        edit_menu.addSeparator()
        

        preferences_action = QAction("Preferences", self)

        preferences_action.setShortcut("Ctrl+,")

        preferences_action.triggered.connect(self.show_preferences)

        edit_menu.addAction(preferences_action)
        

        # View menu

        view_menu = menubar.addMenu("View")
        

        reset_window_action = QAction("Reset Window Layout", self)

        reset_window_action.triggered.connect(self.reset_window_layout)

        view_menu.addAction(reset_window_action)
        

        view_menu.addSeparator()
        

        voice_tab_action = QAction("Voice Tab", self)

        voice_tab_action.setShortcut("Ctrl+1")

        voice_tab_action.triggered.connect(self.show_voice_tab)

        view_menu.addAction(voice_tab_action)
        

        youtube_tab_action = QAction("YouTube Tab", self)

        youtube_tab_action.setShortcut("Ctrl+2")

        youtube_tab_action.triggered.connect(self.show_youtube_tab)

        view_menu.addAction(youtube_tab_action)
        

        search_tab_action = QAction("Search Tab", self)

        search_tab_action.setShortcut("Ctrl+3")

        search_tab_action.triggered.connect(self.show_search_tab)

        view_menu.addAction(search_tab_action)
        

        # Tools menu

        tools_menu = menubar.addMenu("Tools")
        

        system_status_action = QAction("System Status", self)

        system_status_action.setShortcut("F5")

        system_status_action.triggered.connect(self.show_status_tab)

        tools_menu.addAction(system_status_action)
        

        news_action = QAction("News", self)

        news_action.triggered.connect(self.show_news_tab)

        tools_menu.addAction(news_action)
        

        weather_action = QAction("Weather", self)

        weather_action.triggered.connect(self.show_weather_tab)

        tools_menu.addAction(weather_action)
        

        tools_menu.addSeparator()
        

        debug_log_action = QAction("Show Debug Log", self)

        debug_log_action.triggered.connect(self.show_debug_log)

        tools_menu.addAction(debug_log_action)
        

        # Help menu

        help_menu = menubar.addMenu("Help")
        

        about_action = QAction("About JARVIS", self)

        about_action.triggered.connect(self.show_about)

        help_menu.addAction(about_action)
        

        help_action = QAction("Help & Keyboard Shortcuts", self)

        help_action.setShortcut("F1")

        help_action.triggered.connect(self.show_help)

        help_menu.addAction(help_action)
        

        help_menu.addSeparator()
        

        check_updates_action = QAction("Check for Updates", self)

        check_updates_action.triggered.connect(self.check_for_updates)

        help_menu.addAction(check_updates_action)
    

    def setup_tray_icon(self):

        """Setup system tray integration"""

        self.tray_icon = QSystemTrayIcon(self)
        

        tray_menu = QMenu()
        

        show_action = tray_menu.addAction("Show JARVIS")

        show_action.triggered.connect(self.show_from_tray)
        

        hide_action = tray_menu.addAction("Hide JARVIS")

        hide_action.triggered.connect(self.hide_to_tray)
        

        tray_menu.addSeparator()
        

        exit_action = tray_menu.addAction("Exit")

        exit_action.triggered.connect(self.close_application)
        

        self.tray_icon.setContextMenu(tray_menu)

        self.tray_icon.show()
        

        # Connect tray icon activation

        self.tray_icon.activated.connect(self.tray_icon_activated)
    

    def tray_icon_activated(self, reason):

        """Handle tray icon activation"""

        if reason == QSystemTrayIcon.DoubleClick:

            if self.isVisible():

                self.hide_to_tray()

            else:

                self.show_from_tray()
    

    def show_from_tray(self):

        """Show window from tray"""

        self.showNormal()
        self.raise_()

        self.activateWindow()

        logger.info("Window restored from tray")
    

    def hide_to_tray(self):

        """Hide window to tray"""

        self.hide()

        logger.info("Window hidden to tray")
    

    def closeEvent(self, event):

        """Handle window close event"""

        if self.tray_icon.isVisible():

            QMessageBox.information(self, APP_NAME,

                "JARVIS will continue running in the background.\n"

                "Double-click the tray icon to restore the window.")

            self.hide_to_tray()

            event.ignore()

        else:
            self.close_application()
    

    def close_application(self):

        """Close application properly"""

        self.config.set("window.x", self.x())

        self.config.set("window.y", self.y())

        self.config.set("window.width", self.width())

        self.config.set("window.height", self.height())

        self.config.set("window.maximized", self.isMaximized())

        self.config.save_config()

        logger.info("JARVIS closed successfully")

        QApplication.quit()
    

    def restore_window_state(self):

        """Restore window state from config"""

        window_config = self.config.get("window", {})

        if window_config.get("maximized", False):

            self.showMaximized()

        else:

            x = window_config.get("x", 100)

            y = window_config.get("y", 100)

            w = window_config.get("width", 1200)

            h = window_config.get("height", 800)

            self.setGeometry(x, y, w, h)
    

    def export_history(self):

        """Export command history to file"""

        try:

            filename, _ = QFileDialog.getSaveFileName(self, "Export History", "", 

                                                       "Text Files (*.txt);;CSV Files (*.csv)")

            if filename:

                with open(filename, 'w') as f:

                    for i in range(self.history_list.count()):

                        f.write(self.history_list.item(i).text() + "\n")

                QMessageBox.information(self, "Success", f"History exported to {filename}")

                logger.info(f"History exported to {filename}")

        except Exception as e:

            QMessageBox.critical(self, "Error", f"Failed to export history: {str(e)}")

            logger.error(f"Failed to export history: {e}")
    

    def export_to_powerpoint(self):

        """Export command history as PowerPoint presentation"""

        try:

            # Collect all commands and responses from history

            commands_list = []

            for i in range(self.history_list.count()):

                history_item = self.history_list.item(i).text()

                # Format: [HH:MM:SS] command

                if '] ' in history_item:

                    command = history_item.split('] ', 1)[1]

                    response = self.response_display.toPlainText() or f"Response to: {command}"

                    commands_list.append((command, response))
            

            if not commands_list:

                QMessageBox.warning(self, "No Data", "No commands in history to export")
                return
            

            # Generate presentation

            ppt = PowerPointGenerator()

            filepath = ppt.generate_from_commands(commands_list)
            

            if filepath:

                QMessageBox.information(

                    self, 

                    "PowerPoint Generated", 

                    f"Presentation saved to:\n{filepath}\n\nTotal slides: {ppt.slide_count}"
                )

                logger.info(f"PowerPoint presentation generated: {filepath}")
                

                # Optionally open the file

                try:

                    import webbrowser

                    webbrowser.open(filepath)

                except:
                    pass

            else:

                QMessageBox.critical(self, "Error", "Failed to generate PowerPoint presentation")

        except Exception as e:

            QMessageBox.critical(self, "Error", f"Failed to export to PowerPoint: {str(e)}")

            logger.error(f"Failed to export to PowerPoint: {e}")
    

    def show_preferences(self):

        """Show preferences dialog"""

        dialog = QDialog(self)

        dialog.setWindowTitle("Preferences - JARVIS")

        dialog.setGeometry(200, 200, 500, 400)

        dialog.setStyleSheet(self.get_dark_stylesheet())
        

        layout = QVBoxLayout(dialog)
        

        # Voice settings

        voice_group = QLabel("Voice Settings")

        voice_group.setStyleSheet("color: #00ff00; font-weight: bold; font-size: 12px;")

        layout.addWidget(voice_group)
        

        speed_label = QLabel("Speech Speed:")

        speed_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(speed_label)
        

        speed_slider = QSlider(Qt.Horizontal)

        speed_slider.setMinimum(50)

        speed_slider.setMaximum(300)

        speed_slider.setValue(self.config.get("voice.speed", 150))

        speed_slider.setStyleSheet("""

            QSlider::groove:horizontal {

                background-color: #1a2332;

                border: 1px solid #00ff00;

            }

            QSlider::handle:horizontal {

                background-color: #00ff00;

            }
        """)

        layout.addWidget(speed_slider)
        

        # Auto listen option

        layout.addSpacing(10)
        

        save_btn = QPushButton("Save Preferences")

        save_btn.setStyleSheet(self.get_button_style())

        save_btn.clicked.connect(lambda: self.save_preferences(dialog, speed_slider.value()))

        layout.addWidget(save_btn)
        

        layout.addStretch()

        dialog.exec_()
    

    def save_preferences(self, dialog, speed_value):

        """Save preferences"""

        self.config.set("voice.speed", speed_value)

        self.jarvis.engine.setProperty('rate', speed_value)
        dialog.close()

        QMessageBox.information(self, "Success", "Preferences saved!")

        logger.info("Preferences saved")
    

    def reset_window_layout(self):

        """Reset window to default layout"""

        self.setGeometry(100, 100, 1200, 800)

        QMessageBox.information(self, "Success", "Window layout reset to default")

        logger.info("Window layout reset")
    

    def show_debug_log(self):

        """Show debug log dialog"""

        try:

            with open('jarvis.log', 'r') as f:

                log_content = f.read()
            

            dialog = QDialog(self)

            dialog.setWindowTitle("Debug Log - JARVIS")

            dialog.setGeometry(200, 200, 700, 500)
            

            log_display = QTextEdit()

            log_display.setReadOnly(True)

            log_display.setText(log_content[-2000:])  # Last 2000 chars

            log_display.setStyleSheet("""

                QTextEdit {

                    background-color: #1a2332;

                    color: #00ff00;

                    font-family: Courier;

                    font-size: 9px;

                }
            """)
            

            layout = QVBoxLayout(dialog)

            layout.addWidget(log_display)

            dialog.exec_()

        except Exception as e:

            QMessageBox.critical(self, "Error", f"Failed to read log: {str(e)}")

            logger.error(f"Failed to read log: {e}")
    

    def show_about(self):

        """Show about dialog"""

        about_text = f"""

<b>{APP_NAME} v{APP_VERSION}</b><br><br>

<b>A Professional AI Voice Assistant</b><br><br>

© 2025 {APP_AUTHOR}<br><br>

<b>Features:</b><br>

• Advanced Voice Recognition<br>

• Speaker Identification<br>

• Multi-user Support<br>

• YouTube Control<br>

• Code Generation<br>

• System Monitoring<br>

• Weather & News<br><br>

<b>Technology Stack:</b><br>

• PyQt5 GUI Framework<br>

• Google Speech Recognition API<br>

• MFCC-based Speaker Recognition<br>

• Python 3.7+
        """

        QMessageBox.about(self, f"About {APP_NAME}", about_text)

        logger.info("About dialog shown")
    

    def show_help(self):

        """Show help dialog"""

        help_text = """

<b>JARVIS - Keyboard Shortcuts & Help</b><br><br>

<b>File Operations:</b><br>

Ctrl+N - New Voice Profile<br>

Ctrl+O - Open Profile<br>

Ctrl+Q - Exit Application<br><br>

<b>Edit Operations:</b><br>

Ctrl+H - Clear History<br>

Ctrl+, - Open Preferences<br><br>

<b>Navigation:</b><br>

Ctrl+1 - Voice Tab<br>

Ctrl+2 - YouTube Tab<br>

Ctrl+3 - Search Tab<br><br>

<b>Tools:</b><br>

F5 - System Status<br>

F1 - This Help<br><br>

<b>Voice Commands:</b><br>

Click the microphone button and speak naturally<br>

Example: "What time is it?"<br>

         "Play music on YouTube"<br>

         "Show me the weather"<br>

         "Create a calculator program"
        """

        dialog = QDialog(self)

        dialog.setWindowTitle("Help - JARVIS")

        dialog.setGeometry(200, 200, 600, 500)

        dialog.setStyleSheet(self.get_dark_stylesheet())
        

        help_display = QTextEdit()

        help_display.setReadOnly(True)

        help_display.setHtml(help_text)

        help_display.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

            }
        """)
        

        layout = QVBoxLayout(dialog)

        layout.addWidget(help_display)

        dialog.exec_()

        logger.info("Help dialog shown")
    

    def check_for_updates(self):

        """Check for application updates"""

        try:

            # Simulated version check

            latest_version = APP_VERSION
            

            if latest_version == APP_VERSION:

                QMessageBox.information(self, "Update Check", 

                    f"You are running the latest version ({APP_VERSION})")

            else:

                QMessageBox.information(self, "Update Available",

                    f"A new version ({latest_version}) is available!")
            

            logger.info("Update check performed")

        except Exception as e:

            QMessageBox.critical(self, "Error", f"Failed to check updates: {str(e)}")

            logger.error(f"Failed to check updates: {e}")
        

    def init_ui(self):

        """Initialize the GUI"""

        self.setWindowTitle("JARVIS - Intelligent System")

        self.setGeometry(100, 100, 1200, 800)

        self.setStyleSheet(self.get_dark_stylesheet())
        

        # Main widget

        main_widget = QWidget()

        self.setCentralWidget(main_widget)
        

        # Main layout

        main_layout = QHBoxLayout(main_widget)

        main_layout.setContentsMargins(0, 0, 0, 0)

        main_layout.setSpacing(0)
        

        # Sidebar

        sidebar = self.create_sidebar()

        main_layout.addWidget(sidebar, 1)
        

        # Content area

        content = self.create_content_area()

        main_layout.addWidget(content, 4)
        

    def create_sidebar(self):

        """Create left sidebar"""

        sidebar = QFrame()

        sidebar.setStyleSheet("""

            QFrame {

                background-color: #0a1428;

                border-right: 2px solid #00ff00;

            }
        """)

        sidebar.setMaximumWidth(200)
        

        layout = QVBoxLayout(sidebar)

        layout.setContentsMargins(10, 10, 10, 10)

        layout.setSpacing(10)
        

        # Title

        title = QLabel("JARVIS")

        title.setFont(QFont("Arial", 20, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        # Menu buttons

        buttons = [

            ("🎤 Voice", self.show_voice_tab)
,
            ("🎵 YouTube", self.show_youtube_tab)
,
            ("� Stearch", self.show_search_tab),

            ("�  Status", self.show_status_tab),

            ("📰 News", self.show_news_tab)
,
            ("🌡️ Weather", self.show_weather_tab)
,
            ("⚙️ Settings", self.show_settings_tab),

            ("❌ Exit", self.close),

        ]
        

        for btn_text, callback in buttons:

            btn = QPushButton(btn_text)

            btn.setFont(QFont("Arial", 11))

            btn.setStyleSheet("""

                QPushButton {

                    background-color: #1a2332;

                    color: #00ff00;

                    border: 1px solid #00ff00;

                    padding: 10px;

                    border-radius: 5px;

                    text-align: left;

                }

                QPushButton:hover {

                    background-color: #00ff00;

                    color: #0a1428;

                    font-weight: bold;

                }
            """)

            btn.clicked.connect(callback)

            layout.addWidget(btn)
        

        layout.addStretch()
        

        # Status indicator

        self.status_indicator = QLabel("● Ready")

        self.status_indicator.setStyleSheet("color: #00ff00; font-weight: bold;")

        layout.addWidget(self.status_indicator)
        

        return sidebar
    

    def create_content_area(self):

        """Create main content area"""

        self.tabs = QTabWidget()

        self.tabs.setStyleSheet("""

            QTabWidget {

                background-color: #0f1419;

                color: #00ff00;

            }

            QTabBar::tab {

                background-color: #1a2332;

                color: #00ff00;

                padding: 8px 15px;

                border: 1px solid #00ff00;

            }

            QTabBar::tab:selected {

                background-color: #00ff00;

                color: #0a1428;

                font-weight: bold;

            }
        """)
        

        # Voice Tab

        self.voice_tab = self.create_voice_tab()

        self.tabs.addTab(self.voice_tab, "Voice Assistant")
        

        # YouTube Tab

        self.youtube_tab = self.create_youtube_tab()

        self.tabs.addTab(self.youtube_tab, "YouTube Control")
        

        # Search Tab

        self.search_tab = self.create_search_tab()

        self.tabs.addTab(self.search_tab, "Search")
        

        # Status Tab

        self.status_tab = self.create_status_tab()

        self.tabs.addTab(self.status_tab, "System Status")
        

        # News Tab

        self.news_tab = self.create_news_tab()

        self.tabs.addTab(self.news_tab, "News")
        

        # Weather Tab

        self.weather_tab = self.create_weather_tab()

        self.tabs.addTab(self.weather_tab, "Weather")
        

        # Settings Tab

        self.settings_tab = self.create_settings_tab()

        self.tabs.addTab(self.settings_tab, "Settings")
        

        return self.tabs
    

    def create_voice_tab(self):

        """Create voice assistant tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        # Title

        title = QLabel("Voice Assistant")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        # Microphone button

        self.mic_btn = QPushButton("🎤 Click to Speak"
)
        self.mic_btn.setFont(QFont("Arial", 14, QFont.Bold))

        self.mic_btn.setMinimumHeight(80)

        self.mic_btn.setStyleSheet("""

            QPushButton {

                background-color: #1a2332;

                color: #00ff00;

                border: 2px solid #00ff00;

                border-radius: 10px;

                font-weight: bold;

            }

            QPushButton:hover {

                background-color: #00ff00;

                color: #0a1428;

            }

            QPushButton:pressed {

                background-color: #ff0000;

                border-color: #ff0000;

            }
        """)

        self.mic_btn.clicked.connect(self.start_voice_input)

        layout.addWidget(self.mic_btn)
        

        # Input field

        input_label = QLabel("Or type your command:")

        input_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(input_label)
        

        self.command_input = QLineEdit()

        self.command_input.setStyleSheet("""

            QLineEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                padding: 10px;

                font-size: 12px;

            }
        """)

        self.command_input.returnPressed.connect(self.process_command)

        layout.addWidget(self.command_input)
        

        # Execute button

        exec_btn = QPushButton("Execute Command")

        exec_btn.setStyleSheet(self.get_button_style())

        exec_btn.clicked.connect(self.process_command)

        layout.addWidget(exec_btn)
        

        # Response area

        response_label = QLabel("Response:")

        response_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(response_label)
        

        self.response_display = QTextEdit()

        self.response_display.setReadOnly(True)

        self.response_display.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                font-family: Courier;

                padding: 10px;

            }
        """)

        layout.addWidget(self.response_display)
        

        layout.addStretch()
        

        return widget
    

    def create_youtube_tab(self):

        """Create YouTube control tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        title = QLabel("YouTube Control Center")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        # Play section

        play_label = QLabel("Play Video:")

        play_label.setStyleSheet("color: #00ff00; font-weight: bold;")

        layout.addWidget(play_label)
        

        self.youtube_input = QLineEdit()

        self.youtube_input.setPlaceholderText("Enter song or video name...")

        self.youtube_input.setStyleSheet("""

            QLineEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                padding: 10px;

                font-size: 12px;

            }
        """)

        self.youtube_input.returnPressed.connect(self.play_youtube_video)

        layout.addWidget(self.youtube_input)
        

        play_btn = QPushButton("▶️ Play on YouTube")

        play_btn.setStyleSheet(self.get_button_style())

        play_btn.clicked.connect(self.play_youtube_video)

        layout.addWidget(play_btn)
        

        # Control buttons

        controls_label = QLabel("Playback Controls:")

        controls_label.setStyleSheet("color: #00ff00; font-weight: bold; margin-top: 20px;")

        layout.addWidget(controls_label)
        

        # Create grid for control buttons

        controls_grid = QGridLayout()

        controls_grid.setSpacing(10)
        

        # Row 1

        pause_btn = QPushButton("⏸️ Pause")

        pause_btn.setStyleSheet(self.get_button_style())

        pause_btn.clicked.connect(self.pause_video)

        controls_grid.addWidget(pause_btn, 0, 0)
        

        resume_btn = QPushButton("▶️ Resume")

        resume_btn.setStyleSheet(self.get_button_style())

        resume_btn.clicked.connect(self.resume_video)

        controls_grid.addWidget(resume_btn, 0, 1)
        

        # Row 2

        backward_btn = QPushButton("⏪ -10s")

        backward_btn.setStyleSheet(self.get_button_style())

        backward_btn.clicked.connect(self.skip_backward)

        controls_grid.addWidget(backward_btn, 1, 0)
        

        forward_btn = QPushButton("⏩ +10s")

        forward_btn.setStyleSheet(self.get_button_style())

        forward_btn.clicked.connect(self.skip_forward)

        controls_grid.addWidget(forward_btn, 1, 1)
        

        # Row 3

        vol_down_btn = QPushButton("🔉 Volume Down"
)
        vol_down_btn.setStyleSheet(self.get_button_style())

        vol_down_btn.clicked.connect(self.volume_down)

        controls_grid.addWidget(vol_down_btn, 2, 0)
        

        vol_up_btn = QPushButton("🔊 Volume Up"
)
        vol_up_btn.setStyleSheet(self.get_button_style())

        vol_up_btn.clicked.connect(self.volume_up)

        controls_grid.addWidget(vol_up_btn, 2, 1)
        

        # Row 4

        mute_btn = QPushButton("🔇 Mute/Unmute"
)
        mute_btn.setStyleSheet(self.get_button_style())

        mute_btn.clicked.connect(self.mute_video)

        controls_grid.addWidget(mute_btn, 3, 0)
        

        fullscreen_btn = QPushButton("⛶ Fullscreen")

        fullscreen_btn.setStyleSheet(self.get_button_style())

        fullscreen_btn.clicked.connect(self.toggle_fullscreen)

        controls_grid.addWidget(fullscreen_btn, 3, 1)
        

        layout.addLayout(controls_grid)
        

        # Response display

        response_label = QLabel("Status:")

        response_label.setStyleSheet("color: #00ff00; margin-top: 20px;")

        layout.addWidget(response_label)
        

        self.youtube_response = QTextEdit()

        self.youtube_response.setReadOnly(True)

        self.youtube_response.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                font-family: Courier;

                padding: 10px;

            }
        """)

        self.youtube_response.setText("Ready to control YouTube! Enter a video name and click Play, or use the control buttons.")

        layout.addWidget(self.youtube_response)
        

        layout.addStretch()
        

        return widget
    

    def create_search_tab(self):

        """Create search tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        title = QLabel("Web Search")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        search_label = QLabel("Search Query:")

        search_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(search_label)
        

        self.search_input = QLineEdit()

        self.search_input.setStyleSheet("""

            QLineEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                padding: 10px;

            }
        """)

        self.search_input.returnPressed.connect(self.perform_search)

        layout.addWidget(self.search_input)
        

        search_btn = QPushButton("🔍 Search"
)
        search_btn.setStyleSheet(self.get_button_style())

        search_btn.clicked.connect(self.perform_search)

        layout.addWidget(search_btn)
        

        self.search_result = QTextEdit()

        self.search_result.setReadOnly(True)

        self.search_result.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                font-family: Courier;

                padding: 10px;

            }
        """)

        layout.addWidget(self.search_result)
        

        layout.addStretch()
        

        return widget
    

    def create_status_tab(self):

        """Create system status tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        title = QLabel("System Status")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        refresh_btn = QPushButton("🔄 Refresh Status"
)
        refresh_btn.setStyleSheet(self.get_button_style())

        refresh_btn.clicked.connect(self.refresh_system_status)

        layout.addWidget(refresh_btn)
        

        self.status_display = QTextEdit()

        self.status_display.setReadOnly(True)

        self.status_display.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                font-family: Courier;

                padding: 10px;

            }
        """)

        layout.addWidget(self.status_display)
        

        layout.addStretch()
        

        self.refresh_system_status()
        

        return widget
    

    def create_news_tab(self):

        """Create news tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        title = QLabel("Latest News")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        fetch_btn = QPushButton("📰 Fetch Latest News"
)
        fetch_btn.setStyleSheet(self.get_button_style())

        fetch_btn.clicked.connect(self.fetch_news)

        layout.addWidget(fetch_btn)
        

        self.news_display = QTextEdit()

        self.news_display.setReadOnly(True)

        self.news_display.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                font-family: Courier;

                padding: 10px;

            }
        """)

        layout.addWidget(self.news_display)
        

        layout.addStretch()
        

        self.fetch_news()
        

        return widget
    

    def create_weather_tab(self):

        """Create weather tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        title = QLabel("Weather Information")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        city_label = QLabel("City:")

        city_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(city_label)
        

        self.city_input = QLineEdit()

        self.city_input.setText("New York")

        self.city_input.setStyleSheet("""

            QLineEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                padding: 10px;

            }
        """)

        layout.addWidget(self.city_input)
        

        weather_btn = QPushButton("🌡️ Get Weather"
)
        weather_btn.setStyleSheet(self.get_button_style())

        weather_btn.clicked.connect(self.get_weather)

        layout.addWidget(weather_btn)
        

        self.weather_display = QTextEdit()

        self.weather_display.setReadOnly(True)

        self.weather_display.setStyleSheet("""

            QTextEdit {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                font-family: Courier;

                padding: 10px;

            }
        """)

        layout.addWidget(self.weather_display)
        

        layout.addStretch()
        

        return widget
    

    def create_settings_tab(self):

        """Create settings tab"""

        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(20, 20, 20, 20)

        layout.setSpacing(15)
        

        title = QLabel("Settings")

        title.setFont(QFont("Arial", 18, QFont.Bold))

        title.setStyleSheet("color: #00ff00;")

        layout.addWidget(title)
        

        # Voice settings

        voice_label = QLabel("Voice Settings:")

        voice_label.setStyleSheet("color: #00ff00; font-weight: bold;")

        layout.addWidget(voice_label)
        

        speech_label = QLabel("Speech Speed:")

        speech_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(speech_label)
        

        self.speed_slider = QSlider(Qt.Horizontal)

        self.speed_slider.setMinimum(50)

        self.speed_slider.setMaximum(300)

        self.speed_slider.setValue(150)

        self.speed_slider.setStyleSheet("""

            QSlider::groove:horizontal {

                background-color: #1a2332;

                border: 1px solid #00ff00;

            }

            QSlider::handle:horizontal {

                background-color: #00ff00;

            }
        """)

        layout.addWidget(self.speed_slider)
        

        # Volume settings

        volume_label = QLabel("Volume:")

        volume_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(volume_label)
        

        self.volume_slider = QSlider(Qt.Horizontal)

        self.volume_slider.setMinimum(0)

        self.volume_slider.setMaximum(100)

        self.volume_slider.setValue(90)

        self.volume_slider.setStyleSheet("""

            QSlider::groove:horizontal {

                background-color: #1a2332;

                border: 1px solid #00ff00;

            }

            QSlider::handle:horizontal {

                background-color: #00ff00;

            }
        """)

        layout.addWidget(self.volume_slider)
        

        # Voice Profile Management

        profile_label = QLabel("Voice Profile Management:")

        profile_label.setStyleSheet("color: #00ff00; font-weight: bold; margin-top: 20px;")

        layout.addWidget(profile_label)
        

        current_user_label = QLabel(f"Current User: {self.current_user}")

        current_user_label.setStyleSheet("color: #00ff00;")

        self.current_user_display = current_user_label

        layout.addWidget(current_user_label)
        

        # User profile selector

        profile_select_label = QLabel("Select/Create Profile:")

        profile_select_label.setStyleSheet("color: #00ff00;")

        layout.addWidget(profile_select_label)
        

        self.profile_combo = QComboBox()

        self.profile_combo.setStyleSheet("""

            QComboBox {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

                padding: 5px;

            }
        """)
        self.update_profile_list()

        layout.addWidget(self.profile_combo)
        

        # Profile management buttons

        profile_btn_layout = QGridLayout()
        

        create_profile_btn = QPushButton("➕ Create Profile")

        create_profile_btn.setStyleSheet(self.get_button_style())

        create_profile_btn.clicked.connect(self.create_voice_profile)

        profile_btn_layout.addWidget(create_profile_btn, 0, 0)
        

        add_sample_btn = QPushButton("🎤 Add Voice Sample"
)
        add_sample_btn.setStyleSheet(self.get_button_style())

        add_sample_btn.clicked.connect(self.add_voice_sample)

        profile_btn_layout.addWidget(add_sample_btn, 0, 1)
        

        delete_profile_btn = QPushButton("🗑️ Delete Profile"
)
        delete_profile_btn.setStyleSheet(self.get_button_style())

        delete_profile_btn.clicked.connect(self.delete_voice_profile)

        profile_btn_layout.addWidget(delete_profile_btn, 1, 0)
        

        load_profile_btn = QPushButton("✓ Load Profile")

        load_profile_btn.setStyleSheet(self.get_button_style())

        load_profile_btn.clicked.connect(self.load_voice_profile)

        profile_btn_layout.addWidget(load_profile_btn, 1, 1)
        

        layout.addLayout(profile_btn_layout)
        

        # Command history

        history_label = QLabel("Command History:")

        history_label.setStyleSheet("color: #00ff00; font-weight: bold; margin-top: 20px;")

        layout.addWidget(history_label)
        

        self.history_list = QListWidget()

        self.history_list.setStyleSheet("""

            QListWidget {

                background-color: #1a2332;

                color: #00ff00;

                border: 1px solid #00ff00;

            }
        """)

        layout.addWidget(self.history_list)
        

        clear_btn = QPushButton("Clear History")

        clear_btn.setStyleSheet(self.get_button_style())

        clear_btn.clicked.connect(self.clear_history)

        layout.addWidget(clear_btn)
        

        layout.addStretch()
        

        return widget
    

    def start_voice_input(self):

        """Start voice recognition"""

        self.mic_btn.setText("🎤 Listening..."
)
        self.mic_btn.setEnabled(False)

        self.status_indicator.setText("● Listening")

        self.status_indicator.setStyleSheet("color: #ff9900;")
        

        self.voice_thread = VoiceThread(self.jarvis.voice_profile_manager)

        self.voice_thread.response.connect(self.on_voice_response)

        self.voice_thread.listening.connect(self.on_listening_change)

        self.voice_thread.identified_user.connect(self.on_user_identified)

        self.voice_thread.start()
    

    def on_listening_change(self, listening):

        """Handle listening state change"""

        if not listening:

            self.mic_btn.setText("🎤 Click to Speak"
)
            self.mic_btn.setEnabled(True)

            self.status_indicator.setText("● Ready")

            self.status_indicator.setStyleSheet("color: #00ff00;")
    

    def on_voice_response(self, text):

        """Handle voice response"""

        self.command_input.setText(text)
        self.process_command()
    

    def on_user_identified(self, user_info):

        """Handle user identification"""

        self.status_indicator.setText(f"● {user_info}")

        self.current_user = user_info.split(" (")[0]

        if hasattr(self, 'current_user_display'):

            self.current_user_display.setText(f"Current User: {self.current_user}")
    

    def update_profile_list(self):

        """Update profile dropdown list"""

        self.profile_combo.clear()

        self.profile_combo.addItem("-- Select or Create --")

        profiles = self.jarvis.voice_profile_manager.get_profiles_list()

        self.profile_combo.addItems(profiles)
    

    def create_voice_profile(self):

        """Create a new voice profile"""

        from PyQt5.QtWidgets import QInputDialog

        name, ok = QInputDialog.getText(self, "Create Voice Profile", "Enter your name:")

        if ok and name:

            success, message = self.jarvis.voice_profile_manager.create_profile(name)

            if success:
                self.update_profile_list()

                self.response_display.setText(f"✓ {message}\n\nPlease add 5 voice samples to verify your profile.")

            else:

                self.response_display.setText(f"✗ {message}")
    

    def add_voice_sample(self):

        """Add a voice sample to selected profile"""

        profile = self.profile_combo.currentText()

        if profile == "-- Select or Create --":

            self.response_display.setText("Please select a profile first!")
            return
        

        self.response_display.setText(f"🎤 Recording voice sample for {profile}...\nPlease speak clearly for 5-10 seconds."
)
        QApplication.processEvents()
        

        # Record audio

        import pyaudio

        import wave
        

        CHUNK = 1024

        FORMAT = pyaudio.paFloat32

        CHANNELS = 1

        RATE = 44100

        RECORD_SECONDS = 8
        

        try:

            p = pyaudio.PyAudio()

            stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
            

            frames = []

            for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):

                data = stream.read(CHUNK)
                frames.append(data)
            
            stream.stop_stream()
            stream.close()
            p.terminate()
            

            # Save audio

            sample_path = f"temp_sample_{datetime.now().timestamp()}.wav"

            with wave.open(sample_path, 'wb') as wf:

                wf.setnchannels(CHANNELS)

                wf.setsampwidth(p.get_sample_size(FORMAT))

                wf.setframerate(RATE)

                wf.writeframes(b''.join(frames))
            

            # Add sample to profile

            success, message = self.jarvis.voice_profile_manager.add_voice_sample(profile, sample_path)
            

            profile_info = self.jarvis.voice_profile_manager.get_profile_info(profile)

            samples_count = len(profile_info["samples"])
            

            if success:

                self.response_display.setText(f"✓ {message}\nSamples: {samples_count}/5\n{'Profile is now verified! ✓' if profile_info['verified'] else 'Add more samples to complete verification.'}")

            else:

                self.response_display.setText(f"✗ {message}")
            

            # Clean up temp file

            try:

                os.remove(sample_path)

            except:
                pass
                

        except Exception as e:

            self.response_display.setText(f"Error recording: {str(e)}\n\nMake sure pyaudio is installed: pip install pyaudio")
    

    def delete_voice_profile(self):

        """Delete selected voice profile"""

        profile = self.profile_combo.currentText()

        if profile == "-- Select or Create --":

            self.response_display.setText("Please select a profile to delete!")
            return
        

        from PyQt5.QtWidgets import QMessageBox

        reply = QMessageBox.question(self, "Confirm Delete", f"Delete profile '{profile}'?", 

                                     QMessageBox.Yes | QMessageBox.No)

        if reply == QMessageBox.Yes:

            success, message = self.jarvis.voice_profile_manager.delete_profile(profile)

            self.response_display.setText(f"✓ {message}" if success else f"✗ {message}")
            self.update_profile_list()
    

    def load_voice_profile(self):

        """Load selected voice profile"""

        profile = self.profile_combo.currentText()

        if profile == "-- Select or Create --":

            self.response_display.setText("Please select a profile!")
            return
        

        profile_info = self.jarvis.voice_profile_manager.get_profile_info(profile)

        if not profile_info["verified"]:

            self.response_display.setText(f"Profile '{profile}' is not verified yet!\n\nAdd {5 - len(profile_info['samples'])} more voice samples to complete verification.")

        else:

            self.current_user = profile

            self.current_user_display.setText(f"Current User: {self.current_user}")

            self.response_display.setText(f"✓ Profile '{profile}' loaded!\nYour voice is now recognized.")

            self.update_history(f"Loaded profile: {profile}")
    

    def process_command(self):

        """Process user command"""

        command = self.command_input.text().strip()

        if not command:
            return
        

        response = self.jarvis.perform_command(command)

        self.response_display.setText(response)
        

        # Update history

        self.update_history(command)
        self.command_input.clear()
        

        # Speak response

        try:

            self.jarvis.speak(response[:100])

        except:
            pass
    

    def update_history(self, command):

        """Update command history"""
        if self.history_list is not None:
            self.history_list.insertItem(0, f"[{datetime.now().strftime('%H:%M:%S')}] {command}")

            while self.history_list.count() > 20:

                self.history_list.takeItem(self.history_list.count() - 1)
    

    def clear_history(self):

        """Clear command history"""
        if self.history_list is not None:
            self.history_list.clear()
    

    def perform_search(self):

        """Perform web search"""

        query = self.search_input.text().strip()

        if query:

            result = self.jarvis.search_web(query)

            self.search_result.setText(result)

            self.update_history(f"Search: {query}")
    

    def refresh_system_status(self):

        """Refresh system status"""

        status = self.jarvis.system_status()

        self.status_display.setText(status)

        self.update_history("Check system status")
    

    def fetch_news(self):

        """Fetch latest news"""

        news = self.jarvis.get_news()

        self.news_display.setText(news)

        self.update_history("Fetch news")
    

    def get_weather(self):

        """Get weather"""

        city = self.city_input.text().strip() or "New York"

        weather = self.jarvis.get_weather(city)

        self.weather_display.setText(weather)

        self.update_history(f"Weather: {city}")
    

    def setup_timer(self):

        """Setup update timer"""

        self.timer = QTimer()

        self.timer.timeout.connect(self.update_clock)

        self.timer.start(1000)
    

    def update_clock(self):

        """Update time display"""

        current_time = datetime.now().strftime("%H:%M:%S")
    

    def play_youtube_video(self):

        """Play YouTube video"""

        query = self.youtube_input.text().strip()

        if query:

            response = self.jarvis.play_youtube(query)

            self.youtube_response.setText(response)

            self.update_history(f"Play YouTube: {query}")

            self.youtube_input.clear()

        else:

            self.youtube_response.setText("Please enter a video name to play!")
    

    def pause_video(self):

        """Pause YouTube video"""

        response = self.jarvis.pause_youtube()

        self.youtube_response.setText(response)

        self.update_history("Pause YouTube")
    

    def resume_video(self):

        """Resume YouTube video"""

        response = self.jarvis.resume_youtube()

        self.youtube_response.setText(response)

        self.update_history("Resume YouTube")
    

    def volume_up(self):

        """Increase volume"""

        response = self.jarvis.volume_up_youtube()

        self.youtube_response.setText(response)

        self.update_history("Volume up")
    

    def volume_down(self):

        """Decrease volume"""

        response = self.jarvis.volume_down_youtube()

        self.youtube_response.setText(response)

        self.update_history("Volume down")
    

    def skip_forward(self):

        """Skip forward"""

        response = self.jarvis.skip_forward_youtube()

        self.youtube_response.setText(response)

        self.update_history("Skip forward")
    

    def skip_backward(self):

        """Skip backward"""

        response = self.jarvis.skip_backward_youtube()

        self.youtube_response.setText(response)

        self.update_history("Skip backward")
    

    def toggle_fullscreen(self):

        """Toggle fullscreen"""

        response = self.jarvis.fullscreen_youtube()

        self.youtube_response.setText(response)

        self.update_history("Toggle fullscreen")
    

    def mute_video(self):

        """Mute/unmute video"""

        response = self.jarvis.mute_youtube()

        self.youtube_response.setText(response)

        self.update_history("Mute/unmute")
    

    def show_voice_tab(self):

        self.tabs.setCurrentIndex(0)
    

    def show_youtube_tab(self):

        self.tabs.setCurrentIndex(1)
    

    def show_search_tab(self):

        self.tabs.setCurrentIndex(2)
    

    def show_status_tab(self):

        self.tabs.setCurrentIndex(3)
    

    def show_news_tab(self):

        self.tabs.setCurrentIndex(4)
    

    def show_weather_tab(self):

        self.tabs.setCurrentIndex(5)
    

    def show_settings_tab(self):

        self.tabs.setCurrentIndex(6)
    

    def get_button_style(self):

        """Get standard button style"""
        return """

            QPushButton {

                background-color: #1a2332;

                color: #00ff00;

                border: 2px solid #00ff00;

                padding: 10px;

                border-radius: 5px;

                font-weight: bold;

            }

            QPushButton:hover {

                background-color: #00ff00;

                color: #0a1428;

            }

            QPushButton:pressed {

                background-color: #00aa00;

            }
        """
    

    def get_dark_stylesheet(self):

        """Get dark theme stylesheet"""
        return """

            QMainWindow {

                background-color: #0f1419;

                color: #00ff00;

            }

            QWidget {

                background-color: #0f1419;

                color: #00ff00;

            }

            QLabel {

                color: #00ff00;

            }
        """


def main():

    app = QApplication(sys.argv)

    window = JarvisGUI()

    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()


# Check for updates from GitHub

try:

    r = requests.get("https://api.github.com/repos/owner/repo/releases/latest", timeout=6)

    latest = r.json().get("tag_name")

    if latest != APP_VERSION:

        notify_user(f"New version available: {latest}. Please update JARVIS.")

except Exception as e:

    logger.warning(f"Update check failed: {e}")

