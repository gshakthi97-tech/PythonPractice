# with open ("notes.txt", "r") as file:
#     for line in file:
#         print(line.strip())


feedback = input("Enter your feedback: ")

with open("feedback_log.txt", "a") as log:
    log.write(feedback + "\n")

print("Thanks! Your feedback is saved")