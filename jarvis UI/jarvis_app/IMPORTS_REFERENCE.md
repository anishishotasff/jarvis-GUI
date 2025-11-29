# JARVIS - Complete Module Imports Reference

## Overview
This document provides a comprehensive reference of all modules imported in the JARVIS project, their purposes, and usage contexts.

---

## 1. Standard Library Modules

### Core System Modules
| Module | Purpose | Used For |
|--------|---------|----------|
| `sys` | System-specific parameters and functions | Application startup, exit handling |
| `os` | Operating system interactions | File/directory operations, environment variables |
| `json` | JSON encoding/decoding | Configuration file handling, data serialization |
| `logging` | Logging framework | Application logging, debugging, error tracking |
| `threading` | Multi-threading | Concurrent operations (legacy - PyQt5 threading preferred) |
| `time` | Time-related functions | Delays, timing operations, sleep functions |
| `shutil` | File operations | File copying, directory operations, cleanup |

### Text & Pattern Processing
| Module | Purpose | Used For |
|--------|---------|----------|
| `re` | Regular expressions | String pattern matching, text parsing |
| `subprocess` | Process management | External program execution, system commands |

### Date & Time
| Module | Purpose | Used For |
|--------|---------|----------|
| `datetime.datetime` | Date and time handling | Timestamps, logging, time display |
| `pathlib.Path` | Object-oriented filesystem paths | File path handling, directory operations |

### Network & Web Browsing
| Module | Purpose | Used For |
|--------|---------|----------|
| `webbrowser` | Web browser control | Opening URLs in default browser |

---

## 2. PyQt5 GUI Framework (v5.15.9)

### Core Components (`PyQt5.QtWidgets`)
| Widget | Purpose |
|--------|---------|
| `QApplication` | Main application instance |
| `QMainWindow` | Main application window |
| `QWidget` | Base widget class |
| `QVBoxLayout` | Vertical layout manager |
| `QHBoxLayout` | Horizontal layout manager |
| `QGridLayout` | Grid-based layout manager |
| `QSplitter` | Resizable split panels |
| `QFrame` | Frame container widget |

### Input & Display Widgets (`PyQt5.QtWidgets`)
| Widget | Purpose |
|--------|---------|
| `QPushButton` | Clickable buttons |
| `QLabel` | Text/image display |
| `QLineEdit` | Single-line text input |
| `QTextEdit` | Multi-line text editor |
| `QComboBox` | Dropdown selector |
| `QSlider` | Value selection slider |
| `QListWidget` | List display container |
| `QListWidgetItem` | Individual list items |
| `QTabWidget` | Tabbed interface |

### Dialogs & Menus (`PyQt5.QtWidgets`)
| Component | Purpose |
|-----------|---------|
| `QFileDialog` | File selection dialogs |
| `QMessageBox` | Message/confirmation dialogs |
| `QInputDialog` | User input dialogs |
| `QDialog` | Custom dialog base class |
| `QMenu` | Dropdown/context menus |
| `QAction` | Menu actions/shortcuts |
| `QSystemTrayIcon` | System tray integration |

### Signals & Threading (`PyQt5.QtCore`)
| Component | Purpose |
|-----------|---------|
| `Qt` | Qt constants and enumerations |
| `QTimer` | Periodic task scheduling |
| `QThread` | Threading support for long operations |
| `QObject` | Base object with signal support |
| `pyqtSignal` | Signal/slot mechanism decorator |
| `QSize` | Size specification object |

### GUI Components (`PyQt5.QtGui`)
| Component | Purpose |
|-----------|---------|
| `QFont` | Font configuration and styling |
| `QColor` | Color definition and management |
| `QPixmap` | Image and pixmap handling |
| `QIcon` | Icon management for buttons/menus |
| `QImage` | Advanced image manipulation |

---

## 3. Third-Party Libraries

### Web & API Access
| Package | Version | Purpose | Used For |
|---------|---------|---------|----------|
| `requests` | 2.31.0 | HTTP requests library | API calls, web requests |
| `beautifulsoup4` | 4.12.2 | HTML/XML parsing | Web scraping, HTML parsing |

### Voice & Audio
| Package | Version | Purpose | Used For |
|---------|---------|---------|----------|
| `pyttsx3` | 2.90 | Text-to-speech engine | Voice output, speech synthesis |
| `SpeechRecognition` | 3.10.0 | Speech recognition API | Voice input, command recognition |
| `PyAudio` | 0.2.13 | Audio I/O library | Audio recording/playback (optional) |

### Audio Processing
| Package | Version | Purpose | Used For |
|---------|---------|---------|----------|
| `librosa` | 0.10.0 | Audio analysis library | MFCC extraction, speaker recognition |
| `numpy` | 1.24.3 | Numerical computing | Array operations, voice feature extraction |
| `scipy` | 1.11.0 | Scientific computing | Signal processing, feature analysis |

