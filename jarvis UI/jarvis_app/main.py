import sys
import threading
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, 
                             QPushButton, QLineEdit, QTextEdit, QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QThread, QPropertyAnimation, QRect
from PyQt5.QtGui import QFont, QPainter, QColor, QPen, QRadialGradient, QPixmap, QPainterPath
import requests
from bs4 import BeautifulSoup
import pyttsx3
import speech_recognition as sr
import os
import pywhatkit as kit
import pyautogui
from code_generator import CodeGenerator

# Voice Thread
class VoiceThread(QThread):
    response = pyqtSignal(str)
    listening = pyqtSignal(bool)
    
    def run(self):
        try:
            self.listening.emit(True)
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                audio = recognizer.listen(source, timeout=10)
                self.listening.emit(False)
            
            text = recognizer.recognize_google(audio)
            self.response.emit(text)
        except:
            self.listening.emit(False)
            self.response.emit("Could not understand audio")

# JARVIS AI Engine
class JarvisAI:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 0.9)
        self.code_generator = CodeGenerator()
        
    def speak(self, text):
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except:
            pass
    
    def get_time(self):
        return datetime.now().strftime("%I:%M:%S %p")
    
    def get_weather(self, city="New York"):
        try:
            url = f"https://wttr.in/{city}?format=3"
            response = requests.get(url, timeout=5)
            return response.text.strip()
        except:
            return f"Could not fetch weather for {city}"
    
    def get_news(self):
        try:
            url = "https://news.ycombinator.com/"
            response = requests.get(url, timeout=5)
            soup = BeautifulSoup(response.content, 'html.parser')
            headlines = soup.find_all('span', class_='titleline')[:5]
            news_list = [h.get_text() for h in headlines]
            return "\n".join([f"{i+1}. {n}" for i, n in enumerate(news_list)])
        except:
            return "Could not fetch news"
    
    def play_youtube(self, query):
        try:
            kit.playonyt(query)
            return f"Playing '{query}' on YouTube"
        except:
            return "Could not play video"
    
    def pause_youtube(self):
        try:
            pyautogui.press('k')
            return "Paused"
        except:
            return "Could not pause"
    
    def create_program(self, description, language="python", editor="auto"):
        return self.code_generator.create_program(description, language, editor)
    
    def perform_command(self, command):
        command = command.lower().strip()
        
        if any(word in command for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm JARVIS. How can I assist you?"
        
        elif any(word in command for word in ['time', 'what time']):
            return f"The current time is {self.get_time()}"
        
        elif any(word in command for word in ['weather', 'forecast']):
            return self.get_weather()
        
        elif any(word in command for word in ['news', 'headlines']):
            return self.get_news()
        
        elif any(word in command for word in ['play', 'youtube']):
            query = command.replace('play', '').replace('youtube', '').strip()
            if query:
                return self.play_youtube(query)
            return "What would you like me to play?"
        
        elif any(word in command for word in ['pause', 'stop']):
            return self.pause_youtube()
        
        elif any(word in command for word in ['create', 'make', 'generate']) and any(word in command for word in ['program', 'code']):
            language = "python"
            if "javascript" in command:
                language = "javascript"
            elif "html" in command:
                language = "html"
            
            description = command
            for word in ['create', 'make', 'generate', 'program', 'code', language]:
                description = description.replace(word, '')
            description = description.strip() or "custom program"
            
            filepath, message = self.create_program(description, language)
            return message if filepath else "Could not create program"
        
        elif 'help' in command:
            return """I can help you with:
- Time and weather
- Play YouTube videos
- Create programs
- Latest news
Just ask me naturally!"""
        
        else:
            return "I'm listening. Try 'help' to see what I can do."

# Circular JARVIS GUI
class CircularJarvisGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.jarvis = JarvisAI()
        self.voice_thread = None
        self.is_listening = False
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("J.A.R.V.I.S.")
        self.setGeometry(100, 100, 900, 900)
        self.setStyleSheet("background-color: #0a0e1a;")
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Main layout
        layout = QVBoxLayout(main_widget)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("J.A.R.V.I.S.")
        title.setFont(QFont("Arial", 36, QFont.Bold))
        title.setStyleSheet("color: #00d9ff; text-align: center;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Status label
        self.status_label = QLabel("● ONLINE")
        self.status_label.setFont(QFont("Arial", 14))
        self.status_label.setStyleSheet("color: #00ff00;")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
        
        layout.addSpacing(30)
        
        # Command input
        input_label = QLabel("COMMAND INPUT:")
        input_label.setFont(QFont("Arial", 12, QFont.Bold))
        input_label.setStyleSheet("color: #00d9ff;")
        layout.addWidget(input_label)
        
        self.command_input = QLineEdit()
        self.command_input.setFont(QFont("Courier", 14))
        self.command_input.setStyleSheet("""
            QLineEdit {
                background-color: #1a2332;
                color: #00d9ff;
                border: 2px solid #00d9ff;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        self.command_input.setPlaceholderText("Enter command or click microphone...")
        self.command_input.returnPressed.connect(self.process_command)
        layout.addWidget(self.command_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.mic_button = QPushButton("🎤 VOICE")
        self.mic_button.setFont(QFont("Arial", 12, QFont.Bold))
        self.mic_button.setStyleSheet(self.get_button_style())
        self.mic_button.clicked.connect(self.start_voice_input)
        button_layout.addWidget(self.mic_button)
        
        execute_button = QPushButton("⚡ EXECUTE")
        execute_button.setFont(QFont("Arial", 12, QFont.Bold))
        execute_button.setStyleSheet(self.get_button_style())
        execute_button.clicked.connect(self.process_command)
        button_layout.addWidget(execute_button)
        
        layout.addLayout(button_layout)
        
        layout.addSpacing(20)
        
        # Response display
        response_label = QLabel("SYSTEM RESPONSE:")
        response_label.setFont(QFont("Arial", 12, QFont.Bold))
        response_label.setStyleSheet("color: #00d9ff;")
        layout.addWidget(response_label)
        
        self.response_display = QTextEdit()
        self.response_display.setReadOnly(True)
        self.response_display.setFont(QFont("Courier", 12))
        self.response_display.setStyleSheet("""
            QTextEdit {
                background-color: #1a2332;
                color: #00ff00;
                border: 2px solid #00d9ff;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        self.response_display.setText("JARVIS ONLINE\nReady for commands...")
        layout.addWidget(self.response_display)
        
        # Quick action buttons
        quick_layout = QHBoxLayout()
        
        quick_buttons = [
            ("⏰ TIME", "what time is it"),
            ("🌡️ WEATHER", "weather"),
            ("📰 NEWS", "news"),
            ("🎵 YOUTUBE", "play music"),
        ]
        
        for btn_text, cmd in quick_buttons:
            btn = QPushButton(btn_text)
            btn.setFont(QFont("Arial", 10))
            btn.setStyleSheet(self.get_small_button_style())
            btn.clicked.connect(lambda checked, c=cmd: self.quick_command(c))
            quick_layout.addWidget(btn)
        
        layout.addLayout(quick_layout)
        
        # Timer for animations
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_status)
        self.timer.start(1000)
        
    def get_button_style(self):
        return """
            QPushButton {
                background-color: #1a2332;
                color: #00d9ff;
                border: 2px solid #00d9ff;
                border-radius: 10px;
                padding: 15px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #00d9ff;
                color: #0a0e1a;
            }
            QPushButton:pressed {
                background-color: #0088aa;
            }
        """
    
    def get_small_button_style(self):
        return """
            QPushButton {
                background-color: #1a2332;
                color: #00d9ff;
                border: 1px solid #00d9ff;
                border-radius: 5px;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #00d9ff;
                color: #0a0e1a;
            }
        """
    
    def start_voice_input(self):
        self.mic_button.setText("🎤 LISTENING...")
        self.mic_button.setEnabled(False)
        self.status_label.setText("● LISTENING")
        self.status_label.setStyleSheet("color: #ff9900;")
        
        self.voice_thread = VoiceThread()
        self.voice_thread.response.connect(self.on_voice_response)
        self.voice_thread.listening.connect(self.on_listening_change)
        self.voice_thread.start()
    
    def on_listening_change(self, listening):
        if not listening:
            self.mic_button.setText("🎤 VOICE")
            self.mic_button.setEnabled(True)
            self.status_label.setText("● ONLINE")
            self.status_label.setStyleSheet("color: #00ff00;")
    
    def on_voice_response(self, text):
        self.command_input.setText(text)
        self.process_command()
    
    def process_command(self):
        command = self.command_input.text().strip()
        if not command:
            return
        
        self.response_display.append(f"\n> {command}")
        response = self.jarvis.perform_command(command)
        self.response_display.append(f"\nJARVIS: {response}\n")
        self.response_display.append("=" * 50)
        
        self.command_input.clear()
        
        try:
            self.jarvis.speak(response[:100])
        except:
            pass
    
    def quick_command(self, command):
        self.command_input.setText(command)
        self.process_command()
    
    def update_status(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        self.setWindowTitle(f"J.A.R.V.I.S. - {current_time}")

def main():
    app = QApplication(sys.argv)
    window = CircularJarvisGUI()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
