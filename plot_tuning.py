import matplotlib.pyplot as plt

# 1. Input your 5 data points here
# X-axis: Capacitance in femtofarads (fF)
capacitance_fF = [60, 70, 80, 90, 100]

# Y-axis: The 5 peak frequencies you read from the LTspice cursor (in GHz)
# REPLACE THESE NUMBERS with your actual cursor readings!
frequency_GHz = [5.09, 5.05, 5.00, 4.90, 4.85] 

# 2. Setup the IEEE-Style Plot
plt.figure(figsize=(8, 5), dpi=300)
plt.rcParams['font.family'] = 'serif'

# 3. Plot the Curve
plt.plot(capacitance_fF, frequency_GHz, marker='s', color='blue', linewidth=2, markersize=8)

# 4. Format the Graph
plt.title('VCO Tuning Curve: Output Frequency vs. Tank Capacitance', fontsize=14, fontweight='bold')
plt.xlabel('Tuning Capacitance (fF)', fontsize=12)
plt.ylabel('Output Frequency (GHz)', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7, color='black')

# 5. Save and Show
plt.tight_layout()
plt.savefig('VCO_Tuning_Curve.png')
plt.show()