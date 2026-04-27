#!/usr/bin/env python3

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
DOCS_DIR = ROOT / "docs"
BRANDING_SRC = SRC_DIR / "assets" / "branding" / "planet-plant-mark.svg"
BRANDING_DST = DOCS_DIR / "assets" / "branding" / "planet-plant-mark.svg"


LANDING_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>Planet Plant</title>
  <style>
    :root {
      color-scheme: dark;
      --bg-top: #8fd2ff;
      --bg-bottom: #10253e;
      --panel: rgba(12, 24, 43, 0.84);
      --panel-border: rgba(255, 255, 255, 0.14);
      --text: #f7fbff;
      --muted: rgba(231, 242, 255, 0.76);
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      font-family: "Avenir Next", "Segoe UI", sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at top right, rgba(255, 255, 255, 0.25), transparent 34%),
        linear-gradient(to bottom, var(--bg-top), var(--bg-bottom));
    }

    main {
      width: min(760px, calc(100vw - 32px));
      margin: 0 auto;
      padding: 28px 0 40px;
    }

    .hero,
    .panel {
      padding: 22px 20px;
      border-radius: 24px;
      background: var(--panel);
      border: 1px solid var(--panel-border);
      box-shadow: 0 18px 40px rgba(5, 13, 26, 0.28);
      backdrop-filter: blur(14px);
    }

    .hero {
      display: grid;
      gap: 16px;
      margin-bottom: 18px;
    }

    .brand {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 10px 14px;
      width: fit-content;
      border-radius: 999px;
      background: rgba(11, 24, 45, 0.48);
      border: 1px solid rgba(255, 255, 255, 0.12);
    }

    .brand img {
      width: 24px;
      height: 24px;
    }

    .brand span {
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      font-size: 0.9rem;
    }

    h1,
    h2,
    p {
      margin: 0;
    }

    h1 {
      font-size: clamp(2rem, 5vw, 2.9rem);
      line-height: 1.02;
    }

    h2 {
      font-size: 1.02rem;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-bottom: 10px;
    }

    .subtitle,
    .panel p,
    .panel li {
      color: var(--muted);
      line-height: 1.6;
      font-size: 1rem;
    }

    .actions {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }

    .button {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: 44px;
      padding: 10px 14px;
      border-radius: 14px;
      text-decoration: none;
      font-weight: 800;
    }

    .button.primary {
      background: #f2e7cf;
      color: #173123;
    }

    .button.secondary {
      background: rgba(255, 255, 255, 0.1);
      color: var(--text);
    }

    .grid {
      display: grid;
      gap: 18px;
    }

    ul {
      margin: 10px 0 0;
      padding-left: 20px;
    }
  </style>
</head>
<body>
  <main>
    <section class="hero">
      <div class="brand">
        <img src="assets/branding/planet-plant-mark.svg" alt="Planet Plant logo" />
        <span>Planet Plant</span>
      </div>
      <h1>Planet Plant Support</h1>
      <p class="subtitle">Planet Plant is a calm, real-time plant-growth app where a small seed becomes a long-living tree as days pass in the real world.</p>
      <div class="actions">
        <a class="button primary" href="support.html">Get Support</a>
        <a class="button secondary" href="privacy.html">Privacy Policy</a>
      </div>
    </section>

    <section class="panel grid">
      <div>
        <h2>Contact</h2>
        <p>Email: <a href="mailto:planetplant.app@gmail.com">planetplant.app@gmail.com</a></p>
      </div>
      <div>
        <h2>Current App Notes</h2>
        <ul>
          <li>No account creation in the current build</li>
          <li>No ads in the current build</li>
          <li>Plant progress is stored locally on device</li>
          <li>Growth state can be reset directly in the app</li>
        </ul>
      </div>
    </section>
  </main>
</body>
</html>
"""


def copy_page(filename: str) -> None:
    source = SRC_DIR / filename
    destination = DOCS_DIR / filename
    destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")


def main() -> None:
    DOCS_DIR.mkdir(exist_ok=True)
    BRANDING_DST.parent.mkdir(parents=True, exist_ok=True)
    BRANDING_DST.write_text(BRANDING_SRC.read_text(encoding="utf-8"), encoding="utf-8")
    copy_page("privacy.html")
    copy_page("support.html")
    (DOCS_DIR / "index.html").write_text(LANDING_PAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
