#!/usr/bin/env python3

from pathlib import Path
import random

from PIL import Image, ImageDraw, ImageFilter, ImageOps


ROOT = Path(__file__).resolve().parent.parent
ICON_SOURCE = ROOT / "src" / "assets" / "branding" / "planet-plant-icon-1024.png"
RESOURCE_DIR = ROOT / "resources" / "mobile"
IOS_ICON = ROOT / "ios" / "App" / "App" / "Assets.xcassets" / "AppIcon.appiconset" / "AppIcon-512@2x.png"
IOS_SPLASH_DIR = ROOT / "ios" / "App" / "App" / "Assets.xcassets" / "Splash.imageset"
ANDROID_RES_DIR = ROOT / "android" / "app" / "src" / "main" / "res"


def make_vertical_gradient(size, top_color, bottom_color):
    width, height = size
    image = Image.new("RGBA", size)
    draw = ImageDraw.Draw(image)

    for y in range(height):
      blend = y / max(1, height - 1)
      color = tuple(
          round(top_color[index] * (1 - blend) + bottom_color[index] * blend)
          for index in range(3)
      ) + (255,)
      draw.line((0, y, width, y), fill=color)

    return image


def add_glow(base_image, box, color, blur_radius):
    glow = Image.new("RGBA", base_image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(glow)
    draw.ellipse(box, fill=color)
    base_image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(blur_radius)))


def strip_near_white_background(icon_image, threshold=246):
    foreground = icon_image.convert("RGBA")
    pixels = []

    for red, green, blue, alpha in foreground.getdata():
        if red >= threshold and green >= threshold and blue >= threshold:
            pixels.append((red, green, blue, 0))
        else:
            pixels.append((red, green, blue, alpha))

    foreground.putdata(pixels)
    return foreground


def build_splash_source(icon_image):
    size = (2732, 2732)
    splash = make_vertical_gradient(size, (6, 19, 39), (28, 72, 112))
    draw = ImageDraw.Draw(splash)
    randomizer = random.Random(26)

    add_glow(splash, (440, 1640, 2290, 3080), (250, 208, 151, 54), 140)
    add_glow(splash, (760, 600, 1980, 1820), (125, 204, 255, 46), 110)

    haze = Image.new("RGBA", size, (0, 0, 0, 0))
    haze_draw = ImageDraw.Draw(haze)
    haze_draw.ellipse((350, 1910, 2382, 2720), fill=(255, 245, 227, 24))
    splash.alpha_composite(haze.filter(ImageFilter.GaussianBlur(80)))

    for _ in range(20):
        x = randomizer.randint(180, size[0] - 180)
        y = randomizer.randint(180, 1100)
        radius = randomizer.randint(4, 9)
        color = (255, 255, 255, randomizer.randint(130, 220))
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=color)

    icon_size = 940
    icon = icon_image.resize((icon_size, icon_size), Image.LANCZOS)
    shadow = icon.copy()
    shadow = ImageOps.colorize(shadow.convert("L"), black="#000000", white="#0d2039").convert("RGBA")
    shadow.putalpha(icon.getchannel("A"))
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))
    shadow_position = ((size[0] - icon_size) // 2, 810)
    splash.alpha_composite(shadow, (shadow_position[0], shadow_position[1] + 36))
    splash.alpha_composite(icon, shadow_position)

    return splash


def build_adaptive_foreground(icon_image):
    canvas = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    foreground = icon_image.resize((812, 812), Image.LANCZOS)
    offset = ((canvas.width - foreground.width) // 2, (canvas.height - foreground.height) // 2)
    canvas.alpha_composite(foreground, offset)
    return canvas


def save_resized(source_image, target_path, mode="fit"):
    with Image.open(target_path) as current_image:
        size = current_image.size

    if mode == "contain":
        result = source_image.copy()
        result.thumbnail(size, Image.LANCZOS)
        canvas = Image.new("RGBA", size, (0, 0, 0, 0))
        offset = ((size[0] - result.width) // 2, (size[1] - result.height) // 2)
        canvas.alpha_composite(result, offset)
        result = canvas
    else:
        result = ImageOps.fit(source_image, size, method=Image.LANCZOS, centering=(0.5, 0.5))

    target_path.parent.mkdir(parents=True, exist_ok=True)
    result.save(target_path)


def main():
    if not ICON_SOURCE.exists():
        raise FileNotFoundError(f"Missing icon source: {ICON_SOURCE}")

    RESOURCE_DIR.mkdir(parents=True, exist_ok=True)

    icon = Image.open(ICON_SOURCE).convert("RGBA")
    transparent_foreground = strip_near_white_background(icon)
    splash_source = build_splash_source(transparent_foreground)
    adaptive_foreground = build_adaptive_foreground(transparent_foreground)

    icon.save(RESOURCE_DIR / "planet-plant-icon-source.png")
    transparent_foreground.save(RESOURCE_DIR / "planet-plant-mark-transparent.png")
    adaptive_foreground.save(RESOURCE_DIR / "planet-plant-adaptive-foreground.png")
    splash_source.save(RESOURCE_DIR / "planet-plant-splash-source.png")

    icon.save(IOS_ICON)

    for splash_file in IOS_SPLASH_DIR.glob("splash-*.png"):
        splash_source.save(splash_file)

    launcher_targets = sorted(ANDROID_RES_DIR.glob("mipmap-*/ic_launcher.png"))
    round_targets = sorted(ANDROID_RES_DIR.glob("mipmap-*/ic_launcher_round.png"))
    foreground_targets = sorted(ANDROID_RES_DIR.glob("mipmap-*/ic_launcher_foreground.png"))
    splash_targets = sorted(ANDROID_RES_DIR.glob("drawable*/splash.png"))

    for target in launcher_targets + round_targets:
        save_resized(icon, target)

    for target in foreground_targets:
        save_resized(adaptive_foreground, target, mode="contain")

    for target in splash_targets:
        save_resized(splash_source, target)

    print(f"Updated {len(launcher_targets) + len(round_targets) + len(foreground_targets)} Android icon files.")
    print(f"Updated {len(splash_targets)} Android splash files.")
    print("Updated iOS app icon and splash assets.")
    print(f"Generated reusable sources in {RESOURCE_DIR}.")


if __name__ == "__main__":
    main()
