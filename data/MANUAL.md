# Expander: user manual

Draft of 17 Dec 2026, written from the `cargador-20261215` firmware (board v0.2 / v0.3). On-screen texts are in English, as they appear on the OLED.

The Expander connects by USB to the M-VAVE FM-1 and:

- installs firmwares on it from a microSD card or from its own internal memory, without a computer;
- loads and backs up songs;
- distributes clock and MIDI between the FM-1 and the rest of the setup (3 MIDI OUT, MIDI IN, sync jacks).

## 1. The encoder: direction first

When you receive the Expander, turn the encoder once and check that the cursor moves the way you expect. Encoders are wired in two ways, and the same unit can turn the opposite way to another.

To reverse the direction:

1. Turn the encoder until the cursor reaches the **last row of the main menu**, which reads `Encoder: CW = down` or `Encoder: CCW = down`. (If the encoder turns backwards, the last row is reached by turning the other way.)
2. Press once. The text changes and the direction is reversed. The board stores the setting and keeps it after power-off.

`CW = down` means that turning clockwise moves the cursor down the list. `CCW = down` means that turning counterclockwise does.

### Turn, press and long press

| Gesture | What it does |
|---|---|
| **Turn** | Moves through a list, or changes a value while it is being edited |
| **Press** (click) | Enters an item, accepts, or starts and finishes editing a value |
| **Long press** (hold about 0.6 s) | Goes back one level. In the main menu it plays or stops the internal tempo. While a value is being edited, it finishes the edit |

The top bar of every screen shows the title on the left and, on the right, the clock source and the tempo: `FM` (FM-1), `IN` (CLK IN), `INT` (internal), `MI` (MIDI IN), followed by the BPM. The LED blinks on every quarter note.

Confirmation screens (`Install …?`, `Load …?`, `Delete …?`) show two buttons, `YES` and `NO`, and start on `NO`. Turn to choose, press to accept, long press to cancel. Message screens close with a press.

## 2. Power-up

At power-up the Expander shows `READY` for 3 seconds, with the number of firmwares it read (`5/5 FW OK`) and the build date of the loader. If any of them cannot be read, it shows `CHECK`. Then the main menu opens.

## 3. Connections

| Connector | What it is for |
|---|---|
| USB-C **FM-1** (J1) | Connects to the FM-1. The Expander acts as host and powers it. It is also where a computer is connected to update the Expander firmware (see section 7) |
| USB-C **PWR** (J3) | Power only (5 V). It carries no data |
| microSD | Holds the firmwares (`/fw`), the songs (`/songs`), the backups (`/dl`) and the log (`/expander.log`). It is optional: without a card the Expander uses its internal memory |
| MIDI OUT 1, 2, 3 | Three 3.5 mm TRS MIDI outputs. They resend everything the FM-1 sends over USB (notes, CC, pitch bend, program change and real-time messages, without SysEx) plus the clock, start and stop. Each output can be set to wiring type A or B and filtered by channel (menu `MIDI out`) |
| MIDI IN | 3.5 mm TRS MIDI input. Notes, CC, pitch bend and program change that arrive here are sent to the FM-1 over USB (SysEx is not forwarded), so a keyboard or sequencer with DIN output can play the FM-1. Its MIDI clock can also be used as the clock source (`Source: MIDI IN`), and the Test screen shows the messages that arrive |
| CLK IN | Analog sync input (pulses). It can be used as the clock source (`Source: CLK IN`), with the pulses per quarter note set in `In PPQN` |
| SYNC OUT | Analog sync output (pulses) for modular and pocket devices. Its pulse rate is chosen in `Sync` |
| CTRL IN | Input for an expression pedal or a footswitch. Today it is only read on the Test screen and does not control anything yet |

The role of the USB-C FM-1 port is chosen automatically: with the FM-1 plugged in the Expander is a host; with a computer it is a device. If what is plugged in changes, the Expander restarts.

## 4. Main menu

