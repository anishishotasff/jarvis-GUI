# JARVIS - Professional Intelligent Voice Assistant

A sophisticated AI voice assistant GUI inspired by JARVIS from Iron Man, built with PyQt5 featuring advanced **voice recognition with speaker identification**, professional software architecture, menu-driven interface, comprehensive logging, and natural language processing.

**Version:** 2.1.0 (Professional Release)

## ✨ New Professional Features (v2.1.0)

### 🎯 Professional Software Features
- **Professional Menu Bar** - File, Edit, View, Tools, Help menus with keyboard shortcuts
- **Persistent Configuration** - Settings automatically saved and restored
- **System Tray Integration** - Minimize to tray, background operation
- **Comprehensive Logging** - All operations logged to `jarvis.log` with timestamps
- **Advanced Preferences Dialog** - Customize settings with GUI dialog
- **Keyboard Shortcuts** - Ctrl+N, O, Q, H, 1, 2, 3 and more
- **Built-in Help System** - F1 opens help with shortcuts and examples
- **About & Version Display** - Professional application branding
- **Debug Log Viewer** - View logs from Tools menu
- **Export Functionality** - Export command history to TXT/CSV
- **Update Checker** - Check for new versions

## ✨ Core Features

### 🎤 Advanced Voice Recognition & Speaker Identification
- **Real-time Voice Recognition** - Speak commands naturally and JARVIS understands
- **Speaker Identification** - JARVIS recognizes different users by voice
- **Voice Profile Management** - Create and manage multiple user profiles
- **5-Sample Verification** - Train the system with your voice for accurate recognition
- **MFCC-based Recognition** - Advanced audio feature extraction using librosa
- **Confidence Scoring** - Shows how confident JARVIS is about speaker identity

### 💻 Code Generation & Control
- **Multi-Language Support** - Python, JavaScript, HTML, Java, C++
- **Code Templates** - Pre-built templates for calculator, todo, web scraper
- **Editor Integration** - Auto-opens in VS Code or Kiro
- **Voice-Controlled** - "Create a calculator program" generates code instantly

### 🎵 YouTube Control
- Play videos by voice
- Pause/Resume playback
- Volume adjustment
- Skip forward/backward
- Fullscreen toggle
- Mute/unmute

### 📊 Information Services
- Real-time weather for any city
- Latest news headlines
- Current time and date
- System status (CPU, RAM, Battery)
- Public IP address
- Web search integration

## Features by Category

### Professional Interface
✅ Professional menu bar (File, Edit, View, Tools, Help)
✅ Keyboard shortcut accessibility (20+ shortcuts)
✅ System tray for background operation
✅ Preferences dialog for settings
✅ Professional window management
✅ Dark JARVIS-style theme

### Configuration & Persistence
✅ Automatic config saving (jarvis_config.json)
✅ Window state restoration
✅ Settings persistence between sessions
✅ Profile history tracking
✅ Voice settings memory

### Logging & Debugging
✅ Comprehensive application logging
✅ Timestamped log entries
✅ Debug log viewer in GUI (Tools menu)
✅ File-based logging (jarvis.log)
✅ Error tracking and reporting

### Data Management
✅ Export command history (TXT/CSV)
✅ Configuration backup
✅ Log file management
✅ Voice profile management
✅ History clearing

### User Experience
✅ Help system with F1
✅ About dialog with version info
✅ Graceful error handling
✅ Status messages
✅ Command history display

## Requirements

- Python 3.7+
- PyQt5 5.15.9
- SpeechRecognition 3.10.0
- pyttsx3 2.90
- requests 2.31.0
- beautifulsoup4 4.12.2
- psutil 5.9.6
- pywhatkit 5.4
- pyautogui 0.9.54
- librosa 0.10.0 (speaker recognition)
- numpy 1.24.3 (audio processing)
- scipy 1.11.0 (audio processing)
- PyAudio 0.2.13 (audio I/O)

## Quick Start

### Windows
```bash
# Double-click run.bat
# Or manually:
pip install -r requirements.txt
python main.py
```

**PyAudio on Windows:**
```bash
pip install pipwin
pipwin install PyAudio
```

### Linux/Mac
```bash
bash run.sh
```

### Manual Installation
```bash
pip install -r requirements.txt
python main.py
```

## Professional Features Quick Reference

### Keyboard Shortcuts

**File Operations:**
- Ctrl+N - New Voice Profile
- Ctrl+O - Open Profile
- Ctrl+Q - Exit Application

**Edit Operations:**
- Ctrl+H - Clear History
- Ctrl+, - Open Preferences

**Navigation:**
- Ctrl+1 - Voice Tab
- Ctrl+2 - YouTube Tab
- Ctrl+3 - Search Tab

**Tools:**
- F1 - Help & Shortcuts
- F5 - System Status

### Menu Bar
```
File → New Profile, Open Profile, Export History, Exit
Edit → Clear History, Preferences
View → Reset Layout, Tab Selection
Tools → System Status, News, Weather, Debug Log
Help → About, Help, Check Updates
```

### System Tray
- Double-click icon to show/hide
- Right-click for menu
- Application runs in background

### How Speaker Recognition Works

- **Training Phase**: First 5 voice samples train the system on your unique voice characteristics
- **Verification**: Once verified, JARVIS recognizes you automatically
- **Confidence Score**: Shows how confident the match is (e.g., "John (94%)")
- **Adaptive Learning**: Better accuracy with more samples
- **Local Processing**: Voice data stored locally in `voice_profiles/` folder

