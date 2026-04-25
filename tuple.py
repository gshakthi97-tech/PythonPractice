# Tuple --- immutable 

trip_summary = ("Ubergo", "Bangalore", "airport", 450.90,"completed")
print(trip_summary)

print(trip_summary[0])

for i in trip_summary:
    print(i)

print(len(trip_summary))

# count and index value

print(trip_summary.count("completed"))

print(trip_summary.index("airport"))