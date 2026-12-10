temperatures = [18, 22, 14, 25, 19, 12, 28]

count = 0
for t in temperatures:
    if t > 20:
        print("{t}°C est une journée chaude")
        count += 1
print(f"{count} journées de plus de 20°C")
