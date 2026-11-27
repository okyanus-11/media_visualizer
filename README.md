# Media Visualizer

A lightweight desktop toolkit built with Python and Tkinter, combining image filters with a separate live system-audio visualizer.

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/GUI-Tkinter-444444?style=flat-square" alt="Tkinter GUI">
  <img src="https://img.shields.io/badge/Platform-Windows-0078D4?style=flat-square&logo=windows&logoColor=white" alt="Windows">
</p>

## Image Visualizer

- Open PNG, JPG and JPEG images.
- Apply grayscale, sepia and negative filters.
- Adjust brightness and save the result.
- Use Graphite, Midnight or Light themes with a customizable accent colour.
- Keep appearance preferences between launches.
- Debounce filter rendering so rapid slider changes remain responsive.

## Sound Visualizer

- Capture default Windows speaker output through WASAPI loopback.
- Render a CAVA-inspired frequency spectrum.
- Run audio capture in a background thread while Tkinter updates the interface on its main thread.
- Target approximately 30 FPS.

The Sound Visualizer is Windows-specific because it uses WASAPI loopback.

## Requirements

- Python 3.10+
- Tkinter
- Image dependencies from `requirements.txt`
- Additional audio dependencies from `sound_requirements.txt` for the Sound Visualizer

## Quick start

**Image Visualizer**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

**Sound Visualizer**

```powershell
python -m pip install -r sound_requirements.txt
python sound_visualizer.py
```

## Build Windows executables

Run these commands from the repository root:

```powershell
python -m PyInstaller --clean --noconfirm --onefile --windowed --name MediaVisualizer main.py
python -m PyInstaller --clean --noconfirm --onefile --windowed --name SoundVisualizer sound_visualizer.py
```

## Project structure

```text
media_visualizer/
├── main.py
├── sound_visualizer.py
├── requirements.txt
├── sound_requirements.txt
└── build_exe.bat
```

## License

MIT. See [LICENSE](LICENSE).
