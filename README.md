# HigherOrLowerGame
🔼 Higher-Lower Followers Game
A Python implementation of the classic Higher-Lower game, where the player guesses which celebrity, brand, or entity has more Instagram followers.

This project is part of learning journey with Python and demonstrates working with:
- Randomization
- Dictionaries & lists
- Input validation
- Game loops & replay functionality

🚀 Features
* 🎲 Randomized choices: Two personalities are shown per round.
* ✅ Input validation: Ensures only valid inputs (a/b or y/n) are accepted.
* 📊 Scoring system: Gain +1 point for each correct guess.
* 🔄 Continuous play: Keeps going until the player guesses wrong or runs out of options.
* 🏆 Game completion: Special ending if you correctly guess all comparisons.

🕹️ How to Play:
1. Start the game and choose whether to play.
2. You’ll be shown two personalities (A and B) with their description and country.
3. Guess who has more Instagram followers by typing:
    -  → if you think Personality A has more followers.
    - → if you think Personality B has more followers.
4. The game will continue with new comparisons until you guess wrong or clear the dataset.

📦 Installation & Setup
1. Clone this repository:
    - git clone https://github.com/yourusername/higher-lower-followers-game.git
    - cd higher-lower-followers-game
2. Ensure you have Python 3.x installed.
3. Run the game:
    - python main.py

🎮 Example Gameplay
<pre>
Do you want to play the game? Input 'y' for yes and 'n' for no: y

 __          ___           _       _   _            _    _ _       _                                 _   _                          ___  
 \ \        / / |         ( )     | | | |          | |  | (_)     | |                               | | | |                        |__ \ 
  \ \  /\  / /| |__   ___ |/ ___  | |_| |__   ___  | |__| |_  __ _| |__   ___ _ __    __ _ _ __   __| | | |     _____      _____ _ __ ) |
   \ \/  \/ / | '_ \ / _ \  / __| | __| '_ \ / _ \ |  __  | |/ _` | '_ \ / _ \ '__|  / _` | '_ \ / _` | | |    / _ \ \ /\ / / _ \ '__/ / 
    \  /\  /  | | | | (_) | \__ \ | |_| | | |  __/ | |  | | | (_| | | | |  __/ |    | (_| | | | | (_| | | |___| (_) \ V  V /  __/ | |_|  
     \/  \/   |_| |_|\___/  |___/  \__|_| |_|\___| |_|  |_|_|\__, |_| |_|\___|_|     \__,_|_| |_|\__,_| |______\___/ \_/\_/ \___|_| (_)  
                                                              __/ |                                                                      
                                                             |___/                                                                       

Personality A: Cristiano Ronaldo, Footballer from Portugal  
Personality B: Taylor Swift, Musician from United States  

Who has more followers? a  

Correct! Your current score: 1  
You're correct! Cristiano Ronaldo (215M) has more followers than Taylor Swift (131M).  

------------------------------------------------------------

Personality A: Cristiano Ronaldo, Footballer from Portugal  
Personality B: Ariana Grande, Musician and actress from United States  

Who has more followers? b  

Sorry, that's wrong. Cristiano Ronaldo (215M) has more followers than Ariana Grande (183M).  
Your final score: 1
</pre>

📂 Data Source
The follower data is stored locally in game_data.py as a list of dictionaries, e.g.:
<pre>
data = [
    {
        'name': 'Cristiano Ronaldo',
        'follower_count': 215,
        'description': 'Footballer',
        'country': 'Portugal'
    },
    {
        'name': 'Taylor Swift',
        'follower_count': 131,
        'description': 'Musician',
        'country': 'United States'
    }
    # ...more entries
]
</pre>

🛠️ Built With
* Python 3
* Random module
* Custom dataset (game_data.py)

📌 Future Improvements
* Add more personalities dynamically (via API).
* Add difficulty modes (smaller vs larger follower gaps).
* Save high scores across sessions.