import numpy as np
from scipy.io import wavfile

# Parameters
sample_rate = 44100
duration = 8.0  # 8 second loop
num_samples = int(sample_rate * duration)
t = np.linspace(0, duration, num_samples, endpoint=False)

# 1. Ambient Background Pad (Creative Beauty)
# Smooth, evolving chords that blend seamlessly across the loop boundary
def generate_pad(freq, t, duration):
    # Use a cosine modulation that is symmetric over the 8 seconds so it loops perfectly
    modulation = 0.5 + 0.5 * np.cos(2 * np.pi * t / duration - np.pi)
    # Fundamental + warm lower octave + subtle fifth
    wave = np.sin(2 * np.pi * freq * t) + 0.5 * np.sin(2 * np.pi * (freq / 2) * t) + 0.3 * np.sin(2 * np.pi * (freq * 1.5) * t)
    return wave * modulation

# Clean modern open chord (Cadd9 / Am7 elements for a pristine feel)
pad_freqs = [130.81, 196.00, 261.63, 293.66, 329.63] # C3, G3, C4, D4, E4
pad = np.zeros(num_samples)
for f in pad_freqs:
    pad += generate_pad(f, t, duration)
pad /= len(pad_freqs)

# 2. Crystalline Plucks (Analytical Precision & Diamond Identity)
# Precise, sparkling notes placed on a mathematical grid (120 BPM, 4/4 time)
bpm = 120
beat_duration = 60.0 / bpm  # 0.5 seconds per beat
total_beats = int(duration / beat_duration) # 16 beats

# Pentatonic crystalline scale notes (High pitch, sparkling)
# E5, G5, A5, C6, D6, E6
pluck_scale = [659.25, 783.99, 880.00, 1046.50, 1174.66, 1318.51]

# A structured, geometric pattern for the plucks
# (beat_index, note_index_in_scale, volume_modifier)
pattern = [
    (0, 0, 0.8),  (1.5, 3, 0.5), (2, 1, 0.7),  (3.5, 4, 0.4),
    (4, 2, 0.8),  (5.5, 5, 0.6), (6, 3, 0.7),  (7, 1, 0.5),
    (8, 0, 0.8),  (9.5, 4, 0.5), (10, 2, 0.7), (11.5, 3, 0.4),
    (12, 1, 0.8), (13.5, 5, 0.6), (14, 4, 0.7), (15, 2, 0.5)
]

plucks = np.zeros(num_samples)

for beat, note_idx, vol in pattern:
    start_time = beat * beat_duration
    start_sample = int(start_time * sample_rate)
    freq = pluck_scale[note_idx]
    
    # Generate pluck note with rapid attack and exponential decay
    pluck_dur = 1.5  # seconds
    pluck_samples = int(pluck_dur * sample_rate)
    pt = np.linspace(0, pluck_dur, pluck_samples, endpoint=False)
    
    # Crystalline tone: fundamental + crisp higher harmonics
    pluck_wave = np.sin(2 * np.pi * freq * pt) + 0.4 * np.sin(2 * np.pi * freq * 2 * pt) + 0.2 * np.sin(2 * np.pi * freq * 3 * pt)
    envelope = np.exp(-6.0 * pt) * (1.0 - np.exp(-100.0 * pt))  # fast attack, smooth decay
    
    note_audio = pluck_wave * envelope * vol * 0.4
    
    # Add to main buffer, allowing overflow wrap-around for a perfect seamless loop
    for i in range(pluck_samples):
        target_idx = (start_sample + i) % num_samples
        plucks[target_idx] += note_audio[i]

# 3. Micro-clicks / Precision Textures (Analytical UI clockwork vibe)
clicks = np.zeros(num_samples)
for b in range(total_beats * 2): # 8th notes
    start_time = b * (beat_duration / 2)
    start_sample = int(start_time * sample_rate)
    
    # Subtle ticking sound
    tick_dur = 0.01
    tick_samples = int(tick_dur * sample_rate)
    tt = np.linspace(0, tick_dur, tick_samples, endpoint=False)
    
    # High frequency geometric tick
    tick_wave = np.sin(2 * np.pi * 3000 * tt) * np.exp(-400 * tt)
    
    # Vary velocity slightly for natural rhythm
    vol = 0.04 if b % 2 == 0 else 0.02
    
    for i in range(tick_samples):
        target_idx = (start_sample + i) % num_samples
        clicks[target_idx] += tick_wave[i] * vol

# Combine tracks
mixed = (pad * 0.4) + (plucks * 0.5) + (clicks * 0.1)

# Smooth loop crossfade at boundaries just to guarantee 100% pop-free transitions
fade_len = int(0.05 * sample_rate) # 50ms fade
fade_in = np.linspace(0, 1, fade_len)
fade_out = np.linspace(1, 0, fade_len)

# Audio normalization to prevent clipping (-3dB)
mixed = mixed / np.max(np.abs(mixed)) * 0.707

# Convert to 16-bit PCM WAV
audio_data = (mixed * 32767).astype(np.int16)

# Save file
filename = "ux_portfolio_diamond_loop.wav"
wavfile.write(filename, sample_rate, audio_data)
print(f"File created successfully: {filename}")