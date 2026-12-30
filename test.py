"""Offline browser tests by vbqu."""
import io
import json
import os
import zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def download(selector):
    with page.expect_download() as job:
        page.click(selector)
    return job.value.path().read_bytes()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = browser.new_page(offline=True, viewport={'width': 1230, 'height': 950})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(4000)
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    assert not errors, errors
    if os.getenv('SCREENSHOT'):
        page.screenshot(path='preview.png', full_page=True)
    page.set_viewport_size({'width': 360, 'height': 800})
    assert page.evaluate('document.body.scrollWidth <= innerWidth')

    assert page.is_enabled('#save'), page.inner_text('#msg')
    original = download('#save')
    assert original

    def upload(image):
        data = io.BytesIO()
        image.save(data, format="PNG")
        page.set_input_files("#file", dict(name="fixture.png",mimeType="image/png",buffer=data.getvalue()))
        page.get_by_text("Loading…", exact=True).wait_for(state="hidden")
    with zipfile.ZipFile(io.BytesIO(original)) as z:
        assert len(json.loads(z.read('site.webmanifest'))['icons'])==6
        for n in (16,32,48,180,192,512):
            assert Image.open(io.BytesIO(z.read(f'icon-{n}.png'))).size==(n,n)
    upload(Image.new('RGB',(24,12),'green'))
    page.check('#clear')
    assert Image.open(io.BytesIO(download('#png'))).getpixel((0,0))[3]==0
    page.fill('#pad','40')
    assert page.is_disabled('#save')
    page.click('#reset')
    assert page.is_enabled('#save')
    assert not errors, errors
    browser.close()
    print('Checks passed')
