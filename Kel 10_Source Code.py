import customtkinter as ctk
from tkinter import filedialog
from tkinter import messagebox
import librosa
from PIL import Image
import librosa.display
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.signal import find_peaks
from scipy.signal.windows import gaussian
from IPython.display import Audio
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pygame
import soundfile as sf

sr_global = None
y_band = None
y_harmonic = None
y_percussive = None
is_playing = False
current_mode = "full"

pygame.mixer.init()
ctk.set_appearance_mode("light")

def halaman(hal):
    hal = hal
    lebar = hal.winfo_screenwidth()
    tinggi = hal.winfo_screenheight()
    hal.geometry(f"{lebar}x{tinggi}+0+0")

    hal.title("Colorful Tune :>")
    hal.configure(fg_color='#f7cac9')

    gambar1 = ctk.CTkImage(Image.open(r'gambar\teks_judul.png'),
                                 size=(1020, 200))
    judul_atas = ctk.CTkLabel(hal,
                            image=gambar1,
                            text='',
                            anchor='center')
    judul_atas.place(y=-30, x=170)

        # frame kiri
    frame1 = ctk.CTkScrollableFrame(hal,
                        width=500,
                        height=450,
                        fg_color='#91a8d0',
                        corner_radius=10)
    frame1.place(y=180, x=40)
    label_pilih = ctk.CTkLabel(frame1,
                                text='Explore your taste of music',
                                text_color='#393d7e',
                                font=('Poppins', 30, 'bold'))
    label_pilih.pack(padx=20, pady=10, anchor="nw")
    button_pilih = ctk.CTkButton(frame1,
                                text='Choose your file',
                                width=440,
                                height=50,
                                anchor='center',
                                fg_color='#f7cac9',
                                font=('Poppins',20),
                                text_color='#393d7e',
                                command=lambda: open_file(frame_d1, frame_d2, plot_frame, hal))
    button_pilih.pack(pady=10, fill='x')

    # frame button mainin musik ya best
    frame_button = ctk.CTkFrame(frame1,
                                height=150,
                                width=440,
                                fg_color='white')
    frame_button.pack(pady=(10, 15), expand=True, fill='x')
    button_full = ctk.CTkButton(frame_button,
                                text="Play Full Audio",
                                font=('Poppins',15, 'bold'),
                                text_color='#f7cac9',
                                fg_color='#393d7e',
                                corner_radius=5,
                                height=40,
                                width=400,
                                command=lambda: play_audio("full"))
    button_full.pack(pady=5, padx=5)
    button_harm = ctk.CTkButton(frame_button,
                                text="Play Harmonic",
                                font=('Poppins',15, 'bold'),
                                text_color='#f7cac9',
                                fg_color='#393d7e',
                                corner_radius=5,
                                height=40,
                                width=400,
                                command=lambda: play_audio("harmonic"))
    button_harm.pack(pady=5, padx=5)
    button_perc = ctk.CTkButton(frame_button,
                                text="Play Percusive",
                                font=('Poppins',15, 'bold'),
                                text_color='#f7cac9',
                                fg_color='#393d7e',
                                corner_radius=5,
                                height=40,
                                width=400,
                                command=lambda: play_audio("percussive"))
    button_perc.pack(pady=5, padx=5)

    frame_control = ctk.CTkFrame(frame_button,
                                 fg_color="transparent")
    frame_control.pack(pady=(10, 5))
    button_pause = ctk.CTkButton(frame_control,
                                width=50,
                                height=40,
                                text='⏸',
                                text_color='#393d7e',
                                fg_color='#f7cac9',
                                corner_radius=5,
                                command=pause_audio
                                )
    button_pause.pack(side="left", padx=5)
    button_stop = ctk.CTkButton(frame_control,
                                width=50,
                                height=40,
                                text='⏹',
                                text_color='#393d7e',
                                fg_color='#f7cac9',
                                corner_radius=5,
                                command=stop_audio)
    button_stop.pack(side="left", padx=5)
    button_resume = ctk.CTkButton(frame_control,
                                height=40,
                                width=50,
                                text='▶',
                                text_color='#393d7e',
                                fg_color='#f7cac9',
                                corner_radius=5,
                                command=resume_audio)
    button_resume.pack(side="left", padx=5)

    frame_d1 = ctk.CTkTextbox(frame1,
                            fg_color='white',
                            height=280,
                            width=440,
                            font=("Poppins", 14))
    frame_d1.pack(pady=(0, 20), fill='x')

        # frame kanan
    frame2 = ctk.CTkScrollableFrame(hal,
                            width=720,
                            height=450,
                            fg_color='#91a8d0',
                            corner_radius=10)
    frame2.place(y=180, x=590)

    label_f2 = ctk.CTkLabel(frame2,
                            text='Segment Structure',
                            text_color='#393d7e',
                            font=('Poppins', 30, 'bold'))
    label_f2.pack(padx=20, pady=10, anchor="nw")

    plot_frame = ctk.CTkFrame(
    frame2,
    fg_color="white",
    corner_radius=8,
    width=680,
    height=350
    )
    plot_frame.pack(padx=10, pady=15, fill="both", expand=True)

    frame_d2 = ctk.CTkTextbox(frame2,
                              width=680,
                              height=200,
                              font=("Poppins", 16))
    frame_d2.pack(padx=10, pady=(0, 15), fill="x")


