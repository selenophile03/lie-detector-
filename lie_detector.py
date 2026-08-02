import time

def run_lie_detector():
    print("====================================")
    print("🔴 SYSTEM ONLINE: FUN CONSOLE POLYGRAPH")
    print("====================================")
    print("Answer all questions honestly! Speed and phrases are being watched.\n")
    
    # 1. A list of 10 fun and casual questions
    questions = [
        "Question 1: Have you ever eaten the last slice of pizza and blamed someone else?",
        "Question 2: Do you secretly sing your heart out when you are alone in the shower?",
        "Question 3: Have you ever pretended to check your phone just to look busy in public?",
        "Question 4: Did you actually wake up early today, or did you hit snooze five times?",
        "Question 5: Have you ever liked a terrible meme just because your friend posted it?",
        "Question 6: Do you actually know how to cook, or do you just rely on instant noodles?",
        "Question 7: Have you ever stalked a pet's social media page for more than 10 minutes?",
        "Question 8: Did you look up the answers to a quiz while pretending you knew them?",
        "Question 9: Have you answered every single question honestly so far?",
        "Question 10: Are you trying to trick this machine right now?"
    ]
    
    # Funny defensive phrases to look out for
    defensive_words = ["honestly", "swear", "trust me", "i promise", "no way", "never ever", "obviously"]
    suspicion_score = 0  

    # 2. The loop that steps through the fun questions
    for question in questions:
        print(f"\n👉 {question}")
        
        start_time = time.time()
        user_answer = input("Your Answer: ")
        end_time = time.time()
        
        time_taken = end_time - start_time
        print(f"⏱️ Response Time: {time_taken:.2f} seconds")
        
        # Check for hesitation (taking longer than 4.0 seconds)
        if time_taken > 4.0:
            print("⚠️ Status: Hesitation detected! Thinking too hard about a simple question (+1 Suspicion)")
            suspicion_score += 1
            
        # Check for defensive language patterns
        found_defensive_word = False
        for word in defensive_words:
            if word in user_answer.lower():
                found_defensive_word = True
                break
                
        if found_defensive_word:
            print(f"⚠️ Status: Suspicious emphasis! Why use words like '{word}'? (+1 Suspicion)")
            suspicion_score += 1
            
        # Clean answer status
        if time_taken <= 4.0 and not found_defensive_word:
            print("🔹 Status: Confident and direct response.")

    # 3. Final fun verdict
    print("\n====================================")
    print("📊 FUN POLYGRAPH ANALYSIS COMPLETE")
    print("====================================")
    print(f"Total Suspicion Score: {suspicion_score} / 20")
    
    if suspicion_score >= 12:
        print("❌ VERDICT: EXTREMELY SUSPICIOUS. You are definitely hiding something about that pizza.")
    elif suspicion_score >= 5:
        print("🟡 VERDICT: ERRATIC ANSWERS. You are a little sketchy, but we'll let it slide.")
    else:
        print("✅ VERDICT: PURE TRUTH. You are an open book! Total saint status.")
    print("====================================\n")

run_lie_detector()

