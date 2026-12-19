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
    page.set_default_timeout(5000)
    page.locator("[data-v=h]").wait_for()
    assert page.locator("[data-v]").count() == 12
    assert "1134 fallos de 172751" in page.inner_text("#view")
    assert page.locator(".cards b").all_inner_texts() == ["12", "0", "1", "2514"]
    page.fill("#from", "2026-03-14")
    page.fill("#to", "2026-03-14")
    page.locator("#to").dispatch_event("change")
    assert page.locator("[data-v=nivel]").locator("xpath=../..").locator("td:nth-child(3) .warn").count() == 1
    page.click("#health")
    page.screenshot(path="parte2/panel/salud.png", full_page=True)
    page.click("[data-v=dv]")
    assert "media circular" in page.inner_text("#view")
    page.click("#series")
    assert page.locator(".cards b").all_inner_texts() == ["120", "35", "109", "114"]
    assert "2026-03-12 00:00 COT" in page.inner_text("#detail")
    page.locator("#cursor").fill("66")
    assert "2026-03-14 18:00 COT" in page.inner_text("#detail")
    assert "Faltan 35 min" in page.inner_text("#detail")
    page.locator("#cursor").fill("0")
    assert "Persistencia" in page.inner_text("#view")
    page.screenshot(path="parte2/panel/serie.png", full_page=True)
    for k, name in [("367", "t"), ("6004", "radiacion"), ("35", "p1")]:
        page.select_option("#station", k)
        assert page.input_value("#variable") == name
        assert "Banda azul" in page.inner_text("#view")
    assert "Barras" in page.inner_text("#view")
    page.fill("#from", "2026-04-30")
    page.locator("#from").dispatch_event("change")
    assert "fechas válidas" in page.inner_text("#view")
    page.click("#health")
    page.fill("#from", "2026-01-01")
    page.fill("#to", "2026-01-01")
    assert page.evaluate("badge(4,60,1,5).includes('Crítico')")
    page.click("#help")
    assert "1582" in page.inner_text("#view")
    page.click("#events")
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
    import re
    assert len(re.findall(rb"/Type\s*/Page\b", (OUT / "resumen.pdf").read_bytes())) == 2


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="parte2")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        try:
            publicar(browser.new_page(viewport={"width": 1060, "height": 570},
                                      locale="es-CO", timezone_id="Asia/Tokyo", device_scale_factor=1.5),
                     f"http://127.0.0.1:{server.server_port}")
        finally:
            browser.close()
            server.shutdown()
