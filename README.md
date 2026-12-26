# DIY proposal ring box that plays music when opened (ESP32-C3 and OLED)

Open the lid and a song plays while a message types itself on a small OLED. Close it and the box goes back to deep sleep.

- Watch it: https://youtube.com/shorts/tvsG0y_CV7E
- Full build guide: https://www.oledanimationmaker.com/blog/diy-proposal-ring-box-plays-music-esp32.html
- Free OLED tools: https://www.oledanimationmaker.com

![Proposal ring box circuit diagram](circuit-diagram.png)

## Parts

- ESP32-C3 Super Mini
- MAX98357A I2S amplifier module
- Small speaker, 4 to 8 ohm
- 0.96 inch SSD1306 OLED, 128x64, I2C
- Reed switch and small magnet
- TP4056 USB-C charging board with protection
- 3.7 V LiPo battery, 250 mAh
- Small on/off switch
- Small hinged plastic box

## Wiring

| Part | Pin | Goes to |
|---|---|---|
| LiPo battery | + / - | TP4056 B+ / B- |
| TP4056 | OUT+ | On/off switch, then ESP32 5V and amp VIN |
| TP4056 | OUT- | GND |
| OLED | VCC | 3V3 |
| OLED | SDA | GPIO 8 |
| OLED | SCL | GPIO 9 |
| OLED | GND | GND |
| Reed switch | one leg | GPIO 2 |
| Reed switch | other leg | GND |
| MAX98357A | LRC | GPIO 5 |
| MAX98357A | BCLK | GPIO 6 |
| MAX98357A | DIN | GPIO 7 |
| MAX98357A | SD | GPIO 10 |
| MAX98357A | GND | GND |
| Speaker | two wires | MAX98357A + and - |

## Battery safety

- Most TP4056 boards charge at 1 A, which is too much for a 250 mAh battery. Change the Rprog resistor from 1.2k to 10k (130 mA) or 5k (250 mA).
- Turn the on/off switch off before you plug USB into the ESP32-C3.
- Charge with the switch off and don't leave it alone while charging.

## Upload

1. Arduino IDE > Boards Manager > install "esp32" by Espressif Systems, version 3 or newer.
2. Library Manager > install "Adafruit SSD1306" (say yes to Adafruit GFX too).
3. Open `ProposalBox/ProposalBox.ino`. Keep `song.h` in the same folder.
4. Tools > Board > "ESP32C3 Dev Module".
5. Keep the magnet away from the reed switch, or the board goes to sleep and its USB port disappears. Then click Upload.

## Your own song

`song.h` is a demo: Pachelbel's Canon in D, about 20 seconds, made for this project. To use another song, install Python 3 and [ffmpeg](https://ffmpeg.org) and run:

```
python make_song_h.py mysong.mp3          # first 30 seconds
python make_song_h.py mysong.mp3 45 20    # starts at 0:45, takes 20 seconds
```

Copy the new `song.h` into the `ProposalBox` folder. If the sketch is too big, make the song shorter or choose Tools > Partition Scheme > Huge APP. Please don't upload songs you don't own the rights to.

## Your own message

Edit the `STORY` lines near the top of the sketch. Each screen has three lines of up to 21 characters.

By Ashish, OLED Animator: [Instagram](https://www.instagram.com/oled_animator) and [YouTube](https://www.youtube.com/@oled_animator)
