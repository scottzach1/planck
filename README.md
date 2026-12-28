<h1 align="center">planck</h1>

<p align="center">Keymap and gallery for my Planck rev6, a 48-key ortholinear keyboard</p>

<p align="center">
  <a href="https://github.com/scottzach1/planck/actions/workflows/checks.yml"><img src="https://github.com/scottzach1/planck/actions/workflows/checks.yml/badge.svg" alt="Checks"></a>
  <a href="https://docs.qmk.fm"><img src="https://img.shields.io/badge/firmware-QMK-blue" alt="Firmware: QMK"></a>
  <a href="https://colemakmods.github.io/mod-dh/"><img src="https://img.shields.io/badge/layout-Colemak%20Mod--DH-9c7cc7" alt="Layout: Colemak Mod-DH"></a>
</p>

<p align="center">
  <img src="docs/media/typing.svg" width="720" alt="The keyboard types: colemak mod-dh, m and k swapped. space and backspace under the thumbs. forty-eight keys is plenty">
</p>

My own take on [Colemak Mod-DH](https://colemakmods.github.io/mod-dh/), and my daily layout since June 2019.
Two things are different from the usual Planck layout:

- **M and K are swapped.**
- **Space and backspace sit under the thumbs**, in line with the home keys. Lower and Raise move to the middle two keys.

## Layers

Hold a layer key to use its layer. Faded keys do the same as on the base layer, and blank ones do nothing.

### Lower: numbers and brackets

Hold **lower**. The numbers form a number pad under the right hand.

<img src="docs/media/lower.svg" width="720" alt="Lower layer: brackets on the left, a number pad and arithmetic symbols on the right">

### Raise: moving around

Hold **raise**. The arrow keys are under the right hand, with the same brackets as on Lower.

<img src="docs/media/raise.svg" width="720" alt="Raise layer: brackets on the left; arrows, home, end, page up, page down, insert, delete and caps lock on the right">

### Function: media and F-keys

Hold **func**, or **lower** and **raise** together.

<img src="docs/media/function.svg" width="720" alt="Function layer: escape and media keys on the left, F1 to F12 on the right">

### Debug: looking after the keyboard

Hold **func**, then either middle key.

<img src="docs/media/debug.svg" width="720" alt="Debug layer: flash and log on the top left, wipe on the top right">

- **flash** restarts the keyboard, ready for new firmware.
- **log** turns QMK's debug messages on or off.
- **wipe** resets the settings saved on the keyboard.

## Installing

You need a Planck rev6 and [QMK](https://docs.qmk.fm/newbs_getting_started) set up in `~/qmk_firmware`.

```sh
git clone https://github.com/scottzach1/planck.git ~/qmk_firmware/keyboards/planck/keymaps/scottzach1
qmk flash -kb planck/rev6 -km scottzach1
```

When QMK says it is waiting for the bootloader, press the reset button on the keyboard. Once this keymap is on it, the
**flash** key does the same.

If your Planck came from Drop, use `planck/rev6_drop` instead of `planck/rev6`.

## Changing the keymap

Edit [`keymap.c`](keymap.c), then redraw the pictures above:

```sh
python tools/draw.py
```

They are drawn from the keymap itself, and the checks fail if the two don't match. The checks also build the firmware for
both kinds of rev6.

## Gallery

| | |
| --- | --- |
| [<img src="docs/media/photo-5.webp" alt="White keycaps with Japanese characters and pastel accents, in a lavender case">](img/img_05.jpg) | [<img src="docs/media/photo-4.webp" alt="Blank cream keycaps in a dark case">](img/img_04.jpg) |
| [<img src="docs/media/photo-1.webp" alt="Blank magenta and mint keycaps from above, with a coiled purple cable">](img/img_01.jpg) | [<img src="docs/media/photo-2.webp" alt="The magenta and mint keycaps from an angle">](img/img_02.jpg) |

Click a photo for the full size.

My older 60% board has its own repository: [DZ60](https://github.com/scottzach1/DZ60).

## Author

[Zac Scott](https://github.com/scottzach1) · [zaci.dev](https://zaci.dev)
