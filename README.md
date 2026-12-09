# CM Sarthi RM prototype

Mobile prototype of the RM (Raw Material) app: Inward, Dispensing, Batch Preparation, Analytics, Reporting.
Dark and light theme (switch in the side menu on Home).

- `index.html` – editable source (loads images from `screens/`). Serve the folder, e.g. `python -m http.server`.
- `share/CM-Sarthi-RM-prototype.html` – single-file build (all images inlined). Build: `python share/build.py`.
- `screens/` – dark screens; `screens/light/` – light screens; `screens/icons/` – 3D menu icons.
- Live: https://cm-sarthi-rm.vercel.app