The main menu has nine rows: `Songs`, `Firmware`, `Clock / Sync`, `MIDI out`, `FM-1 info`, `Style`, `Test`, `Recovery` and the encoder direction row described in section 1. Press to enter a row; long press to come back. A long press in the main menu plays or stops the internal tempo.

### Songs

Lists the songs saved for the firmware the FM-1 is running at that moment. The title shows that firmware (`SLOOP`, `JIANT`…), or `SONGS` / `SONGS SD`.

- **Load a song**: turn to a song, press, and confirm `Load <name>?`. Then press PLAY on the FM-1. If it says "stop the song first", stop playback on the FM-1 and repeat.
- **Back up the current song**: the row `+ back up current` saves the FM-1's current song. The name is five letters of the firmware and two digits: `jiant01`, `jiant02`, `feluc01`, `sloop01`… If the firmware is not recognized, the name starts with `backup`.
- **Delete a song**: hold a song (long press). It asks `Delete <name>?`, starting on `NO`. Accepting deletes the song from the SD card, or from internal memory if there is no card. There is no trash.
- **Back**: the row `< back` returns to the main menu. A long press also goes back.

Song backup works with SLOOP and its variants (Snoop37, Quest, KARMA, ORBIT, sloopDX, Clipper) and with the Felucca family (Felucca, Skiff, Jiant, FMini-1). With other firmwares there is no song backup, and `Recovery > Full backup` remains. In the Felucca family the settings (which include the panel calibration of each unit), the samples and the empty objects are not backed up. If a song was backed up with a firmware of another protocol, loading it says "song of another fw".

### Firmware

Lists the firmwares available on the SD card (`/fw`) or, without a card, in internal memory. The title reads `FW SD` or `FIRMWARE`. The installed firmware is marked.

To install one: turn to it, press, confirm `Install …?` and wait. It takes between 40 seconds and 1 minute. Do not unplug in the meantime. When it finishes it shows the name, the seconds and the identity reported by the FM-1.

Error messages:

| Message | Meaning |
|---|---|
| `No FM-1` / `plug it into USB` | There is no FM-1 on the USB port |
| `package missing` | The package is missing from the SD card |
| `needs official fw first` | That firmware installs only over the official M-VAVE one (SHRUB case). Go back to the official firmware first |
| `finish other update 1st` | The FM-1 was left half-way through another installation: finish it first |
| `wrong model` | The package is for another device (FM-1 / SMK-37) |
| `check failed` | The installed firmware rejected the package; nothing was written |
| `write failed (retry)` | The write failed: repeat without powering off |
| `no return: power cycle` | It finished but the FM-1 did not come back: switch it off and on |

#### Going back to the official firmware

Internal memory includes the official M-VAVE firmware (V15) under the name `FM-1 official V15`. It leaves the FM-1 as it came from the factory before installing another firmware, and it is needed for firmwares that install only over the official one. It is installed like any other.

The firmware that is running decides whether it accepts V15:

- Felucca and AMB-1 accept it from any version. If another firmware rejects V15 (`check failed`), install Felucca or AMB-1 first and the official one from there.
- SLOOP, Jiant and Skiff accept V15 if the unit came with V15 before they were installed. A unit that came with V16 rejects it.

**Factory sounds.** The FM-1 keeps its factory voices in a memory area that installing a firmware does not rewrite. If another firmware wrote over that area, V15 can show preset names with strange characters or sound wrong. To put the voices back, connect the FM-1 to a computer by USB, open M-VAVE's [FM1 Workbench](https://open.m-vave.com/fm1-workbench) in Chrome or Edge, go to the device update tab, connect, open the recovery options and choose `Restore original V15`. It installs V15 and restores the 128 factory voices, replacing the four voice banks. Leave `Force flash` unchecked.

V16 is not included. If the unit arrived with V16 and you want to return to it, download it from M-VAVE and put it on the SD card.

### Clock / Sync

Five rows. Press a row to start editing it, turn to change the value, press again to finish (a long press also finishes).

