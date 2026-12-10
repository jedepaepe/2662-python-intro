temperatures = [18, 22, 14, 25, 19, 12, 28]
chaudes = [t for t in temperatures if t > 20]

for t in chaudes:
    print("{t}°C est une journée chaude")
print(f"{len(chaudes)} journées de plus de 20°C")
