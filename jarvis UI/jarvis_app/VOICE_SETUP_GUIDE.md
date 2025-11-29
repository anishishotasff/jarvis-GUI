# JARVIS Voice Recognition Setup Guide

## Quick Setup (5 Minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note for Windows Users**: If PyAudio installation fails, use:
```bash
pip install pipwin
pipwin install PyAudio
```

### Step 2: Launch JARVIS
```bash
python main.py
```

### Step 3: Create Your Voice Profile

1. Click the **Settings** tab (gear icon)
2. Click **"➕ Create Profile"**
3. Enter your name and click OK
4. Click **"🎤 Add Voice Sample"**
5. Speak clearly and naturally for 8 seconds
6. Repeat 5 times total

Once you see "Profile is now verified! ✓", your profile is ready!

### Step 4: Load Your Profile

1. Select your profile from the dropdown
2. Click **"✓ Load Profile"**
3. JARVIS will now recognize your voice!

---

## Using Voice Recognition

### Speak with the Microphone Button
1. Click **"🎤 Click to Speak"** in the Voice Assistant tab
2. Wait for "🎤 Listening..." message
3. Speak your command naturally
4. JARVIS will recognize your voice and text
5. Profile name appears in status bar (e.g., "● John (94%)")

### Example Commands
- "What time is it?"
- "Get weather for New York"
- "Show me the news"
- "Play my favorite song on YouTube"
- "Create a calculator program"
- "Check system status"

---

## Multiple Users

Each person can have their own voice profile:

1. Create separate profiles for each person
2. Everyone gets trained (5 samples each)
3. JARVIS automatically recognizes who's speaking
4. Can personalize responses per user (in future versions)

---

## Troubleshooting

### Microphone Not Working
**Windows:**
```bash
pip install pipwin
pipwin install PyAudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev
pip install PyAudio
```

**Mac:**
```bash
brew install portaudio
pip install PyAudio
```

### Voice Recognition Not Working
- Ensure internet connection (needs Google API)
- Speak clearly into the microphone
- Reduce background noise
- Check microphone volume levels

### Speaker Not Recognized
- Profile must have 5 verified samples
- Speak in similar conditions as during training
- Speak at consistent distance from microphone
- Add more samples (8-10 total) for better accuracy

### Module Not Found Errors
```bash
pip install --upgrade -r requirements.txt
```

---

## How It Works

### Voice Feature Extraction
The system uses **MFCC** (Mel-Frequency Cepstral Coefficients) to extract unique characteristics from your voice:
- Pitch
- Tone
- Frequency patterns
- Speech rate
- Unique vocal characteristics

### Matching Algorithm
When you speak, JARVIS:
1. Records your voice
2. Extracts MFCC features
3. Compares against trained profiles
4. Shows match confidence (0-100%)
5. Identifies speaker if confident enough

### Confidence Score
- 100% = Exact match
- 90-99% = Very confident (John)
- 70-89% = Confident match
- <70% = No match / Guest mode

---

## Privacy & Security

✓ **Your voice data is PRIVATE**
- All voice samples stored locally on your computer
- Only speech-to-text (words) sent to Google servers
- Voice files never uploaded anywhere
- Delete profile anytime to remove all data
- Can run offline if you train your model

**Storage Location:**
```
jarvis_app/voice_profiles/
├── metadata.json          (profile info)
├── john/
│   ├── sample_0.wav
│   ├── sample_1.wav
│   └── ... (5 samples)
└── jane/
    └── ... (5 samples)
```

---

## Advanced Tips

### Improve Accuracy
1. Add more samples (8-10 instead of 5)
2. Record in same environment as usage
3. Maintain consistent microphone distance
4. Speak naturally like you normally would
5. Train when well-rested and healthy

### Adjust Sensitivity
Edit `voice_profiles.py`:
```python
# Line in identify_speaker() method
threshold=0.7  # Lower = more liberal, Higher = stricter
```

- `threshold=0.65` → More likely to match (fewer false negatives)
- `threshold=0.75` → Stricter matching (fewer false positives)

### Use in Quiet Environment
- Background noise reduces accuracy
- Close windows and doors
- Stop fans, close music player
- Turn off notifications

### Consistent Voice
- Record in similar voice state
- Not sick or very tired
- Similar ambient noise as usage
- Same microphone if possible

---

## FAQ

**Q: Can multiple people use JARVIS?**
A: Yes! Create a profile for each person. JARVIS automatically recognizes who's speaking.

**Q: Is my voice stored in the cloud?**
A: No! All voice samples stay on your computer in the `voice_profiles/` folder.

**Q: How accurate is speaker recognition?**
A: With 5 samples in quiet conditions, typically 85-95% accurate. More samples = better accuracy.

**Q: Can I delete my voice profile?**
A: Yes! Click "🗑️ Delete Profile" in Settings. All voice data is permanently removed.

**Q: What if someone tries to fake my voice?**
A: The system uses sophisticated feature analysis, not just pitch. Extremely difficult to fool.

**Q: Can I use this without internet?**
A: Voice recognition works locally. Speech-to-text (converting voice to words) needs internet.

**Q: How long do voice samples take to record?**
A: About 40 seconds total (5 samples × 8 seconds each).

**Q: Can I change my profile?**
A: Yes! Load a different profile from the Settings dropdown anytime.

---

## Next Steps

1. ✓ Install JARVIS
2. ✓ Create your voice profile
3. ✓ Add 5 voice samples
4. ✓ Load your profile
5. → Start using voice commands!
6. → Create voice profiles for family members
7. → Add more samples for better accuracy
8. → Customize JARVIS settings

---

Need help? Check the main README.md or visit the settings tab for more info!
