
import random
from song_data import Songs_dict

def play_game():
    remaining_song = list(Songs_dict.keys())
    random.shuffle(remaining_song)
    score = 0

    print("================================")
    print("🎉 Welcome to the emoji Quiz 🎉")
    print("================================")
    print("Rules: Guess the song by emojis ")
    print("Type 'hint' if you need hint, or 'exit' to quit\n") # Fixed the /n typo here too!

    # This loop goes through songs one by one
    for song_name in remaining_song:
        print(f"Guess the song!")
        print(f"Emojis: {Songs_dict[song_name]['emojis']}")
        print(f"Meaning: {Songs_dict[song_name]['meanings']}")

        # This inner loop keeps asking until they get THIS specific song right, ask for a hint, or exit
        while True:
            user_input = input("Your Guess: ").lower().strip()

            if user_input.lower() == "exit":
                print(f"\nThanks for playing! Your final score: {score}")
                return
        
            if user_input.lower() == "hint":
                # Pulled the actual hint from your dictionary safely
                actual_hint = Songs_dict[song_name].get('hint', 'No hint available!')
                print(f"Hint: {actual_hint}")
                continue

            if user_input.lower() == song_name.lower():
                print("✨ Correct! ✨")
                score += 1
                break # This breaks the WHILE loop and moves the FOR loop to the next song!
            else:
                print("❌ Wrong guess! Try again or type 'hint'")

    # Runs if the player successfully finishes all songs in the list
    print(f"\n🎉 Wow, you finished all the songs! Final score: {score}")

if __name__ == "__main__":
    play_game()








          
    