def open_file(frame_d1, frame_d2, plot_frame, app):
    frame_d1.delete('1.0', 'end')
    file_path = filedialog.askopenfilename(
            parent=app,
            title="Pilih File Audio",
            filetypes=(("Audio Files", "*.wav *.mp3"), ("All Files", "*.*"))
        )

    if file_path:
        y, sr = load_audio(file_path)
        duration = len(y) / sr
        frame_d1.insert("end", f"File: {file_path}\n")
        frame_d1.insert("end", f"Durasi: {to_min_sec(duration)}\n")

        # Optional filtering
        try:
            y_filtered = bandpass_filter(y, sr)
            frame_d1.insert("end", "Bandpass Filtering Berhasil\n")
        except Exception as e:
            y_filtered = y
            frame_d1.insert("end", f"Filtering gagal dan dilewati dikarenakan", e)

        # HPSS (tetap dipanggil karena kamu pakai di fitur)
        y_harm, y_perc = hpss(y_filtered)
        frame_d1.insert("end", "HPSS Berhasil\n\n")

        # inisialisasi ke global
        global sr_global, y_band, y_harmonic, y_percussive

        sr_global = sr
        y_band = y_filtered
        y_harmonic = y_harm
        y_percussive = y_perc

        sf.write("temp_full.wav", y_band, sr)
        sf.write("temp_harmonic.wav", y_harmonic, sr)
        sf.write("temp_percussive.wav", y_percussive, sr)

        frame_d1.insert("end", "Audio siap diputar!\n\n")

        # Feature extraction
        features = extract_features(y_filtered, sr)
        feature_means = np.mean(features, axis=1)

        frame_d1.insert("end", f"Features shape: {features.shape} (features x frames)\n\n")
        feature_names = [
            "RMS",
            "RMS Harmonic",
            "RMS Percussive",
            "Spectral Centroid",
            "Spectral Bandwidth",
            "Spectral Flatness",
            "Spectral Rolloff",
            "Spectral Flux"
        ]
        frame_d1.insert("end", "Mean tiap fitur:\n")
        for name, mean_val in zip(feature_names, feature_means):
            frame_d1.insert("end", f"- {name}: {mean_val:.4f}\n")        

        # Novelty computation (SSM-based)
        peaks, novelty = compute_novelty(features)
        frame_d1.insert("end", f"Detected {len(peaks)} novelty peaks\n")

        # Segment creation
        segments = get_segments(
            peaks,
            total_length=duration,
            hop_length=1024,
            sr=sr
        )

        labels = label_segments(segments)

        # Print segment info
        frame_d2.delete("1.0", "end")
        frame_d2.insert("end", "Segment\n\n")
        for i, ((start, end), label) in enumerate(zip(segments, labels)):
            frame_d2.insert(
                "end",
                f"{i+1}. {label} : {to_min_sec(start)} - {to_min_sec(end)}\n"
            )

        # Visualization
        for widget in plot_frame.winfo_children():
            widget.destroy()

        fig = plot_segments(y, sr, segments, labels)

        canvas = FigureCanvasTkAgg(fig, master=plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    else: 
        messagebox.showwarning('Gagal :(', 'Pilih file dengan tipe ".wav" atau ".mp3"!')
        return

def to_min_sec(t):
    m = int(t // 60)
    s = int(t % 60)
    return f"{m}:{s:02d}"

def checkerboard_kernel(size=12):
    g = gaussian(size, std=size/3)
    K = np.outer(g, g)
    half = size // 2
    mat = np.zeros((size, size))
    mat[:half,:half] = 1
    mat[half:,half:] = 1
    mat[:half,half:] = -1
    mat[half:,:half] = -1
    return mat * K

def normalize_features(F):
    F_norm = np.zeros_like(F)
    for i in range(F.shape[0]):
        mu = np.mean(F[i])
        sigma = np.std(F[i]) + 1e-8
        F_norm[i] = (F[i] - mu) / sigma
    return F_norm

def load_audio(file_path, sr=11025):
    y, sr = librosa.load(file_path, sr=sr)
    return y, sr

def bandpass_filter(y, sr, lowcut=100, highcut=None, order=5):
    nyq = 0.5 * sr
    if highcut is None or highcut > nyq:
        highcut = nyq - 100
    b, a = signal.butter(order, [lowcut/nyq, highcut/nyq], btype='band')
    y_filtered = signal.filtfilt(b, a, y)
    return y_filtered

def hpss(y):
    y_harm, y_perc = librosa.effects.hpss(y)
    return y_harm, y_perc

# fungsi pemutaran audio
def play_audio(mode="full"):
    global current_mode, is_playing, sr_global
    if sr_global is None:
        return

    current_mode = mode

    if mode == "full":
        filename = "temp_full.wav"
    elif mode == "harmonic":
        filename = "temp_harmonic.wav"
    else:
        filename = "temp_percussive.wav"

    pygame.mixer.music.stop()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    is_playing = True
def pause_audio():
    global is_playing
    pygame.mixer.music.pause()
    is_playing = False
def resume_audio():
    global is_playing
    pygame.mixer.music.unpause()
    is_playing = True
def stop_audio():
    global is_playing
    pygame.mixer.music.stop()
    is_playing = False

def extract_features(y, sr, hop_length=1024, n_fft=2048):
    y_harm, y_perc = librosa.effects.hpss(y)

    rms = librosa.feature.rms(y=y, hop_length=hop_length)[0]
    rms_harm = librosa.feature.rms(y=y_harm, hop_length=hop_length)[0]
    rms_perc = librosa.feature.rms(y=y_perc, hop_length=hop_length)[0]

    S = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=hop_length))
    centroid = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    bandwidth = librosa.feature.spectral_bandwidth(S=S, sr=sr)[0]
    flatness = librosa.feature.spectral_flatness(S=S)[0]
    rolloff = librosa.feature.spectral_rolloff(S=S, sr=sr, roll_percent=0.8)[0]

    spectral_flux = librosa.onset.onset_strength(y=y, sr=sr)

    features = [rms, rms_harm, rms_perc, centroid, bandwidth, flatness, rolloff, spectral_flux]
    
    min_len = min(len(f) for f in features)
    features = np.vstack([f[:min_len] for f in features])

    return features

