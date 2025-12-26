from playwright.sync_api import sync_playwright
import img2pdf
import os

base_url = "https://www.instrukcjaobslugipdf.pl/peugeot/208-2015/instrukcja?p="

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    images = []

    for i in range(1, 413):
        print(f"Download Page: {i}...")
        page.goto(f"{base_url}{i}", wait_until="networkidle")

        #Delete_PopUp (Cookies)
        page.evaluate("""
            () => {
                function removeAll() {
                    const selectors = [
                        '[id^="qc-cmp"]',
                        '[class*="qc-cmp"]',
                        '[id*="consent"]',
                        '[class*="consent"]',
                        '[id*="cookie"]',
                        '[class*="cookie"]',
                        '[class*="overlay"]',
                        '[id*="overlay"]',
                        '[class*="modal"]',
                        '[id*="modal"]',
                        '[class*="backdrop"]',
                        '[id*="backdrop"]'
                    ];
                    for (const sel of selectors) {
                        document.querySelectorAll(sel).forEach(el => el.remove());
                    }
                }

                removeAll();
                setTimeout(removeAll, 300);
                setTimeout(removeAll, 600);
                setTimeout(removeAll, 1000);

                document.querySelectorAll("iframe").forEach(frame => {
                    try {
                        const doc = frame.contentDocument || frame.contentWindow.document;
                        const selectors = [
                            '[id^="qc-cmp"]',
                            '[class*="qc-cmp"]',
                            '[id*="consent"]',
                            '[class*="consent"]',
                            '[id*="cookie"]',
                            '[class*="cookie"]',
                            '[class*="overlay"]',
                            '[id*="overlay"]',
                            '[class*="modal"]',
                            '[id*="modal"]',
                            '[class*="backdrop"]',
                            '[id*="backdrop"]'
                        ];
                        selectors.forEach(sel => {
                            doc.querySelectorAll(sel).forEach(el => el.remove());
                        });
                    } catch(e) {}
                });
            }
        """)

        #Delete_Navigation_Bar
        page.evaluate("""
            () => {
                const nav = document.querySelector('nav.viewer-toolbar');
                if (nav) nav.remove();
            }
        """)

        #Screenshot_All div.viewer.mt-2
        element = page.locator("div.viewer.mt-2")
        element.scroll_into_view_if_needed()

        screenshot_file = f"page_{i}.png"
        element.screenshot(path=screenshot_file)
        images.append(screenshot_file)

    browser.close()

#Convert_PNG_to_PDF
with open("Peugeot208_instrukcja_FULL.pdf", "wb") as f:
    f.write(img2pdf.convert(images))

#Delete_PNG
for img in images:
    os.remove(img)

print("✅ The End ✅")
