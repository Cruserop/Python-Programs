import math

volume_cone = lambda r, h: (1 / 3) * math.pi * (r ** 2) * h

# Example usage
radius = 3
height = 5
print("\nVolume of cone:", volume_cone(radius, height))  # Output: 47.12388980384689
