import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import ConnectionPatch

# Set up beautiful serif typography to match LaTeX documents
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif", "Liberation Serif", "serif"],
    "mathtext.fontset": "dejavuserif",
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10
})

def generate_assets():
    # ---------------------------------------------------------
    # Asset 1: The EOM Electrical Ringing (Underdamped Response)
    # ---------------------------------------------------------
    t = np.linspace(0, 15, 1000)
    V_target = 400
    zeta = 0.12 # Damping ratio
    omega_n = 1.5 # Natural frequency
    omega_d = omega_n * np.sqrt(1 - zeta**2)

    # Second-order step response formula
    V_t = V_target * (1 - np.exp(-zeta * omega_n * t) * (
        np.cos(omega_d * t) + (zeta / np.sqrt(1 - zeta**2)) * np.sin(omega_d * t)
    ))

    # Calculate peak metrics
    peak_time = np.pi / omega_d
    peak_voltage = V_t[np.argmax(V_t)]

    # 1. Save Individual Asset 1
    fig1, ax1 = plt.subplots(figsize=(6, 3.5))
    ax1.plot(t, V_t, color='#d35400', linewidth=2.5, label='Actual V(t)')
    ax1.axhline(V_target, color='#2c3e50', linestyle='--', linewidth=1.5, label='Ideal Step')
    ax1.annotate('Transient Overshoot', xy=(peak_time, peak_voltage), 
                 xytext=(peak_time + 2.0, peak_voltage + 20),
                 arrowprops=dict(facecolor='black', edgecolor='none', shrink=0.08, width=0.8, headwidth=5, headlength=5))
    ax1.set_xlabel('Time (ns)')
    ax1.set_ylabel('EOM Driver Voltage (V)')
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)
    plt.tight_layout()
    fig1.savefig('eom_ringing_asset.svg', format='svg', transparent=True)
    plt.close(fig1)

    # ---------------------------------------------------------
    # Asset 2: SNSPD Lattice and Beam Walk-Off
    # ---------------------------------------------------------
    fig2, ax2 = plt.subplots(figsize=(5, 5))
    num_wires = 15
    wire_spacing = 1.0
    for i in range(num_wires):
        x = i * wire_spacing
        ax2.plot([x, x], [0, 20], color='#7f8c8d', linewidth=3)

    center_x = (num_wires * wire_spacing) / 2 - 0.5
    center_y = 10
    beam_radius = 4.0

    # Ideal Centered Beam
    centered_beam = patches.Circle((center_x, center_y), beam_radius,
                                   edgecolor='#2980b9', facecolor='#3498db', alpha=0.4, linewidth=2, label='Ideal Beam')
    ax2.add_patch(centered_beam)

    # Shifted Walk-off Beam
    shift_distance = 5.5
    shifted_beam = patches.Circle((center_x + shift_distance, center_y), beam_radius,
                                  edgecolor='#c0392b', facecolor='#e74c3c', alpha=0.4, linestyle='--', linewidth=2, label='Shifted Beam')
    ax2.add_patch(shifted_beam)

    # Translation Arrow
    ax2.annotate('', xy=(center_x + shift_distance, center_y), xytext=(center_x, center_y),
                 arrowprops=dict(facecolor='#2c3e50', edgecolor='none', shrink=0.05, width=1.5, headwidth=6))

    ax2.set_xlim(-2, num_wires * wire_spacing + 2)
    ax2.set_ylim(-2, 22)
    ax2.axis('off')
    plt.tight_layout()
    fig2.savefig('snspd_walkoff_asset.svg', format='svg', transparent=True)
    plt.close(fig2)

    # ---------------------------------------------------------
    # Combined Layout (Panel A & Panel B) with Connecting Logic
    # ---------------------------------------------------------
    # Create side-by-side subplot (wspace=0.3 to ensure plenty of separation)
    fig, (c_ax1, c_ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8), gridspec_kw={'width_ratios': [1.2, 1.0]})
    fig.subplots_adjust(wspace=0.25)

    # Panel A: Time Domain
    c_ax1.plot(t, V_t, color='#d35400', linewidth=2.5, label='Actual $V(t)$')
    c_ax1.axhline(V_target, color='#2c3e50', linestyle='--', linewidth=1.5, label='Ideal Step ($400$ V)')
    
    # Text overshoot annotation - adjusted upward since peak is fully visible now
    c_ax1.annotate('Transient Overshoot\n($V_{\\max} \\approx 673$ V)', xy=(peak_time, peak_voltage), 
                   xytext=(peak_time + 1.8, peak_voltage + 25),
                   arrowprops=dict(facecolor='black', edgecolor='none', shrink=0.08, width=0.8, headwidth=5, headlength=5))
    
    c_ax1.set_xlabel('Time $t$ (ns)')
    c_ax1.set_ylabel('EOM Driver Voltage $V(t)$ (V)')
    c_ax1.set_xlim(0, 15)
    c_ax1.set_ylim(0, 780) # Expanded y-limit from 550 to 780 to show the full peak and annotation!
    c_ax1.spines['top'].set_visible(False)
    c_ax1.spines['right'].set_visible(False)
    c_ax1.grid(True, linestyle=':', alpha=0.5)
    c_ax1.set_title('(a) Time Domain: EOM Ringing', loc='left', pad=12, fontweight='bold')
    c_ax1.legend(loc='lower right')

    # Panel B: Spatial Domain
    for i in range(num_wires):
        x = i * wire_spacing
        c_ax2.plot([x, x], [0, 20], color='#7f8c8d', linewidth=2.5)

    # Re-create patches for combined axes
    centered_beam_c = patches.Circle((center_x, center_y), beam_radius,
                                     edgecolor='#2980b9', facecolor='#3498db', alpha=0.4, linewidth=2)
    c_ax2.add_patch(centered_beam_c)

    shifted_beam_c = patches.Circle((center_x + shift_distance, center_y), beam_radius,
                                    edgecolor='#c0392b', facecolor='#e74c3c', alpha=0.4, linestyle='--', linewidth=2)
    c_ax2.add_patch(shifted_beam_c)

    # Translation Arrow
    c_ax2.annotate('', xy=(center_x + shift_distance, center_y), xytext=(center_x, center_y),
                 arrowprops=dict(facecolor='#2c3e50', edgecolor='none', shrink=0.05, width=1.5, headwidth=6))

    # Add text labels to modes
    c_ax2.text(center_x, center_y - 5.5, 'Ideal Centered\nMode ($\eta_{\\mathrm{base}}$)', ha='center', va='top', color='#1f77b4', fontweight='bold')
    c_ax2.text(center_x + shift_distance, center_y + 5.5, 'Transient Shifted\nMode ($\eta_{\\mathrm{base}} + \eta_{\\mathrm{var}}$)', ha='center', va='bottom', color='#d62728', fontweight='bold')
    c_ax2.text(center_x + shift_distance/2, center_y - 1.2, 'Walk-off\n($5.5\\,\\mu\\mathrm{m}$)', ha='center', va='top', color='#2c3e50', fontsize=9)

    c_ax2.set_xlim(-3, num_wires * wire_spacing + 3)
    c_ax2.set_ylim(-3, 23)
    c_ax2.axis('off')
    c_ax2.set_title('(b) Spatial Domain: Beam Walk-Off', loc='left', pad=12, fontweight='bold')

    # ---------------------------------------------------------
    # Connecting Logic: Voltage Anomaly Equals Spatial Shift
    # ---------------------------------------------------------
    # Link the peak of overshoot in ax1 to the center of the shifted beam in ax2
    # Setting clip_on=False is critical to make it render across subplots!
    con = ConnectionPatch(
        xyA=(peak_time, peak_voltage), 
        xyB=(center_x + shift_distance, center_y), 
        coordsA="data", coordsB="data",
        axesA=c_ax1, axesB=c_ax2, 
        color="#8e44ad", linestyle=":", linewidth=2,
        arrowstyle="-|>", mutation_scale=15,
        clip_on=False
    )
    fig.add_artist(con)

    # Label the connection cleanly in the middle gap
    fig.text(0.53, 0.85, 'Voltage Ringing drives\nTransient Beam Walk-Off', 
             ha='center', va='center', color='#8e44ad', fontsize=10, 
             fontweight='bold', bbox=dict(facecolor='white', edgecolor='#8e44ad', boxstyle='round,pad=0.3', alpha=0.95))

    # Save outputs
    fig.savefig('schematic_combined.svg', format='svg', transparent=True)
    fig.savefig('schematic_combined.pdf', format='pdf', transparent=True, dpi=300)
    plt.close(fig)
    print("Assets updated successfully with high-resolution coordinates and clip fixes.")

if __name__ == '__main__':
    generate_assets()
