import alchemy

print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")

print("Now show that not all functions can be reached"
      "This will raise an exception!")

print(f"Testing create_water: {alchemy.create_water()}\n")  # type: ignore
