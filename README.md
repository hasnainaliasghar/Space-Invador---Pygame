<div align="center">

<!-- Animated Title -->
<img src="https://readme-typing-svg.demolab.com?font=Press+Start+2P&size=18&pause=1000&color=A855F7&center=true&vCenter=true&width=620&lines=GALAXY+INVADERS;Destroy+The+Alien+Fleet!;How+Long+Can+You+Survive%3F" alt="Typing SVG" />

<br/>
<br/>

<!-- Badges -->
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-00B140?style=for-the-badge&logo=python&logoColor=white)](https://www.pygame.org/)
[![PyInstaller](https://img.shields.io/badge/PyInstaller-Bundled-orange?style=for-the-badge&logo=python&logoColor=white)](https://pyinstaller.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Mac%20%7C%20Linux-lightgrey?style=for-the-badge)]()
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Playable-brightgreen?style=for-the-badge)]()

<br/>

```
👾  👾  👾  👾  👾
  👾  👾  👾  👾  👾
👾  👾  👾  👾  👾

        🚀
     ════════
  [ ❤  ❤  ❤ ]
```

> *5 rows of alien invaders. One spaceship. Survive or be destroyed.*

</div>

---

## 🎬 Demo

<div align="center">

  <img src="demo.png" alt="Galaxy Invaders Gameplay Screenshot" width="400"/>

  <br/>
  <br/>

  > 🚀 *5×5 alien fleet, starfield background, randomized alien skins & your spaceship ready to fight!*

</div>

---

## 🪐 About The Game

**Galaxy Invaders** is a classic arcade-style space shooter built with **Python & Pygame**. A fleet of 25 randomized aliens marches across the screen, firing bullets at your ship. Shoot them all down to win — but watch your health bar. Take too many hits and it's game over!

---

## ✨ Features

<div align="center">

| Feature | Details |
|:---:|:---|
| 👾 **25 Alien Fleet** | 5×5 grid of randomized alien sprites that march left and right |
| 🚀 **Player Spaceship** | Smooth movement with shoot cooldown (500ms between shots) |
| 💚 **Health Bar** | Visual green/red health bar displayed under your ship |
| 💥 **Explosion Animations** | 3 explosion sizes — small (alien hit), medium (bullet), large (ship destroyed) |
| 🔫 **Alien AI Shooting** | Random alien fires every 1000ms, max 5 alien bullets on screen |
| 🔊 **Sound Effects** | Laser, explosion & destruction audio via `pygame.mixer` |
| ⏳ **Countdown Timer** | "GET READY!" 3-second countdown before each game starts |
| 🔄 **Restart System** | Press `R` to instantly reset and replay after win or game over |
| 📦 **PyInstaller Ready** | Bundled with `.spec` file for standalone `.exe` distribution |

</div>

---

## 🕹️ Controls

<div align="center">

```
  ←   Arrow Key      Move Left
  →   Arrow Key      Move Right
  SPACEBAR           Shoot Laser
  R                  Restart (after Game Over / Win)
  ✕  Window Close    Quit Game
```

</div>

---

## 🛠️ Tech Stack

<div align="center">

```
┌──────────────────────────────────────────────────────┐
│                   Galaxy Invaders                    │
├──────────────────┬───────────────────────────────────┤
│    Language      │         Framework                 │
│    Python 3      │         Pygame 2                  │
├──────────────────┴───────────────────────────────────┤
│                  Pygame Modules Used                 │
│  pygame.sprite  │  pygame.mixer  │  pygame.mask      │
│  pygame.draw    │  pygame.font   │  pygame.time      │
├──────────────────────────────────────────────────────┤
│              Distribution                            │
│              PyInstaller (.spec)                     │
└──────────────────────────────────────────────────────┘
```

</div>

---

## 📁 Project Structure

```
Galaxy-Invaders/
│
├── 📄 main.py                  # Game loop, events, rendering
├── 📄 spaceship.py             # Player ship — movement, shooting, health bar
├── 📄 alien.py                 # Alien sprite — random skin, left/right marching
├── 📄 alien_bullets.py         # Alien projectiles — collision with player
├── 📄 bullet.py                # Player projectiles — collision with aliens
├── 📄 explosion.py             # Animated explosion — 3 sizes, 5-frame sprite
├── 📄 resource_paths.py        # Asset path helper (dev + PyInstaller compatible)
├── 📄 Galaxy_Invaders.spec     # PyInstaller build config
│
└── 📁 assets/
    ├── 🖼️  spaceship.png
    ├── 🖼️  alien_1.png ~ alien_5.png   # 5 randomized alien skins
    ├── 🖼️  bullet.png
    ├── 🖼️  alien_bullet.png
    ├── 🖼️  exp1.png ~ exp5.png         # 5-frame explosion animation
    ├── 🖼️  bg.jpg
    ├── 🖼️  icons8-universe-64.png
    ├── 🔊 laser.wav
    ├── 🔊 explosion.wav
    └── 🔊 explosion2.wav
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/hasnainaliasghar/galaxy-invaders.git
cd galaxy-invaders
```

### 2️⃣ Create & activate a virtual environment

```bash
python -m venv venv

# 🪟 Windows
venv\Scripts\activate

# 🍎 macOS / 🐧 Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install pygame
```

### 4️⃣ Run the game

```bash
python main.py
```

---

## 📦 Build Standalone Executable

This project includes a **PyInstaller `.spec` file** for bundling into a single `.exe`:

```bash
pip install pyinstaller
pyinstaller Galaxy_Invadors.spec
```

The compiled executable will be in the `dist/` folder — no Python install needed to run it!

---

## 🎮 Game Logic Overview

```
Game Start
    │
    ▼
Countdown (3s) ──► "GET READY!"
    │
    ▼
Game Loop
    ├── Player moves ◄──── ← → Arrow Keys
    ├── Player shoots ◄─── SPACEBAR (500ms cooldown)
    ├── Aliens march ◄──── left/right, reverse at ±75px
    ├── Random alien fires every 1000ms (max 5 bullets)
    ├── Collision detection (bullet ↔ alien, alien bullet ↔ ship)
    ├── Health bar updates (ship starts at 100 HP, -20 per hit)
    │
    ├── All aliens dead ──► YOU WON! 🎉
    └── Ship HP = 0     ──► GAME OVER 💀
                                │
                                ▼
                           Press R to Restart
```

---

## 🔮 Future Improvements

- [ ] 🏆 High score system with local save
- [ ] 🌊 Multiple waves with increasing difficulty
- [ ] 🛡️ Destructible shields / bunkers
- [ ] 🎨 Main menu & settings screen
- [ ] 🛸 Mystery UFO bonus enemy
- [ ] 🌙 Parallax scrolling starfield background
- [ ] 🕹️ Gamepad / joystick support

---

<div align="center">

## 🤝 Contributing

Got ideas or found a bug? Contributions are welcome!<br/>
Open an [issue](https://github.com/hasnainaliasghar/galaxy-invaders/issues) or submit a pull request.

<br/>

⭐ **Enjoyed the game? Give the repo a star!** ⭐

<br/>

[![Made with Python](https://img.shields.io/badge/Made%20with-Python%20%26%20Pygame-blue?style=for-the-badge&logo=python&logoColor=white)](https://github.com/hasnainaliasghar)
[![GitHub followers](https://img.shields.io/github/followers/hasnainaliasghar?style=for-the-badge&logo=github&logoColor=white)](https://github.com/hasnainaliasghar)

<br/>

📄 Licensed under the **[MIT License](LICENSE)**

</div>
