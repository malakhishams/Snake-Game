# 💎 Snake Game

A classic Snake game built with Python and Pygame, where you collect diamonds instead of the usual food!

This was my **first ever OOP project** — built to get hands-on practice with Object-Oriented Programming after teaching myself it from scratch. Every class, method, and object in this project was a learning moment.

## Preview

### Gameplay
![Gameplay](assets/screenshot.png)

### Game Over
![Game Over](assets/gameover.png)

## Gameplay

Guide your snake around the grid and collect glowing pixel diamonds to grow longer and rack up points. Avoid hitting the walls or your own tail — or it's game over!

- **+10 points** per diamond collected
- Hit **Play Again** after a game over to restart instantly

## Installation

**Requirements:** Python 3.x

1. Clone the repository:
   ```bash
   git clone https://github.com/malakhishams/Snake-Game.git
   cd snake-diamond
   ```

2. Install dependencies:
   ```bash
   pip install pygame
   ```

3. Run the game:
   ```bash
   python src/game.py
   ```

## Controls

| Key | Action |
|-----|--------|
| ⬆️ Arrow Up | Move Up |
| ⬇️ Arrow Down | Move Down |
| ⬅️ Arrow Left | Move Left |
| ➡️ Arrow Right | Move Right |

## Project Structure

```
snake-diamond/
│
├── assets/
│   ├── diamond.png        # Diamond collectible sprite
│   ├── screenshot.png     # Gameplay screenshot
│   └── gameover.png       # Game over screen screenshot
│
├── src/
│   └── game.py            # Main game logic
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Built With

- [Python 3](https://www.python.org/)
- [Pygame](https://www.pygame.org/)

## About This Project

This project was built as a self-taught developer looking for a real, hands-on way to practice OOP concepts in Python. Instead of just reading about classes and objects, I built something I could actually play. It covers core OOP ideas like classes, encapsulation, and object interaction — all applied in a fun, visual way.
