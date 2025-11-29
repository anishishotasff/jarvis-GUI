import os
import json
import numpy as np
import librosa
from pathlib import Path

class VoiceProfileManager:
    """Manage voice profiles for speaker identification"""
    
    def __init__(self, profiles_dir="voice_profiles"):
        self.profiles_dir = profiles_dir
        self.profiles = {}
        self.create_profiles_directory()
        self.load_profiles()
    
    def create_profiles_directory(self):
        """Create voice profiles directory if it doesn't exist"""
        if not os.path.exists(self.profiles_dir):
            os.makedirs(self.profiles_dir)
    
    def load_profiles(self):
        """Load all voice profiles from disk"""
        metadata_file = os.path.join(self.profiles_dir, "metadata.json")
        if os.path.exists(metadata_file):
            try:
                with open(metadata_file, 'r') as f:
                    self.profiles = json.load(f)
            except:
                self.profiles = {}
        else:
            self.profiles = {}
    
    def save_profiles(self):
        """Save profiles metadata to disk"""
        metadata_file = os.path.join(self.profiles_dir, "metadata.json")
        with open(metadata_file, 'w') as f:
            json.dump(self.profiles, f, indent=2)
    
    def create_profile(self, name):
        """Create a new voice profile"""
        if name in self.profiles:
            return False, f"Profile '{name}' already exists"
        
        profile_dir = os.path.join(self.profiles_dir, name)
        if not os.path.exists(profile_dir):
            os.makedirs(profile_dir)
        
        self.profiles[name] = {
            "name": name,
            "samples": [],
            "created": str(Path.ctime.__self__()),
            "verified": False
        }
        self.save_profiles()
        return True, f"Profile '{name}' created successfully"
    
    def add_voice_sample(self, name, audio_path):
        """Add a voice sample to a profile"""
        if name not in self.profiles:
            return False, f"Profile '{name}' does not exist"
        
        if not os.path.exists(audio_path):
            return False, f"Audio file '{audio_path}' not found"
        
        # Copy audio file to profile directory
        profile_dir = os.path.join(self.profiles_dir, name)
        sample_name = f"sample_{len(self.profiles[name]['samples'])}.wav"
        sample_path = os.path.join(profile_dir, sample_name)
        
        try:
            with open(audio_path, 'rb') as src:
                with open(sample_path, 'wb') as dst:
                    dst.write(src.read())
            
            self.profiles[name]["samples"].append(sample_name)
            
            # Check if we have enough samples (5) for verification
            if len(self.profiles[name]["samples"]) >= 5:
                self.profiles[name]["verified"] = True
            
            self.save_profiles()
            return True, f"Voice sample added to '{name}' profile"
        except Exception as e:
            return False, f"Error adding sample: {str(e)}"
    
    def extract_features(self, audio_path):
        """Extract MFCC features from audio file"""
        try:
            y, sr_val = librosa.load(audio_path, sr=None)
            mfcc = librosa.feature.mfcc(y=y, sr=sr_val, n_mfcc=13)
            mfcc_mean = np.mean(mfcc, axis=1)
            mfcc_std = np.std(mfcc, axis=1)
            features = np.concatenate([mfcc_mean, mfcc_std])
            return features
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None
    
    def identify_speaker(self, audio_path, threshold=0.7):
        """Identify speaker from voice sample"""
        unknown_features = self.extract_features(audio_path)
        if unknown_features is None:
            return None, 0.0
        
        best_match = None
        best_score = 0.0
        
        for profile_name, profile_data in self.profiles.items():
            if not profile_data["verified"]:
                continue
            
            profile_scores = []
            profile_dir = os.path.join(self.profiles_dir, profile_name)
            
            for sample in profile_data["samples"][:3]:  # Use first 3 samples
                sample_path = os.path.join(profile_dir, sample)
                sample_features = self.extract_features(sample_path)
                
                if sample_features is not None:
                    # Calculate similarity (cosine similarity)
                    similarity = np.dot(unknown_features, sample_features) / (
                        np.linalg.norm(unknown_features) * np.linalg.norm(sample_features)
                    )
                    profile_scores.append(similarity)
            
            if profile_scores:
                avg_score = np.mean(profile_scores)
                if avg_score > best_score:
                    best_score = avg_score
                    best_match = profile_name
        
        if best_score >= threshold:
            return best_match, best_score
        return None, best_score
    
    def get_profiles_list(self):
        """Get list of all profiles"""
        return list(self.profiles.keys())
    
    def get_verified_profiles(self):
        """Get list of verified profiles"""
        return [name for name, data in self.profiles.items() if data["verified"]]
    
    def delete_profile(self, name):
        """Delete a voice profile"""
        if name not in self.profiles:
            return False, f"Profile '{name}' does not exist"
        
        import shutil
        profile_dir = os.path.join(self.profiles_dir, name)
        try:
            if os.path.exists(profile_dir):
                shutil.rmtree(profile_dir)
            del self.profiles[name]
            self.save_profiles()
            return True, f"Profile '{name}' deleted successfully"
        except Exception as e:
            return False, f"Error deleting profile: {str(e)}"
    
    def get_profile_info(self, name):
        """Get information about a profile"""
        if name not in self.profiles:
            return None
        return self.profiles[name]
