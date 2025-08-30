# 🏓 Pong Game (Python Turtle)
A simple Pong Game built using Python's `turtle` module. Two players can play locally with keyboard controls. The game includes a scoreboard, win condition, and restart/start functionality.
## 🎮 Features
- Classic Pong gameplay with two paddles and a bouncing ball
- Score tracking for Left and Right players
- First player to reach 10 points wins the match
- SPACE → Start the game
- R → Restart the game after someone wins
- Paddle and ball collision detection
- Walls bounce the ball back
- Clean scoreboard UI
## 🕹️ Controls
### Left Paddle (Player 1)
- W → Move Up
- S → Move Down
### Right Paddle (Player 2)
- Up Arrow → Move Up
- Down Arrow → Move Down
## 📂 Project Structure
pong-game/
│── paddle.py       # Paddle class
│── ball.py         # Ball class
│── scoreboard.py   # Scoreboard class
│── main.py         # Main game loop
│── README.md       # Project documentation
## 🚀 How to Run
1. Make sure you have Python 3.x installed.
2. Clone this repository or download the files.
3. Run the game using:
   python main.py
4. The game window will open.
## 🏆 Winning Condition
The first player to score 10 points wins. After the game ends, the screen will display the winner and the message: "Press 'R' to Restart".
## 📸 Screenshots
Add screenshots of your game here. Example:
![Start Screen](start.png)
![Gameplay](gameplay.png)
![Winner Screen](restart.png)
## 🛠️ Built With
- Python 3
- Turtle Graphics (`turtle` module)
## ✨ Future Improvements
- Add sound effects for paddle/ball hits
- Add difficulty levels (ball speed increase over time)
- Single-player mode vs AI paddle
## 📜 License
This project is open-source and free to use.
