"""Capturas funcionales y PDF ejecutivo. Requiere Chromium y Playwright."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
from threading import Thread

from playwright.sync_api import sync_playwright

OUT = Path("parte2/ingenieria")


def publicar(page, base):
    page.goto(base + "/panel/")
    page.select_option("#estacion", "803", timeout=8000)
    page.select_option("#severidad", "alta")
    rows = page.locator("tbody tr")
    assert rows.count() == 8
    assert all("803" in r and "alta" in r for r in rows.all_inner_texts())
    page.screenshot(path=OUT / "turno.png", full_page=True)
    page.click("#next")
    assert "Página 2" in page.inner_text("#view")
    page.click("#lags")
    assert page.locator("#pair option").count() == 6
    assert page.locator("circle").count() == 26
    page.screenshot(path=OUT / "ciclo.png", full_page=True)
    page.select_option("#method", "Spearman")
    assert "0.377" in page.locator("circle title").nth(20).text_content()
    page.goto(base + "/ingenieria/resumen.html")
    assert page.evaluate("Array.from(document.images).every(i=>i.naturalWidth>0)")
    page.pdf(path=OUT / "resumen.pdf", format="A4", print_background=True)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="parte2")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        try:
            publicar(browser.new_page(viewport={"width": 1060, "height": 570},
                                      device_scale_factor=1.5),
                     f"http://127.0.0.1:{server.server_port}")
        finally:
            browser.close()
            server.shutdown()
