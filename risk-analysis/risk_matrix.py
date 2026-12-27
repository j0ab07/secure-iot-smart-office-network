import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- 1. DATA FROM YOUR TABLE (SECTION 2.2) ---
# Format: 'ID': (Likelihood, Severity)
# T1: Device Hijacking (L=4, S=5)
# T2: Unpatched Firmware (L=3, S=3)
# T3: Command Interception (L=3, S=4)
# T4: Physical Access (L=2, S=5)
# T5: Network Eavesdropping (L=4, S=3)
risks = {
    'T1': (4, 5),
    'T2': (3, 3),
    'T3': (3, 4),
    'T4': (2, 5),
    'T5': (4, 3)
}

# --- 2. DEFINE SCORING & THRESHOLDS (SECTION 2.1) ---
# 15–25: Critical (Red)
# 9–14: Medium (Orange/Yellow)
# 1–8: Low (Green)
def get_color(score):
    if score >= 15:
        return '#ff4d4d'  # Red (Critical)
    elif score >= 9:
        return '#ffcc00'  # Orange/Yellow (Medium)
    else:
        return '#66cc66'  # Green (Low)

# --- 3. BUILD MATRIX GRID ---
fig, ax = plt.subplots(figsize=(8, 6))

# Loop through every cell in the 5x5 grid
for i in range(5):        # Likelihood (Y-axis)
    for j in range(5):    # Severity (X-axis)
        
        # Calculate Logic: (Row+1) * (Col+1)
        L = i + 1
        S = j + 1
        score = L * S
        
        # Determine Colour
        color = get_color(score)
        
        # Draw Rectangle
        rect = patches.Rectangle((j, i), 1, 1, linewidth=1, edgecolor='white', facecolor=color)
        ax.add_patch(rect)
        
        # Add Risk Score number in corner
        ax.text(j + 0.9, i + 0.1, str(score), 
                ha='right', va='bottom', fontsize=9, color='black', alpha=0.4)

# --- 4. PLOT SPECIFIC RISKS (T1-T5) ---
for risk_id, (L, S) in risks.items():
    # Convert L/S (1-5) to Plot Coordinates (0-4)
    # X = Severity - 1, Y = Likelihood - 1
    # Add 0.5 to center the dot
    x = S - 1 + 0.5
    y = L - 1 + 0.5
    
    # Plot white dot
    ax.plot(x, y, marker='o', markersize=18, color='white', markeredgecolor='black', markeredgewidth=1.5)
    
    # Add text label 
    ax.text(x, y, risk_id, ha='center', va='center', fontsize=10, fontweight='bold', color='black')

# --- 5. FORMATTING AXES & LABELS ---
ax.set_xlim(0, 5)
ax.set_ylim(0, 5)

# X-Axis Labels (Severity)
ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5])
ax.set_xticklabels(['1\nInsignificant', '2\nMinor', '3\nModerate', '4\nMajor', '5\nCatastrophic'])
ax.set_xlabel('Severity (Impact)', fontsize=11, fontweight='bold')

# Y-Axis Labels (Likelihood)
ax.set_yticks([0.5, 1.5, 2.5, 3.5, 4.5])
ax.set_yticklabels(['1 - Rare', '2 - Unlikely', '3 - Possible', '4 - Likely', '5 - Almost Certain'])
ax.set_ylabel('Likelihood', fontsize=11, fontweight='bold')

plt.title('Risk Assessment Matrix (IoT Smart Office)', fontsize=14, pad=15, fontweight='bold')
plt.figtext(0.5, 0.01, 'Low (1-8) | Medium (9-14) | Critical (15-25)', ha='center', fontsize=10, bbox={"facecolor":"white", "alpha":0.5, "pad":5})

ax.tick_params(axis='both', length=0) 
plt.tight_layout(rect=(0, 0.06, 1, 1))

plt.savefig('risk_matrix.png', dpi=150)
plt.show()
