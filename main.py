from optimizer import min_thickness
from visuals import heatmap

I0 = float(input("Enter source strength I0: "))
r = float(input("Enter distance r: "))
I_safe = float(input("Enter safe intensity threshold: "))

materials = {
    "lead": 1.2,
    "concrete": 0.15,
    "water": 0.05
}

print("\n--- OpenShield Material Comparison ---")

for material, mu in materials.items():
    x, I = min_thickness(I0, r, mu, I_safe)
    print(f"{material:<8} | thickness = {x:.1f} | final intensity = {I:.2f}")

print("\nShowing heatmap for best material...")

# Find best material
best_material = min(materials, key=lambda m: min_thickness(I0, r, materials[m], I_safe)[0])
best_mu = materials[best_material]
best_x, _ = min_thickness(I0, r, best_mu, I_safe)

heatmap(I0, best_mu, best_x)