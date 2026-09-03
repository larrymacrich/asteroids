```markdown
# Asteroids

A recreation of the classic arcade game **Asteroids**, built in Python using the [Pygame](https://www.pygame.org/) library.

## Features

- Player-controlled spaceship with rotation, movement, and shooting mechanics
- Procedurally spawned asteroids with splitting behaviors upon destruction
- Circular collision detection system
- Game loop managing framerate, updates, and rendering

## Prerequisites

- Python 3.10 or higher
- [Pygame](https://pypi.org/project/pygame/) (or `pygame-ce`)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/[your-username]/[your-repo-name].git
   cd [your-repo-name]
```

<img src="https://storage.googleapis.com/qvault-webapp-dynamic-assets/course_assets/YmSwzVB-691x478.gif" width="600" alt="Demo of the CLI tool">   

2. Create and activate a virtual environment (optional but recommended):
    
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
    
3. Install dependencies:
    
    ```bash
    pip install -r requirements.txt
    ```
    
    _(Or `pip install pygame` if you do not have a requirements file)_
    

## How to Play

Run the game from the root directory:

```bash
python3 main.py
```

### Controls

|Key|Action|
|---|---|
|`W` / `Up Arrow`|Move forward|
|`S` / `Down Arrow`|Move backward|
|`A` / `Left Arrow`|Rotate left|
|`D` / `Right Arrow`|Rotate right|
|`Space`|Fire weapon|

## Project Structure

```text
├── constants.py    # Game configuration (screen size, speeds, radii)
├── circleshape.py  # Base class for circular game objects
├── player.py       # Player ship logic and controls
├── asteroid.py     # Asteroid behavior and splitting logic
├── asteroidfield.py# Asteroid spawning mechanics
├── shot.py         # Projectile logic
└── main.py         # Main game loop and entry point
```

## Acknowledgments

Built as part of the [Boot.dev](https://www.boot.dev/) Backend Developer curriculum
