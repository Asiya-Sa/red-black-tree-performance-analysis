import matplotlib.pyplot as plt
import os

# Create output folder
desktop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
output_folder = os.path.join(desktop, 'RBT_Graphs')
os.makedirs(output_folder, exist_ok=True)

# ============================================================================
# GRAPH 1: SMALL INPUT (opens first)
# ============================================================================
print("Opening Small Input Graph...")

# Small input data (µs)
small_inputs = [5, 10, 20, 50, 100, 200, 500]
small_exp = [0.900, 0.670, 1.005, 1.475, 0.730, 0.800, 1.070]  # µs
small_theo = [0.900, 1.288, 1.675, 2.188, 2.575, 2.963, 3.475]  # µs

plt.figure(figsize=(10, 6))

plt.plot(small_inputs, small_exp, 'o-', color='#3498db', linewidth=3, markersize=12,
         label='Experimental', alpha=0.8)
plt.plot(small_inputs, small_theo, 'o-', color='#e67e22', linewidth=3, markersize=12,
         label='Theoretical', alpha=0.8)

plt.xlabel('Input Size', fontsize=12, fontweight='semibold')
plt.ylabel('Time (µs)', fontsize=12, fontweight='semibold')
plt.yticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5])

plt.title('Experimental vs Theoretical Performance\nRed-Black Tree (Small Input: 5-500)', 
          fontsize=14, fontweight='semibold')
plt.legend(fontsize=11, loc='upper left')
plt.grid(False)
plt.xticks(small_inputs)

# Style 2
plt.gca().set_facecolor('#f8f9fa')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.tight_layout()

small_output = os.path.join(output_folder, 'rbt_small_input.png')
plt.savefig(small_output, dpi=300, bbox_inches='tight')

print(f"✅ Small input graph displayed. Close this window to continue...")
plt.show()  # First graph opens - close it to continue

# ============================================================================
# GRAPH 2: LARGE INPUT (opens after first closes)
# ============================================================================
print("\nOpening Large Input Graph...")

# Large input data (µs)
large_inputs = [1000, 2500, 3000, 5000, 7500, 10000, 11127]
large_exp = [1.275, 1.200, 1.535, 1.640, 1.345, 1.485, 1.805]  # µs
large_theo = [1.235, 1.399, 1.431, 1.523, 1.595, 1.647, 1.666]  # µs

plt.figure(figsize=(10, 6))

plt.plot(large_inputs, large_exp, 'o-', color='#3498db', linewidth=3, markersize=12,
         label='Experimental', alpha=0.8)
plt.plot(large_inputs, large_theo, 'o-', color='#e67e22', linewidth=3, markersize=12,
         label='Theoretical', alpha=0.8)

plt.xlabel('Input Size', fontsize=12, fontweight='semibold')
plt.ylabel('Time (µs)', fontsize=12, fontweight='semibold')
plt.yticks([1.2, 1.4, 1.6, 1.8, 2.0])

plt.title('Experimental vs Theoretical Performance\nRed-Black Tree (Large Input: 1K-11K)', 
          fontsize=14, fontweight='semibold')
plt.legend(fontsize=11, loc='upper left')
plt.grid(False)

# Clean x-axis with commas
plt.xticks(large_inputs, [f'{size:,}' for size in large_inputs], rotation=45)

# Style 2
plt.gca().set_facecolor('#f8f9fa')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)

plt.tight_layout()

large_output = os.path.join(output_folder, 'rbt_large_input.png')
plt.savefig(large_output, dpi=300, bbox_inches='tight')

print(f"✅ Large input graph displayed. Close this window to finish.")
plt.show()  # Second graph opens - close it to finish

print(f"\n🎯 Both graphs saved to folder: {output_folder}")
print("   - rbt_small_input.png")
print("   - rbt_large_input.png")
