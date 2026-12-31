# PWA Icon Generator · IconParcel

**Package square PNG icons and a web app manifest from one image.**

[Download ZIP](https://github.com/vbqu/pwa-icon-generator/archive/refs/heads/main.zip) · by [vbqu](https://github.com/vbqu) · [MIT](LICENSE)

![IconParcel with the built-in example](preview.png)

## Start here

Extract the entire ZIP and open **index.html** in a recent Chromium browser. Keep **fflate.js** beside the page. Images are decoded locally. Inputs are limited to PNG, JPEG or WebP, 24 MB, 16 megapixels and 8192 pixels per side. The example is editable. Reset restores the demo and discards current edits.

Inspect the 16, 32 and 48 pixel previews at their actual size before downloading.

Contain preserves the whole image. Cover fills the inset square and crops excess edges. The ZIP includes six PNGs and a manifest with relative icon paths. Deploy them together and link the manifest from your HTML. Merge the icons into your existing manifest if you already have one. This tool does not generate ICO files or configure an entire progressive web app.

Use **Download** to save `icons.zip`. The example and your edits stay on your device.

## Optional Windows setup

Run **Install.cmd** after extracting. This copies the app into `%LOCALAPPDATA%\Programs\IconParcel` and adds **IconParcel.cmd** to the Start menu. Remove that folder and the launcher under `%APPDATA%\Microsoft\Windows\Start Menu\Programs` to uninstall. The installer has not been tested on Windows.

## Development

Edit **index.html** directly. No build step, network requests or accounts. ZIP export uses [fflate 0.8.2](https://github.com/101arrowz/fflate) ([license](LICENSE-fflate)). Project code is [MIT](LICENSE).

Run the offline Chromium checks with Python 3.10+.

```sh
python -m pip install playwright pillow
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the README preview or `CHROMIUM` to select an installed executable.
