#Name: Arthi S
#Roll Number: 2602164
#Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28,32,35,29,31,27,30]

highest = temperatures[0]
lowest = temperatures[0]

for temp in temperatures:
  if temp > highest:
   highest = temp
  if temp < lowest:
   lowest = temp

print(f"Highest temperature: {highest}℃")
print(f"Lowest temperature: {lowest}℃")

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]

hot_days_count = 0

for temp in temperatures:
  if temp <= 30:
    continue
  hot_days_count +=1 # hot_days_count = hot_days_count + 1

print(f"Hot Days (>30℃): {hot_days_count}")

print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]

hot_days_count = 0

for day, temp in enumerate(temperatures,1):
  if temp >= 40:
    print(f"Hot Days before alert: {hot_days_count}")
    print(f"Alert! Extreme temperature {temp}℃ detected on Day {day} ")
    break
  if temp > 30:
    hot_days_count += 1
