from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

def parse_ltspice_fft(file_path):
    df = pd.read_csv(file_path, sep='\t', encoding='latin1')
    df.columns = df.columns.str.strip()
    df['Freq.'] = pd.to_numeric(df['Freq.'], errors='coerce')
    df = df.dropna(subset=['Freq.'])
    for col in df.columns:
        if col != 'Freq.':
            df[col] = df[col].astype(str).str.extract(r'\(([^d]+)dB')[0].astype(float)
    return df

baseline_df = parse_ltspice_fft(BASE_DIR / 'Baseline_FFT.txt')
modified_df = parse_ltspice_fft(BASE_DIR / 'Modified_FFT.txt')

b_band = baseline_df[(baseline_df['Freq.'] >= 4.5e9) & (baseline_df['Freq.'] <= 5.5e9)]
m_band = modified_df[(modified_df['Freq.'] >= 4.5e9) & (modified_df['Freq.'] <= 5.5e9)]

b_5g = b_band['V(v_tail)'].max()
m_5g = m_band['V(v_tail)'].max()
gain_db = m_5g - b_5g

print(f"Baseline 5 GHz Peak : {b_5g:.2f} dB")
print(f"Modified 5 GHz Peak : {m_5g:.2f} dB")
print(f"LC Tail Filter Gain : {gain_db:+.2f} dB")

plt.figure(figsize=(10, 6), dpi=300)
plt.rcParams['font.family'] = 'serif'

plt.semilogx(
    modified_df['Freq.'], modified_df['V(v_tail)'],
    label=f'Modified (5.2 GHz LC Filter) — Peak: {m_5g:.2f} dB',
    color='blue', linewidth=2.0
)
plt.semilogx(
    baseline_df['Freq.'], baseline_df['V(v_tail)'],
    label=f'Baseline (No Filter) — Peak: {b_5g:.2f} dB',
    color='gray', linestyle='--', linewidth=1.8, zorder=3
)

plt.title(f'VCO Tail-Node FFT: Baseline vs. Modified (Gain: {gain_db:+.2f} dB)', fontsize=13, fontweight='bold')
plt.xlabel('Frequency (Hz)', fontsize=12)
plt.ylabel('Magnitude (dB)', fontsize=12)
plt.xlim(1e9, 10e9)
plt.ylim(-100, 20)
plt.grid(True, which='both', ls=':', alpha=0.6, color='black')
plt.axvline(x=5.2e9, color='red', linestyle=':', alpha=0.8, label='Target Harmonic (5.2 GHz)')
plt.legend(loc='upper right', fontsize=10, framealpha=1)
plt.tight_layout()

out_path = BASE_DIR / 'VCO_FFT_Comparison.png'
plt.savefig(out_path, dpi=300, bbox_inches='tight')
print(f"Saved: {out_path}")