### System Automation
| Package | Version | Purpose | Used For |
|---------|---------|---------|----------|
| `pywhatkit` | 5.4 | WhatsApp automation | WhatsApp messaging, YouTube control |
| `pyautogui` | 0.9.54 | GUI automation | Mouse/keyboard automation, screen control |

### System Monitoring
| Package | Version | Purpose | Used For |
|---------|---------|---------|----------|
| `psutil` | 5.9.6 | System utilities | CPU, memory, disk monitoring |

---

## 4. Project Custom Modules

| Module | File | Purpose |
|--------|------|---------|
| `CodeGenerator` | `code_generator.py` | Code template generation |
| `VoiceProfileManager` | `voice_profiles.py` | Voice profile management & speaker identification |

---

## 5. Module Usage by Feature

### Voice Recognition & Processing
```
speech_recognition (sr)
librosa
numpy
pyaudio
pyttsx3
scipy (via librosa)
```

### GUI & User Interface
```
PyQt5.QtWidgets (all components)
PyQt5.QtCore (signals, threading)
PyQt5.QtGui (fonts, colors, icons)
```

### Web & Information Retrieval
```
requests
beautifulsoup4
webbrowser
pywhatkit (YouTube control)
```

### System Operations
```
os
subprocess
sys
pathlib
pyautogui
pywhatkit
psutil
```

### Data Management
```
json
logging
sqlite3 (optional)
```

### Text Processing
```
re
webbrowser
```

---

## 6. Import Best Practices Used

✅ **Organized by Category**: Imports grouped by functionality
✅ **Inline Comments**: Each import has explanatory comment
✅ **Conditional Imports**: PyAudio wrapped in try-except for graceful degradation
✅ **Aliasing**: Used meaningful aliases (sr, kit, np)
✅ **No Circular Imports**: Custom modules imported after standard library
✅ **Logging Setup**: Configured immediately after imports

---

## 7. Requirements Installation

All dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
# GUI Framework
pip install PyQt5==5.15.9

# Web & API
pip install requests==2.31.0
pip install beautifulsoup4==4.12.2

# Voice & Audio
pip install pyttsx3==2.90
pip install SpeechRecognition==3.10.0
pip install PyAudio==0.2.13

# Audio Processing
pip install librosa==0.10.0
pip install numpy==1.24.3
pip install scipy==1.11.0

# System Automation
pip install pywhatkit==5.4
pip install pyautogui==0.9.54

# System Monitoring
pip install psutil==5.9.6
```

---

## 8. Dependency Compatibility

| Requirement | Installed | Status |
|------------|-----------|--------|
| Python | 3.7+ | ✅ Required |
| PyQt5 | 5.15.9 | ✅ Core GUI |
| numpy | 1.24.3 | ✅ Audio processing |
| librosa | 0.10.0 | ✅ Voice analysis |
| requests | 2.31.0 | ✅ Web requests |
| pyttsx3 | 2.90 | ✅ Text-to-speech |
| SpeechRecognition | 3.10.0 | ✅ Voice input |
| PyAudio | 0.2.13 | ⚠️ Optional (audio I/O) |

---

## 9. Optional Dependencies

### PyAudio (Audio Recording)
Required for voice input recording. If not installed:
- Voice commands still work via text input
- Warning logged: "PyAudio not available - audio recording disabled"
- Installation: `pip install PyAudio==0.2.13`

**Windows Installation Notes:**
```bash
# Pre-built wheel (recommended)
pip install pipwin
pipwin install pyaudio

# Or from requirements
pip install PyAudio==0.2.13
```

---

## 10. Logging Configuration

Logging is configured immediately after imports:

```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('jarvis.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)
```

**Logging Output:**
- **File**: `jarvis.log` (persistent, timestamped entries)
- **Console**: Standard output stream

---

## 11. Environment Variables (Optional)

Some optional environment configurations:
```python
JARVIS_DEBUG=1        # Enable debug logging
JARVIS_VOICE_SPEED=150  # Default voice speed (WPM)
JARVIS_VOLUME=0.9     # Default volume level
```

---

## 12. Module Import Order (Correct Sequence)

1. ✅ Standard library imports
2. ✅ Third-party library imports
3. ✅ Project custom module imports
4. ✅ Logging configuration
5. ✅ Application constants
6. ✅ Class definitions

This order is followed in `main.py` for optimal dependency resolution.

---

## Summary

**Total Modules Imported**: 40+
- **Standard Library**: 15 modules
- **PyQt5 Components**: 22 classes from 3 modules
- **Third-Party Libraries**: 11 packages
- **Custom Modules**: 2 classes

**All imports are documented, organized, and production-ready.**

For questions or additions, refer to individual module documentation or source files.