| Row | Values |
|---|---|
| `Source` | `FM-1` (the FM-1 leads) · `CLK IN` (pulses on the jack) · `INTERNAL` (the Expander's own tempo) · `MIDI IN` |
| `Tempo` | 30 to 300 BPM. Used only with the `INTERNAL` source |
| `In PPQN` | Pulses per quarter note that arrive at CLK IN: 1, 2, 4 or 24 |
| `Sync` | Pulse profile of the SYNC OUT output: `Pocket Op` (2 per quarter note) · `Volca` (2) · `Euro 1/16` (4) · `Euro 1/4` (1) · `24 PPQN` |
| `Play internal` / `Stop internal` | Starts or stops the internal tempo with one press. With another source it reads `(play: source INT)` and does nothing |

Clock, start and stop always leave through the three MIDI OUT and through SYNC OUT, regardless of the channel filter.

### MIDI out

Six rows, two for each of the three outputs:

- `Out n  Type A / B`: wiring of the TRS jack. One press changes it immediately. If a device receives nothing, try the other type.
- `Out n  Ch`: the channel that output lets through. `All` lets everything through. Press to edit, turn to choose (the order is All, 1 to 4, 10, 5 to 9, 11 to 16), press to save. Changing the channel silences whatever was sounding.

Both settings are stored and kept after power-off.

### FM-1 info

Shows the version and build date of the loader (`Expander v1.0 …`) and how many firmwares it sees (`FW list 5 (internal)` or `(SD)`). Below, it shows which firmware the connected FM-1 has and its identity, or `No FM-1` if nothing answers. Press to go back.

### Style

Four display styles: Condensed (default), Reader, Terminal, Big. Turn to preview each one live, press to save it, long press to cancel and keep the previous one.

### Test

Diagnostic screen. It shows:

- the last MIDI IN message and the count (`MIDI IN`), and the MIDI clock with its BPM (`MIDI CLK`);
- the pulses arriving at CLK IN with their period in milliseconds (`CLK IN`);
- the CTRL IN reading in millivolts (`ON` when it is below 1000 mV) and the SD card state (`OK`, `?`, `no`).

The bottom row selects an output: turn to choose `Out 1`, `Out 2`, `Out 3` or `all outs`, and press to send a test note through it (on the channel set for that output, or 1). Long press to leave.

### Recovery

Works with the FM-1 in download mode (the chip's rescue mode). It was tested with an FM-1 with m-bootloader 2.4 and memory chip `856014`: Chip info, Full backup (about 30 s), Restore without differences and Restore with differences.

| Row | What it does | Writes to the FM-1? |
|---|---|---|
| `Chip info` | Asks `Reboot FM-1 to read?`, then shows the memory chip, the chip key, the unit ID, the loader and the firmware | No |
| `Full backup` | Asks `Back up whole flash?` and copies the whole flash of the FM-1 (1 MB) to `/dl/bkNN.bin` on the SD card | No |
| `Restore backup` | Lists the backups in `/dl`; pressing one asks `WRITE <name> to FM-1?` and writes it. Before that it makes an automatic backup of what was there | **Yes** |
| `Restart FM-1` | Takes the FM-1 out of download mode, without asking | No |

If `fw ignores it: use keys` appears, the installed firmware does not accept the request: enter download mode by hand (with Felucca or SLOOP, hold OCT− and OCT+ for 5 seconds) and repeat.

An FM-1 without firmware, with m-bootloader 2.4, appears as `ota-FM-1_900`. A firmware is installed from the Firmware menu, without going through download mode.

## 5. The SD card

```
/fw/              firmwares: loose .fwsc files, or one folder per firmware (image.bin, product.txt, label.txt)
/songs/<name>/    songs and song backups
/dl/              full flash backups (Recovery)
/expander.log     log
```

### Preparing the card from the web page

The web loader (see section 7) has a section **Prepare the microSD card**. Format the card as FAT32 (with MBR) and plug it **directly into your computer**, not into the Expander. In Chrome, Edge or Opera, pick the firmwares and press **Write to card…**: the page creates the folder structure the Expander uses (`fw` with the chosen `.fwsc` files, plus empty `songs` and `dl`) and copies `LICENSES.md`. In other browsers, **Download ZIP** gives the same content to copy by hand.

### Putting firmwares on the card by hand

1. Format the microSD as FAT32 (with MBR).
2. Create a folder named `fw` in the root.
3. Download the firmwares in `.fwsc` format from each author's page or from the Firmware Hub (thefirmwarehub.com) and copy them into `fw`, as downloaded. There is no need to rename or convert them.
4. Put the card in the Expander. If the `fw` folder does not exist, the Expander ignores the card and uses its internal memory.

In the Firmware menu each file appears with its name without the extension (if the browser added " (1)", it is removed). Before installing, the Expander checks the whole file and shows a message if it cannot use it:

| Message | What to do |
|---|---|
| `file damaged: download again` | The file is damaged: download it again |
| `incomplete: download again` | The download was cut off: download it again |
| `not an FM-1 file` | It is not an FM-1 firmware |
| `needs fw in a folder` | That package brings its own installer (for example the M-VAVE official one or SHRUB) and the Expander does not install it from a loose `.fwsc` |

If the card has the `fw` folder, the Expander shows what is on the card and stops showing the firmwares in its internal memory.

### Internal memory

Without a card, the Expander uses its internal memory. It can come with preloaded firmwares (SLOOP, Jiant, Skiff, Felucca and AMB-1, plus the official M-VAVE V15). The card is the way to add others. Building cards with `armar_sd.py` (folders with `image.bin`) still works and is described in `COMPILAR.md`.

Recommended card: a microSD from a known brand, formatted as FAT32 with MBR. With a generic 2 GB microSD, backups failed to write, with the messages `Storage full?` and `Cannot create file`. With another 2 GB card, formatted the same way, Full backup and Restore worked.

## 6. Licenses

The preloaded firmwares are free software: SLOOP, Jiant, Skiff and Felucca under GPL-3.0, AMB-1 under MPL-2.0, and the official M-VAVE V15 under Apache-2.0, which allows redistribution. Each one keeps its own license and credits. [`LICENSES.md`](LICENSES.md) (also in internal memory and on the SD card) gives the license, the exact version and the source code link of every firmware, including those in the SD card catalog. For the official one, the `oficial-v15` folder includes the Apache-2.0 license text and the NOTICE.

FM-1 and M-VAVE are trademarks of their owners. The third-party firmwares are independent and are not endorsed by M-VAVE.

## 7. Updating the Expander firmware

Use the web loader from Chrome, Edge or Opera (Web Serial is not available in Safari or Firefox, and Brave turns it off by default):

1. Connect the Expander to the computer with a USB-C cable on the **FM-1 (J1)** connector.
2. Open the page and press **Connect and install**.
3. Pick the port in the browser window. It appears as "USB JTAG/serial debug unit" or "Espressif".
4. The page restarts the board into download mode by itself, writes the firmware and restarts it. It takes about 10 seconds. Firmwares, songs and backups in internal memory are kept.

If the connection fails, close any other program that uses the port (Arduino IDE, a terminal, another browser tab), unplug and replug the USB-C cable, and try again. As a last resort, hold BOOT, press RESET, release BOOT and try again.

Building the firmware from source and loading it with `esptool` are described in [`COMPILAR.md`](COMPILAR.md).

## 8. Known issues

- With a factory FM-1 (official firmware) the Expander used to say "no FM-1". The fix is in the binary `cargador-20261118-desc1024.bin`, but it still has to be confirmed with the device.
- In Recovery, the Expander does not check whether another loader is already running on the chip (the `FC 0A` probe is skipped because it left the FM-1 chip unresponsive, with m-bootloader 2.4 and with the V16 factory bootloader). If another tool was used before, power the FM-1 off and on and enter download mode again.
- The Clave connected to SYNC OUT keeps playing after stop on the FM-1 (pending, noted in the Clave project).
