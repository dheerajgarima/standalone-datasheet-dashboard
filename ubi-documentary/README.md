# Union Bank of India: The Origin Story (animated comic documentary)

A 4½-minute narrated documentary about the history and present of Union Bank of India. It mixes classic comic art (halftone dots, panels, KA-BOOM bursts, caption boxes) with clean data cards and Gen Z touches (gradient stickers, group-chat bubbles, XP bars, a synthwave metaverse).

- `Union_Bank_of_India_Comic_Documentary.mp4`: the finished video (1280×720, 25 fps, with voices, music and subtitles)
- `index.html`: interactive version (open it next to `soundtrack.mp3`, `timeline.js` and `fonts/`; it has play, pause and seek controls)

## Chapters
Cover → 1919 founding (Seth Sitaram Poddar) → 1921 head office opened by Mahatma Gandhi → 1947 (4 branches) → 1969 nationalisation → 1985–2002 growth and listing → 2020 merger with Andhra Bank and Corporation Bank → today (8,697 branches, 73,800+ employees, ₹22.9 lakh crore business) → digital (Vyom, UPI, Uni-verse) → recap.

## Rebuild
1. Edit the narration in `script.json`, then generate the clips with edge-tts (voices `en-IN-PrabhatNeural` and `en-IN-NeerjaNeural`) into `audio/<scene>_<line>.mp3`.
2. Run `python3 build_audio.py`. It writes `soundtrack.mp3` (voices plus a generated lo-fi music bed) and `timeline.json`. Convert `timeline.json` to `timeline.js` (`window.TIMELINE=...`).
3. Render frames by calling `renderAt(t)` on `index.html?render=1` with Playwright, then encode them together with `soundtrack.mp3` using ffmpeg.

This is an independent educational piece. It is not affiliated with or endorsed by Union Bank of India. Figures come from the bank's public disclosures for FY2024-25 and FY2025-26.
