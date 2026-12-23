# The font of the website

`mona-sans.woff2` is [Mona Sans](https://github.com/github/mona-sans) 2.0.27, cut down to what the pages need. The licence is the SIL Open
Font License 1.1 ([OFL.txt](OFL.txt)). [upstream.md](upstream.md) says what was changed.

To make it again, for example when the pages use a new sign, run this in the wiki's folder. `vendor/` stays out of git.

```bash
curl -L --create-dirs -o vendor/mona-sans/MonaSans.ttf "https://raw.githubusercontent.com/github/mona-sans/v2.0.27/googlefonts/variable/MonaSans%5Bwdth%2Cwght%5D.ttf"
```

```bash
uv run tools/site/fonts/make_font.py vendor/mona-sans/MonaSans.ttf
```

It reads the pages, writes the file and prints the signs that the font does not have. The browser takes those from a font of the
computer: Ω, ৳, ₦, ᵀ, the Chinese names and the lines of boxes in code.
