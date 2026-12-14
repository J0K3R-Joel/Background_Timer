# ⏱️ Background Timer

A customizable desktop timer application built with Python and CustomTkinter.

## ✨ Features

- **Timer** – Create and manage countdown timers.
- **Alarm** – Set alarms with customizable sounds and settings.
- **Stopwatch** – Measure elapsed time.
- **Background Operation** – Keep the application running in the background.
- **Theme Customization** – Customize the appearance using the built-in theme editor.
- **Sound Management** – Configure alarm sounds.
- **Single Instance** – Prevent multiple application instances from running simultaneously.
- **Portable Executable** – Run the application from a single standalone Windows executable.

## 🚀 Getting Started

### Download

Download the latest release from the [GitHub Releases](https://github.com/J0K3R-Joel/Background_Timer/releases) page.

### Run from Source

**1. Clone the repository**

```
git clone https://github.com/J0K3R-Joel/Background_Timer.git
```

**2. Navigate to the project directory**

```
cd Background_Timer
```

**3. Start the application**

```
py -3.13 src/main.py
```

**Note:** Running from source requires Python 3.13 and the dependencies listed in `requirements.txt`.

## 📦 Standalone Executable

Background Timer can be packaged into a single portable Windows executable using PyInstaller.

The executable includes the Python runtime, application code, required dependencies and bundled resources.

### Features

- Single `.exe` file
- No Python installation required on the target machine
- Custom application icon
- CustomTkinter GUI included
- Required dependencies bundled
- No additional console window
- Portable – can be moved to different directories
- Application resources included

### Requirements for Building

- Windows
- Python 3.13
- pip

### Build the Executable

Simply double-click:

```
build_exe.bat
```

The build script automatically:

1. Installs all dependencies from `requirements.txt`.
2. Removes previous build files.
3. Cleans the previous PyInstaller build.
4. Collects application dependencies and resources.
5. Generates the standalone executable.

No manual dependency installation is required.

### Build Manually

Alternatively, you can build the application manually:

```
py -3.13 -m PyInstaller --noconfirm --clean Background_Timer.spec
```

Make sure the required dependencies are installed before using this method.

### Output

After a successful build, the executable will be located at:

```
dist/
└── Background_Timer.exe
```

You can copy this file to any directory and run it without additional application files or a Python installation.

**Note:** PyInstaller extracts bundled resources into a temporary directory when the application starts. This happens automatically.

## 🛠️ Build Configuration

The project uses the following files to manage the executable build:

| File                    | Description                 |
| ----------------------- | --------------------------- |
| `requirements.txt`      | Python package dependencies |
| `Background_Timer.spec` | PyInstaller configuration   |
| `build_exe.bat`         | Automated build script      |
| `src/paths.py`          | Resource path handling      |

### Adding Dependencies

When introducing a new Python package:

1. Add the package to `requirements.txt`.
2. Add its import package name to the `packages` list in `Background_Timer.spec` if explicit collection is required.
3. Run `build_exe.bat` again.

## 📁 Project Structure

```
Background_Timer/
│
├── images/
│   ├── clock.ico
│   └── colorwheel.png
│
├── src/
│   ├── main.py
│   ├── paths.py
│   ├── soundS.py
│   ├── timeR.py
│   ├── util.py
│   └── ...
│
├── requirements.txt
├── Background_Timer.spec
├── build_exe.bat
├── LICENSE
└── README.md
```

## 🛠️ Built With

- [Python](https://www.python.org/)
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
- [Pygame](https://www.pygame.org/)
- [Pillow](https://python-pillow.org/)
- [PyWinStyles](https://github.com/Akascape/pywinstyles)
- [Mutagen](https://github.com/quodlibet/mutagen)
- [PyInstaller](https://pyinstaller.org/)

## 📄 License

This project is licensed under the **Apache License 2.0**.

See the [LICENSE](LICENSE) file for more information.

## 👨‍💻 Author

Created with the help of ChatGPT.

If you like this project, consider giving it a ⭐ on GitHub!
