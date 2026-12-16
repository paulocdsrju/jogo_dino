"""Teste opcional dos controles no Chromium; não é necessário para jogar."""

import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def main():
    jogo = Path(__file__).resolve().parents[1] / "index.html"
    with sync_playwright() as playwright:
        opcoes = {}
        if executavel := os.environ.get("CHROMIUM_BIN"):
            opcoes["executable_path"] = executavel
        navegador = playwright.chromium.launch(**opcoes)
        try:
            pagina = navegador.new_page()
            pagina.goto(jogo.as_uri())
            controle = pagina.locator("#start")
            controle.click()
            controle.focus()
            pagina.keyboard.down("Enter")
            expect(controle).to_have_text("Retomar")
            pagina.keyboard.down("Enter")  # keydown repetido, sem soltar a tecla
            expect(controle).to_have_text("Retomar")
            pagina.keyboard.up("Enter")
            pagina.keyboard.press("Enter")
            expect(controle).to_have_text("Pausar")
            expect(pagina.locator("#jump")).to_be_focused()
            pagina.keyboard.press("Escape")
            expect(controle).to_have_text("Retomar")
            pagina.keyboard.press("Space")
            expect(controle).to_have_text("Pausar")

            toque = navegador.new_page(
                viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True
            )
            toque.goto(jogo.as_uri())
            controle_toque = toque.locator("#start")
            for texto in ("Pausar", "Retomar", "Pausar"):
                controle_toque.tap()
                expect(controle_toque).to_have_text(texto)
        finally:
            navegador.close()
    print("Pausa e retomada aprovadas no teclado e no toque emulado.")


if __name__ == "__main__":
    main()
