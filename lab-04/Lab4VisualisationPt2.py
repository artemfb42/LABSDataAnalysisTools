import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, CheckButtons
from scipy import signal

INIT_AMP = 1.0
INIT_FREQ = 0.505
INIT_PHASE = 0.0
INIT_NOISE_MEAN = 0.0
INIT_NOISE_COV = 0.079
INIT_CUTOFF = 18.28

fs = 1000
t = np.linspace(0, 10, fs, endpoint=False)
base_noise = np.random.normal(0, 1, len(t))

def get_clean_harmonic(amp, freq, phase):
    return amp * np.sin(2 * np.pi * freq * t + phase)

def get_current_noise(mean, cov):
    return base_noise * np.sqrt(cov) + mean

def apply_filter(data, cutoff_freq):
    nyq = 0.5 * fs
    normal_cutoff = cutoff_freq / nyq
    if normal_cutoff <= 0 or normal_cutoff >= 1: 
        return data
    b, a = signal.butter(3, normal_cutoff, btype='low')
    return signal.filtfilt(b, a, data)

fig, ax = plt.subplots(figsize=(10, 8))
plt.subplots_adjust(bottom=0.45, right=0.95)

clean_y = get_clean_harmonic(INIT_AMP, INIT_FREQ, INIT_PHASE)
noise_y = get_current_noise(INIT_NOISE_MEAN, INIT_NOISE_COV)
noisy_y = clean_y + noise_y
filtered_y = apply_filter(noisy_y, INIT_CUTOFF)

line_clean, = ax.plot(t, clean_y, lw=2, color='blue', label='Clean Harmonic')
line_noisy, = ax.plot(t, noisy_y, lw=1.5, color='orange', alpha=0.7, label='Noisy Harmonic')
line_filtered, = ax.plot(t, filtered_y, lw=2, color='red', linestyle='--', label='Filtered Harmonic')

ax.set_ylim(-3, 3)
ax.set_title("Harmonic Signal Analysis")
ax.set_xlabel("Time (t)")
ax.set_ylabel("Amplitude")
ax.legend(loc='upper right')
ax.grid(True, linestyle='--', alpha=0.6)

ax_color = 'lightgrey'
ax_amp = plt.axes([0.15, 0.35, 0.5, 0.025], facecolor=ax_color)
ax_freq = plt.axes([0.15, 0.30, 0.5, 0.025], facecolor=ax_color)
ax_phase = plt.axes([0.15, 0.25, 0.5, 0.025], facecolor=ax_color)
ax_noise_mean = plt.axes([0.15, 0.15, 0.5, 0.025], facecolor=ax_color)
ax_noise_cov = plt.axes([0.15, 0.10, 0.5, 0.025], facecolor=ax_color)
ax_cutoff = plt.axes([0.15, 0.05, 0.5, 0.025], facecolor=ax_color)

sl_amp = Slider(ax_amp, 'Amplitude', 0.1, 3.0, valinit=INIT_AMP)
sl_freq = Slider(ax_freq, 'Frequency', 0.1, 10.0, valinit=INIT_FREQ)
sl_phase = Slider(ax_phase, 'Phase', 0.0, 2*np.pi, valinit=INIT_PHASE)
sl_noise_mean = Slider(ax_noise_mean, 'Noise Mean', -1.0, 1.0, valinit=INIT_NOISE_MEAN)
sl_noise_cov = Slider(ax_noise_cov, 'Noise Covariance', 0.0, 1.0, valinit=INIT_NOISE_COV)
sl_cutoff = Slider(ax_cutoff, 'Cutoff Frequency', 0.1, 30.0, valinit=INIT_CUTOFF)

ax_check = plt.axes([0.75, 0.30, 0.15, 0.08], frame_on=True)
check = CheckButtons(ax_check, ['Show Noise'], [True])

ax_reset = plt.axes([0.75, 0.22, 0.15, 0.05])
btn_reset = Button(ax_reset, 'Reset', color='lightblue', hovercolor='0.975')

instruct_text = (
    "ІНСТРУКЦІЯ:\n"
    "- Слайдери змінюють параметри\n"
    "- Якщо червона лінія плоска,\n"
    "  збільште Cutoff Frequency\n"
    "- Шум не генерується наново"
)
fig.text(0.75, 0.05, instruct_text, fontsize=9, verticalalignment='bottom', 
         bbox=dict(boxstyle='square', facecolor='white', edgecolor='black'))

def update(val):
    c_y = get_clean_harmonic(sl_amp.val, sl_freq.val, sl_phase.val)
    n_y = get_current_noise(sl_noise_mean.val, sl_noise_cov.val)
    line_clean.set_ydata(c_y)
    line_noisy.set_ydata(c_y + n_y)
    line_filtered.set_ydata(apply_filter(c_y + n_y, sl_cutoff.val))
    fig.canvas.draw_idle()

sl_amp.on_changed(update)
sl_freq.on_changed(update)
sl_phase.on_changed(update)
sl_noise_mean.on_changed(update)
sl_noise_cov.on_changed(update)
sl_cutoff.on_changed(update)

def toggle_noise(label):
    line_noisy.set_visible(check.get_status()[0])
    fig.canvas.draw_idle()

check.on_clicked(toggle_noise)

def reset_all(event):
    sl_amp.reset()
    sl_freq.reset()
    sl_phase.reset()
    sl_noise_mean.reset()
    sl_noise_cov.reset()
    sl_cutoff.reset()
    if not check.get_status()[0]:
        check.set_active(0)

btn_reset.on_clicked(reset_all)

plt.show()