# Unessay Script

An original monoline signature-style script: tall, narrow, slanted about 19°,
with looped ascenders and descenders and joining lowercase.

- `UnessayScript-Regular.otf`: for installing on Mac/Windows (Word, Canva, etc.)
- `UnessayScript-Regular.ttf`: for the website, or anywhere a TTF is needed
- `specimen.png`: preview

It covers A–Z, a–z, 0–9 and the common punctuation `. , : ; ! ? ' " ’ - – / ( ) & @`.

## Use it on the website

```css
@font-face {
  font-family: "Unessay Script";
  src: url("fonts/UnessayScript-Regular.ttf") format("truetype");
}
.script { font-family: "Unessay Script", cursive; font-size: 3rem; }
```

## Edit it

The letters are defined as pen strokes in `font-source/build_font.py`.
Change the points, pen width (`PEN`) or slant (`SLANT`), then rebuild:

```
pip install fonttools skia-pathops
python3 font-source/build_font.py
```
