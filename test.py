from pathlib import Path
from playwright.sync_api import sync_playwright
from shutil import which

with sync_playwright() as engine:
    browser = engine.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.route('https://toolkit.test/', lambda route: route.fulfill(path=Path(__file__).with_name('index.html')))
    page.goto('https://toolkit.test/')
    page.set_default_timeout(3000)
    assert page.locator('article').count() == 3
    assert '29,200' in page.locator('strong').first.inner_text()
    page.select_option('#currency', 'GBP')
    page.click('#add')
    for field, value in dict(school='Test', city='York', tuition=10000,
                             rent=500, food=200, other=100, months=10,
                             fees=500, aid=1200).items():
        page.fill(f'[name="{field}"]', str(value))
    page.click('form .primary')
    page.reload()
    assert '17,300' in page.locator('strong').inner_text()
    page.set_viewport_size(dict(width=360, height=800))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.click('article button')
    page.fill('[name=months]', '13')
    page.click('form .primary')
    assert page.locator('dialog').is_visible()
    page.fill('[name=months]', '12')
    page.fill('[name=aid]', '50000')
    page.click('form .primary')
    assert page.locator('strong').inner_text().endswith('0')
    page.click('article button')
    page.on('dialog', lambda d: d.accept())
    page.click('#remove')
    assert page.locator('article').count() == 0
    browser.close()
