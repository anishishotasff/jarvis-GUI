# JARVIS YouTube Control Guide

## Overview
JARVIS can now control YouTube playback directly from the GUI or through voice commands!

## How It Works
- Uses `pywhatkit` to open and play YouTube videos
- Uses `pyautogui` to send keyboard shortcuts to control playback
- Works with YouTube in your default web browser

## Voice Commands

### Playing Videos
- "Play [song/video name] on YouTube"
- "Play some relaxing music"
- "Play Bohemian Rhapsody"

### Playback Control
- "Pause" - Pauses the current video
- "Resume" / "Continue" - Resumes playback
- "Stop" - Also pauses the video

### Volume Control
- "Volume up" / "Louder" / "Increase volume"
- "Volume down" / "Quieter" / "Lower volume"
- "Mute" / "Unmute" / "Silence"

### Navigation
- "Skip" / "Forward" / "Next" - Skip forward 10 seconds
- "Back" / "Backward" / "Rewind" / "Previous" - Go back 10 seconds

### Display
- "Fullscreen" / "Full screen" - Toggle fullscreen mode

## GUI Controls

The YouTube Control tab provides buttons for all functions:

### Play Section
1. Enter video/song name in the text field
2. Click "▶️ Play on YouTube" or press Enter
3. JARVIS will open YouTube and start playing

### Control Buttons
- **⏸️ Pause** - Pause playback
- **▶️ Resume** - Resume playback
- **⏪ -10s** - Skip backward 10 seconds
- **⏩ +10s** - Skip forward 10 seconds
- **🔉 Volume Down** - Decrease volume
- **🔊 Volume Up** - Increase volume
- **🔇 Mute/Unmute** - Toggle mute
- **⛶ Fullscreen** - Toggle fullscreen

## YouTube Keyboard Shortcuts Used

JARVIS uses these standard YouTube shortcuts:
- `K` - Pause/Play
- `J` - Rewind 10 seconds
- `L` - Forward 10 seconds
- `Up Arrow` - Volume up
- `Down Arrow` - Volume down
- `M` - Mute/Unmute
- `F` - Fullscreen

## Tips for Best Results

1. **Browser Focus**: Make sure your browser window is visible and YouTube is the active tab
2. **First Time**: The first video may take a moment to open YouTube
3. **Multiple Videos**: You can play different videos by entering new names
4. **Voice Commands**: Speak clearly and naturally - JARVIS understands context!

## Troubleshooting

### Controls Not Working
- Ensure YouTube is open in your browser
- Make sure the browser window is not minimized
- Click on the YouTube video to ensure it's focused

### Video Won't Play
- Check your internet connection
- Verify `pywhatkit` is installed: `pip install pywhatkit`
- Try typing the video name more specifically

### Keyboard Shortcuts Not Responding
- Verify `pyautogui` is installed: `pip install pyautogui`
- Make sure no other application is capturing keyboard input
- Try clicking on the YouTube video first

## Examples

### Natural Conversation
```
You: "Hello JARVIS"
JARVIS: "Hello! I'm JARVIS, your personal assistant. How can I help you today?"

You: "Play some jazz music"
JARVIS: "Sure! I'm opening YouTube and playing 'some jazz music' for you right now."

You: "Make it louder"
JARVIS: "Turning up the volume for you!"

You: "Thanks!"
JARVIS: "You're very welcome! I'm always here to help."
```

### Quick Commands
```
"Play Imagine Dragons"
"Pause"
"Skip forward"
"Volume down"
"Fullscreen"
"Resume"
```

## Advanced Usage

### Specific Videos
Be specific for better results:
- "Play Bohemian Rhapsody by Queen"
- "Play Python tutorial for beginners"
- "Play relaxing rain sounds"

### Chaining Commands
You can give multiple commands in sequence:
1. "Play lofi hip hop"
2. Wait for video to start
3. "Volume down"
4. "Fullscreen"

Enjoy your enhanced JARVIS experience! 🎵