## Usage

### Voice Commands
Click the microphone button and say:
- "Hello JARVIS" / "How are you?"
- "Create a calculator program"
- "Make a todo list app in Python"
- "Generate a web scraper"
- "What time is it?"
- "Get weather for New York"
- "Show me the news"
- "Check system status"
- "What's my IP address?"
- "Search for Python programming"
- "Play [song name] on YouTube"
- "Pause" / "Resume"
- "Volume up" / "Volume down"
- "Skip forward" / "Go back"
- "Fullscreen" / "Mute"

JARVIS will respond in natural, human-like language!

### Text Commands
Type commands directly in the input field:
- `create calculator program` - Generate a calculator
- `make todo list` - Create a to-do list app
- `generate web scraper in python` - Create a web scraper
- `write javascript program` - Generate JavaScript code
- `create html page` - Generate an HTML template
- `time` - Show current time
- `date` - Show current date
- `weather [city]` - Get weather forecast
- `news` - Get latest headlines
- `system` - Show system status
- `search [query]` - Search the web
- `ip` - Get IP address
- `play [video name]` - Play video on YouTube
- `pause` / `resume` - Control playback
- `volume up` / `volume down` - Adjust volume
- `skip` / `back` - Navigate video
- `help` - See all available commands

## Directory Structure

```
jarvis_app/
├── main.py              # Main application file
├── code_generator.py    # Code generation module
├── requirements.txt     # Python dependencies
├── run.bat             # Windows launcher
├── run.sh              # Linux/Mac launcher
├── resources/          # Generated code files
├── YOUTUBE_GUIDE.md    # YouTube control guide
└── README.md           # This file
```

## Customization

### Change Theme Colors
Edit the color codes in `main.py`:
- `#00ff00` - Green text
- `#0a1428` - Dark background
- `#1a2332` - Secondary background

### Adjust Speech Properties
```python
self.engine.setProperty('rate', 150)      # Speech speed (50-300)
self.engine.setProperty('volume', 0.9)    # Volume (0.0-1.0)
```

### Add New Commands
Add conditions in `JarvisAI.perform_command()`:
```python
elif any(word in command for word in ['your_keyword']):
    return your_function()
```

## Troubleshooting

### No Audio Input
- Check microphone is connected and working
- Run `python -m speech_recognition` to test
- May need to install PortAudio on Linux: `sudo apt-get install portaudio19-dev`

### Speech-to-Text Errors
- Ensure internet connection (uses Google API)
- Speak clearly into microphone
- Reduce background noise

### PyQt5 Import Error
```bash
pip install --upgrade PyQt5
```

## YouTube Control Features

The YouTube control tab provides full playback control:
- **Play Videos**: Enter any song or video name and JARVIS will open it on YouTube
- **Pause/Resume**: Control playback with a click
- **Volume Control**: Increase or decrease volume
- **Skip Navigation**: Jump forward/backward 10 seconds
- **Fullscreen**: Toggle fullscreen mode
- **Mute**: Mute/unmute audio

All controls work via keyboard shortcuts sent to your browser, so make sure YouTube is open and focused for best results.

## Code Generation Features

JARVIS can now create programs for you! Just ask naturally:

**Supported Languages:**
- Python (.py)
- JavaScript (.js)
- HTML (.html)
- CSS (.css)
- And more!

**Built-in Templates:**
- **Calculator** - Full-featured calculator with operations
- **To-Do List** - Task manager with JSON storage
- **Web Scraper** - Extract data from websites
- **Custom Programs** - Generic templates for any language

**How it Works:**
1. Tell JARVIS what program you want
2. JARVIS generates the code with proper structure
3. File is saved in the `resources/` folder
4. Automatically opens in VS Code or Kiro IDE
5. Start coding immediately!

**Example Commands:**
- "Create a calculator program"
- "Make a todo list app in Python"
- "Generate a web scraper"
- "Write a JavaScript program"
- "Create an HTML page"
- "Make a calculator in VS Code" (specifies editor)

## Natural Language Processing

JARVIS now responds like a human! Try these conversational commands:
- "Hello JARVIS, how are you?"
- "Thanks for your help!"
- "What can you do?"
- "Play some relaxing music on YouTube"
- "Make it louder please"
- "Create a calculator for me"

JARVIS understands context and responds naturally, making interactions feel more personal and intuitive.

## Editor Integration

JARVIS automatically opens generated code in your preferred editor:

**Supported Editors:**
- **Kiro IDE** - Tried first by default
- **VS Code** - Falls back if Kiro not found
- **Default Editor** - System default as last resort

**Specify Editor:**
- "Create calculator in VS Code"
- "Make todo list in Kiro"
- Or let JARVIS choose automatically

**Setup:**
- Make sure `code` (VS Code) or `kiro` command is in your PATH
- On Windows, editors are usually auto-detected
- Generated files are in `jarvis_app/resources/`

## Future Enhancements
- AI-powered code generation with GPT integration
- More programming language templates
- Integration with smart home devices
- Spotify and other music platform support
- Email and calendar integration
- Custom voice profiles
- Multi-language support
- Code explanation and documentation features

## License
MIT License

## Author
Created as an AI Assistant Project - 2025
