print("=== THE DIGITAL MOOD RING ===")
print("Answer the questions with a number from 1 to 5.")
print("(1 = Not at all, 5 = Absolutely!)\n")

# 1. Gather inputs and convert text to integers
score1 = int(input("How energized do you feel right now? "))
score2 = int(input("Are you excited about your projects today? "))
score3 = int(input("Is your mind feeling clear and relaxed? "))

# 2. Calculate the total score using basic math
total_score = score1 + score2 + score3

# 3. Determine the mood output using basic if/elif statements
print("\n--- YOUR MOOD REPORT ---")



if total_score >= 12:
    # Yellow text for happy/energetic mood
    print("\033[93m🟡 SUNSHINE: You are feeling creative, positive, and ready to go!\033[0m")
elif total_score >= 8:
    # Green text for a calm/chill mood
    print("\033[92m🟢 ZEN: You are feeling peaceful, focused, and steady.\033[0m")
else:
    # Blue text for a tired/low-energy mood
    print("\033[94m🔵 RECHARGE: Your energy is low. Time for a break or a warm drink!\033[0m")

print(f"Your final mood score was: {total_score}/15")

Output:

=== THE DIGITAL MOOD RING ===
Answer the questions with a number from 1 to 5.
(1 = Not at all, 5 = Absolutely!)

How energized do you feel right now? 4
Are you excited about your projects today? 5
Is your mind feeling clear and relaxed? 4

--- YOUR MOOD REPORT ---
🟡 SUNSHINE: You are feeling creative, positive, and ready to go!
Your final mood score was: 13/15


