import time

def run_lie_detector():
    print("====================================")
    print("🔴 SYSTEM ONLINE: BEHAVIORAL LIE DETECTOR")
    print("====================================")
    print("Instructions: Answer the following question truthfully.")
    print("Press ENTER right after typing your answer.\n")
    
    # 1. Define the question and defensive "lying" words
    question = "Where were you last night between 8 PM and 10 PM?"
    defensive_words = ["honestly", "swear", "trust me", "actually", "to be fair"]
    
    print(f"QUESTION: {question}")
    
    # 2. Start the secret timer
    start_time = time.time()
    
    # 3. Get the user's answer
    user_answer = input("Your Answer: ")
    
    # 4. Stop the secret timer
    end_time = time.time()
    
    # 5. Calculate how many seconds they took to reply
    time_taken = end_time - start_time
    
    # 6. Analyze the text for guilty words
    found_defensive_word = False
    for word in defensive_words:
        if word in user_answer.lower():
            found_defensive_word = True
            break # Stop looking if we find one
            
    # 7. Print the behavioral analysis results
    print("\n====================================")
    print("📊 ANALYZING BIOMETRIC RESPONSES...")
    print("====================================")
    print(f"⏱️ Response Time: {time_taken:.2f} seconds")
    
    # 8. Make the final judgment
    if time_taken > 4.0:
        print("❌ RESULT: Lying detected! (Significant hesitation before answering)")
    elif found_defensive_word:
        print("❌ RESULT: Lying detected! (Used defensive language like 'honestly' or 'swear')")
    else:
        print("✅ RESULT: Truth detected. (Confident and direct response)")
    print("====================================\n")

# Run the program
run_lie_detector()
