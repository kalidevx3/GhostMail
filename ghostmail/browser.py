from playwright.sync_api import sync_playwright

def abrir_link(link):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print(f"Abrindo: {link}")
        page.goto(link)

        input("Pressione ENTER para fechar...")
        browser.close()