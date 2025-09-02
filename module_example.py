# module_example.py

"""
📦 Tutorial 7: Modules & Imports
This script shows beginners how to organize code into modules and import them.
"""

import math_utils  # Import our custom module
import math        # Import a built-in Python module

# Step 1: Use functions from our module
print("✅ Using math_utils module:")
print("5 + 3 =", math_utils.add(5, 3))
print("4 × 7 =", math_utils.multiply(4, 7))
print("Square of 6 =", math_utils.square(6))

# Step 2: Use functions from built-in module
print("\n✅ Using math module:")
print("Square root of 16 =", math.sqrt(16))
print("Pi constant =", math.pi)
