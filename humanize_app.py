import sys
# Correctif pour Python 3.13 / Apple RTFM
sys.setrecursionlimit(5000)

import threading
import numpy as np
import soundfile as sf
from pedalboard import Pedalboard, Compressor, Chorus, LowpassFilter, Reverb, Distortion, HighpassFilter, PeakFilter
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from ttkthemes import ThemedTk

class HumanizeConfig:
    """
    PARAMÈTRES PROUVÉS (Score : 72% Spectral / 90% Temporel).
    NE PAS MODIFIER.
    """
    DRIFT = 0.0020              
    WOW_FLUTTER = 0.00055       
    DRIVE_KNEE = 2.80           
    NOISE_FLOOR = -42           
    WIDTH = 0.78                
    LOWPASS = 8500              

def apply_thermal_humanizer(audio, sr, config):
    num_samples = audio.shape[0]
    res = np.zeros_like(audio)
    t = np.arange(num_samples) / sr
    for ch in range(audio.shape[1]):
        jitter = np.random.normal(0, 0.0002, num_samples)
        thermal_drift = (np.sin(2 * np.pi * 0.18 * t) + jitter) * config.WOW_FLUTTER
        seed = config.DRIFT * (1.5 if ch == 0 else 3.5)
        drift = np.cumsum(np.random.normal(0, seed, num_samples))
        total_indices = np.clip(
            np.arange(num_samples) + drift + (thermal_drift * sr), 
            0, num_samples - 1
        ).astype(np.float32)
        res[:, ch] = np.interp(total_indices, np.arange(num_samples), audio[:, ch])
    return res

def humanize_engine(filepath, out_path, config):
    audio, sr = sf.read(filepath)
    if len(audio.shape) == 1: audio = audio.reshape(-1, 1)
    
    # 1. Rupture de phase 
    audio = apply_thermal_humanizer(audio, sr, config)
    
    # 2. Moteur de destruction de signature
    board = Pedalboard([
        HighpassFilter(cutoff_frequency_hz=60),
        PeakFilter(cutoff_frequency_hz=250, gain_db=3.0, q=0.7),
        Compressor(threshold_db=-18, ratio=8.0),
        Distortion(drive_db=8.5),
        LowpassFilter(cutoff_frequency_hz=config.LOWPASS),
        LowpassFilter(cutoff_frequency_hz=config.LOWPASS + 1500),
        Chorus(rate_hz=0.35, depth=0.45, mix=0.20),
        Reverb(room_size=0.35, wet_level=0.18, width=config.WIDTH)
    ])
    
    processed = board(audio, sr)
    
    # 3. Injection de bruit rose réactif
    pink_noise = np.random.normal(0, 10**(config.NOISE_FLOOR/20), processed.shape)
    processed += pink_noise * (0.5 + 0.5 * np.abs(processed))
    
    # Normalisation finale
    max_val = np.max(np.abs(processed))
    if max_val > 0: 
        processed = (processed / max_val) * 0.78
    
    sf.write(out_path, processed, sr)

class HumanizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HumanEaser V1 - Version Prouvée")
        self.root.geometry("500x320")
        
        self.main_frame = ttk.Frame(root, padding="25")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(self.main_frame, text="HUMANEASER V1", font=('Helvetica', 16, 'bold')).pack(pady=5)
        ttk.Label(self.main_frame, text="Suffixe : _TREATED", font=('Helvetica', 9, 'italic')).pack(pady=5)
        
        self.btn_select = ttk.Button(self.main_frame, text="FORGER LE RÉEL", command=self.process_files)
        self.btn_select.pack(pady=20)
        
        self.progress = ttk.Progressbar(self.main_frame, mode='determinate')
        self.progress.pack(fill=tk.X, pady=10)
        
        self.status_label = ttk.Label(self.main_frame, text="Stable.")
        self.status_label.pack(pady=5)

    def process_files(self):
        files = filedialog.askopenfilenames(filetypes=[("Audio Files", "*.wav *.mp3")])
        if not files: return
        self.btn_select.state(['disabled'])
        threading.Thread(target=self.run_engine, args=(files,), daemon=True).start()

    def run_engine(self, files):
        config = HumanizeConfig()
        for i, f in enumerate(files):
            p = Path(f)
            out = p.parent / f"{p.stem}_TREATED{p.suffix}"
            try:
                humanize_engine(str(p), str(out), config)
            except Exception as e:
                print(f"Erreur : {e}")
            self.progress['value'] = ((i + 1) / len(files)) * 100
            
        self.status_label.config(text="Forge terminée.")
        self.btn_select.state(['!disabled'])
        messagebox.showinfo("HumanEaser", "Signature humaine injectée (_TREATED).")

if __name__ == "__main__":
    root = ThemedTk(theme="black")
    app = HumanizerApp(root)
    root.mainloop()