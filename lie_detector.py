import time

def run_lie_detector():
    print("====================================")
    print("🔴 SYSTEM ONLINE: MAX-STAGE LIE DETECTOR (10 PHASES)")
    print("====================================")
    print("Answer all questions truthfully. Speed and words are being monitored.\n")
    
    # 1. A comprehensive list of 10 interrogation questions
    questions = [
        "Question 1: State your full name for the record.",
        "Question 2: Where were you last night between 8 PM and 10 PM?",
        "Question 3: Did you open or look inside the restricted files?",
        "Question 4: Do you know the person responsible for the missing items?",
        "Question 5: Have you ever used company assets for personal gain?",
        "Question 6: Are you hiding any information relevant to this case?",
        "Question 7: Did you receive any unauthorized payments recently?",
        "Question 8: Was anyone else with you during the incident?",
        "Question 9: Have you answered every question honestly so far?",
        "Question 10: Are you completely lying to me right now?"
    ]
    
    defensive_words = ["honestly", "swear", "trust me", "actually", "to be fair", "no way", "i promise"]
    suspicion_score = 0  # Maximum possible score is now 20 (2 points possible per question)

    # 2. The loop that steps through all 10 questions automatically
    for question in questions:
        print(f"\n👉 {question}")
        
        start_time = time.time()
        user_answer = input("Your Answer: ")
        end_time = time.time()
        
        time_taken = end_time - start_time
        print(f"⏱️ Response Time: {time_taken:.2f} seconds")
        
        # Check for hesitation (taking longer than 4 seconds)
        if time_taken > 4.0:
            print("⚠️ Status: Hesitation detected (+1 Suspicion)")
            suspicion_score += 1
            
        # Check for defensive language patterns
        found_defensive_word = False
        for word in defensive_words:
            if word in user_answer.lower():
                found_defensive_word = True
                break
                
        if found_defensive_word:
            print("⚠️ Status: Defensive language detected (+1 Suspicion)")
            suspicion_score += 1
            
        # Green status if they answer quickly and cleanly
        if time_taken <= 4.0 and not found_defensive_word:
            print("🔹 Status: Normal response pattern.")

    # 3. Final comprehensive verdict
    print("\n====================================")
    print("📊 FINAL 10-STAGE POLYGRAPH ANALYSIS COMPLETE")
    print("====================================")
    print(f"Total Suspicion Score: {suspicion_score} / 20")
    
    if suspicion_score >= 10:
        print("❌ VERDICT: TOTAL DECEPTION DETECTED. Subject failed the polygraph protocol.")
    elif suspicion_score >= 4:
        print("🟡 VERDICT: INCONCLUSIVE SIGNALS. Highly erratic behavioral anomalies.")
    else:
        print("✅ VERDICT: TRUTH CONFIRMED. Subject cleared of suspicion.")
    print("====================================\n")

run_lie_detector()

