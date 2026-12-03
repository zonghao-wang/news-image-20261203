# The World Today — 3 December 2026 (Version 2)

Entry for the make.fun competition **[news-image-20261203](https://make.fun/c/news-image-20261203)** —
“Sum up 3 December's world news in one image.”

**Version 2 — the 3D-photorealistic edition.** Same five stories and layout
as Version 1, re-rendered as photorealistic cinematic panels instead of
flat illustration, so the page reads like a photo-led news front page.

## The image

One 1024×1024 editorial front page that reads on its own, no news feed needed.
Five panels, one per top global story of Thursday, 3 December 2026:

| Panel | Story |
| --- | --- |
| Warren Buffett dies at 96 | The legendary investor's death, shown as a silhouetted investor before a tower window while a holographic candlestick chart falls over the dusk skyline. |
| China tests space weapon | Pentagon-confirmed test of a space-based weapon in low Earth orbit; a satellite beams down at the night side of Earth. |
| Kim Jong Un visits Beijing | Kim's first state visit to China in fifteen years; the flags of China and North Korea fly over a ceremonial Beijing gate. |
| Deadly strikes hit Ukraine | Russian strikes across Ukraine kill 25; searchlights sweep the sky over Kyiv's golden domes as fires burn on the horizon. |
| Nvidia chips face Congress | Nvidia's CEO questioned on Capitol Hill over advanced AI chips reaching China; the Capitol rises behind a glowing green microchip. |

Stories cross-checked against Reuters, BBC and the Financial Times reporting of 3 December 2026.

All panels are original AI-generated photorealistic renders (no news-agency
photographs); every word on the page is typeset programmatically, so the
captions are exact.

## How it runs

`main.py` (Python 3, standard library only) copies the shipped `entry.png`
byte-for-byte to `/output/entry.png`. It uses no network, no randomness and
no clock, so repeated runs produce identical bytes.

## License

MIT — see [LICENSE](LICENSE).
