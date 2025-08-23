🖼️ Wallpaper Engine (Python Tkinter)

A simple Wallpaper Engine built with Python (Tkinter + PIL) that allows you to preview wallpapers and set them directly as your Windows desktop background.

✨ Features

1) GUI built using Tkinter

2) Displays a selection of wallpapers with thumbnails

3) One-click option to set wallpaper

4) Uses ctypes to apply wallpaper on Windows

5) Packaged-friendly (compatible with PyInstaller)

🚀 How It Works

1) The app loads predefined wallpaper images.

2) You can preview wallpapers as thumbnails in the GUI.

3) Clicking a wallpaper asks for confirmation.

4) Once confirmed, it sets the wallpaper as your Windows background.

📂 Project Structure
.
├── main.py                  # Main application script
├── Wandaring_Wight.jpg      # Example wallpaper
├── MoonLight.jpg            # Example wallpaper
├── Purple_light.jpg         # Example wallpaper
├── Little_Nightmares.jpg    # Example wallpaper

🛠️ Requirements

Python 3.8+
Install dependencies: pip install pillow

▶️ Usage
Run the script: python main.py

⚠️ Notes

Works on Windows only (uses Windows API to change wallpaper).
Make sure the wallpaper image files are in the same folder as main.py or packaged properly when using PyInstaller.