def compute_ssm(F):
    F_norm = normalize_features(F)

    # cosine similarity
    S = np.dot(F_norm.T, F_norm)
    S /= np.maximum(
        np.linalg.norm(F_norm.T, axis=1, keepdims=True) @
        np.linalg.norm(F_norm.T, axis=1, keepdims=True).T,
        1e-8
    )
    kernel = np.eye(9) / 9
    S = signal.convolve2d(S, kernel, mode='same')

    return S


def compute_novelty(F):
    S = compute_ssm(F)

    kernel = checkerboard_kernel(40)

    nov = signal.convolve2d(S, kernel, mode='same')
    nov = np.mean(nov, axis=0)
    nov = np.maximum(0, nov)

    nov = signal.savgol_filter(nov, 9, 2)
    nov = nov - signal.medfilt(nov, 31)
    nov = (nov - nov.min()) / (nov.max() - nov.min() + 1e-9)

    peaks, _ = find_peaks(
        nov,
        distance=80,
        prominence=0.3 * np.std(nov)
    )

    return peaks, nov


def get_segments(peaks, total_length, hop_length=1024, sr=11025):
    times = peaks * hop_length / sr
    times = np.concatenate(([0], times, [total_length]))
    segments = [(times[i], times[i+1]) for i in range(len(times)-1)]
    return segments

def label_segments(
        segments,
        intro_max=2.0,
        outro_min=2.0,
        duration_tol=2.0):

    labels = [''] * len(segments)
    durations = np.array([end - start for start, end in segments])

    # Intro
    if durations[0] >= intro_max:
        labels[0] = 'Intro'

    # Outro
    if durations[-1] >= outro_min:
        labels[-1] = 'Outro'

    # Segmen tengah
    mid_idx = [i for i in range(len(segments)) if labels[i] == '']
    mid_dur = durations[mid_idx]

    uniq, counts = np.unique(np.round(mid_dur), return_counts=True)
    chorus_dur = uniq[np.argmax(counts)]

    for i in mid_idx:
        if abs(durations[i] - chorus_dur) <= duration_tol:
            labels[i] = 'Chorus'
        else:
            labels[i] = 'Verse'

    return labels

def plot_segments(y, sr, segments, labels):
    S = librosa.feature.melspectrogram(y=y, sr=sr)
    S_dB = librosa.power_to_db(S, ref=np.max)

    fig, ax = plt.subplots(figsize=(7, 4))

    img = librosa.display.specshow(
        S_dB,
        sr=sr,
        x_axis='time',
        y_axis='mel',
        ax=ax
    )

    for (start, end), label in zip(segments, labels):
        ax.axvline(start, color='w', linestyle='--', alpha=0.7)
        ax.text(
            (start + end) / 2,
            sr / 200,
            label,
            color='w',
            ha='center',
            va='bottom',
            fontsize=9,
            weight='bold'
        )

    ax.set_title('Mel Spectrogram with Segment Labels')
    fig.colorbar(img, ax=ax, format='%+2.0f dB')

    return fig

app = ctk.CTk()
halaman(app)
app.mainloop()