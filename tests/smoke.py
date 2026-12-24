"""Verify the production Mirai IA site in Chromium; run against npm run preview."""
import os
from playwright.sync_api import sync_playwright, expect
base = os.getenv("BASE_URL", "http://localhost:4173").rstrip("/") + "/"
options = {}
if os.getenv("CHROMIUM_PATH"):
    options["executable_path"] = os.environ["CHROMIUM_PATH"]
with sync_playwright() as p:
    browser = p.chromium.launch(**options)
    page = browser.new_page(viewport={"width":1280,"height":800}, reduced_motion="reduce", accept_downloads=True)
    errors, requests = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url))
    def route(path, heading):
        expect(page).to_have_url(base+"#"+path)
        expect(page.get_by_role("heading",level=1)).to_contain_text(heading)
    page.goto(base+"#/");route("/","IA com propósito.")
    page.get_by_role("link",name="Conhecer soluções").click();route("/solucoes","IA aplicada a problemas concretos.")
    expect(page.get_by_role("main")).to_be_focused()
    page.get_by_role("link",name="IA para conhecimento",exact=False).click();route("/solucoes/conhecimento","IA para conhecimento")
    page.go_back();route("/solucoes","IA aplicada a problemas concretos.")
    page.go_forward();route("/solucoes/conhecimento","IA para conhecimento")
    page.get_by_role("link",name="Preparar briefing desta solução").click()
    expect(page).to_have_url(base+"#/simulador?objetivo=conhecimento")
    expect(page.get_by_role("heading",level=1)).to_have_text("Organize o primeiro briefing.")
    expect(page.locator("#goal")).to_have_value("conhecimento")
    expect(page.locator(".stage")).to_have_text("Descoberta e levantamento")
    page.locator("#data").select_option("organizado")
    page.locator("#risk").select_option("elevado")
    page.locator("#scope").select_option("integracao")
    expect(page.locator(".stage")).to_have_text("Protótipo e validação controlada")
    expect(page.locator(".sim-result")).to_contain_text("Revisão humana obrigatória")
    expect(page.locator(".sim-result")).to_contain_text("reversão")
    with page.expect_download() as downloaded:
        page.get_by_role("button",name="Baixar briefing (.txt)").click()
    download=downloaded.value
    assert download.suggested_filename=="mirai-briefing-conceitual.txt"
    text=download.path().read_text(encoding="utf-8")
    assert "Simulação local determinística" in text and "Nenhum dado foi enviado" in text
    expect(page.get_by_role("status")).to_contain_text("Nenhum dado foi enviado")
    page.get_by_role("button",name="Restaurar escolhas").focus()
    page.get_by_role("button",name="Restaurar escolhas").press("Enter")
    expect(page.locator(".stage")).to_have_text("Descoberta e levantamento")
    page.goto(base+"#/casos/central-documentos")
    page.reload();route("/casos/central-documentos","Central de conhecimento")
    page.goto(base+"#/solucoes/inexistente");route("/solucoes/inexistente","Página não encontrada.")
    page.get_by_role("link",name="Voltar ao início").click();route("/","IA com propósito.")
    routes=[("/","IA com propósito."),("/solucoes","IA aplicada a problemas concretos."),("/solucoes/conhecimento","IA para conhecimento"),
        ("/solucoes/automacao","IA para automação"),("/solucoes/analise","IA para análise"),("/solucoes/visao","IA para visão computacional"),
        ("/casos","Aplicações para imaginar e avaliar."),("/casos/central-documentos","Central de conhecimento"),("/casos/triagem-solicitacoes","Triagem assistida de solicitações"),
        ("/casos/analise-demanda","Exploração de demanda"),("/casos/inspecao-visual","Inspeção visual de materiais"),("/metodologia","IA com critérios, limites e revisão."),
        ("/simulador","Organize o primeiro briefing."),("/sobre","Inteligência artificial como foco."),("/blog","Mirai Blog, uma leitura separada.")]
    for width in (1280,375,768):
        page.set_viewport_size({"width":width,"height":812})
        for path,title in routes:
            page.goto(base+"#"+path);route(path,title)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),(width,path)
            expect(page.locator("img,video,audio,form,iframe")).to_have_count(0)
            assert "Imbas" not in page.locator("body").inner_text()
            if os.getenv("SCREENSHOT_DIR") and width in (1280,375) and path in ("/","/solucoes","/simulador","/casos/central-documentos"):
                page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],f"{width}-{path.strip('/').replace('/','-') or 'home'}.png"),full_page=True)
    expect(page.get_by_role("link",name="Acessar o Mirai Blog")).to_have_attribute("href","https://blog-teste-beta.vercel.app/")
    assert all(r.startswith(base) or r.startswith("blob:") for r in requests),requests
    assert not errors,errors
    browser.close()
print("15 real routes, deep links, browser history, simulator rules and local export, keyboard/mobile, no external requests or media: OK")
