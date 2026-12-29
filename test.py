from pathlib import Path
from playwright.sync_api import sync_playwright
from shutil import which

with sync_playwright() as engine:
    browser = engine.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.route("https://static.cloudflareinsights.com/**", lambda r: r.abort())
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
    page.get_by_text('Edit costs', exact=True).click()
    page.fill('[name=months]', '13')
    page.click('form .primary')
    assert page.locator('dialog').is_visible()
    page.fill('[name=months]', '12')
    page.fill('[name=aid]', '50000')
    page.click('form .primary')
    assert page.locator('strong').inner_text().endswith('0')
    page.get_by_text('Edit costs', exact=True).click()
    page.on('dialog', lambda d: d.accept())
    page.click('#remove')
    assert page.locator('article').count() == 0
    page.select_option('#currency', 'USD')
    page.get_by_text('Convert total',exact=True).first.click()
    assert page.input_value('#amount') == '29200',page.input_value('#amount')
    assert page.inner_text("#direction") == "NGN per 1 USD"
    page.click("#swap")
    assert page.inner_text("#direction") == "USD per 1 NGN"
    page.click("#swap")
    page.fill('#rate','2')
    assert '58,400' in page.inner_text('#converted')
    page.route('https://api.frankfurter.dev/**', lambda r: r.fulfill(
        json=dict(base='USD',quote='NGN',rate=3,date='2026-01-01')))
    page.click('#fetchRate')
    page.get_by_text('87,600',exact=False).wait_for()
    page.route('https://api.frankfurter.dev/**', lambda r: r.abort())
    page.click('#fetchRate')
    page.get_by_text('Rate unavailable',exact=False).wait_for()
    assert not page.input_value('#rate')
    page.select_option('#quote','USD')
    assert page.input_value('#rate') == '1'
    page.click('[data-view=funding]')
    for key,value in zip(['target','available','fee','extras'],['10000','9000','50','12']):
        page.fill('#'+key,value)
    assert '1,000' in page.inner_text('#gap') and '62.00' in page.inner_text('#gap')
    page.select_option('#country','Canada')
    assert not page.input_value('#target') and 'CAD' in page.inner_text('#unit')
    page.click('[data-view=tasks]')
    assert page.get_by_role("progressbar", name="Application checklist progress").is_visible()
    page.check('#steps input >> nth=0')
    page.reload()
    page.click('[data-view=tasks]')
    assert '1 of 6' in page.inner_text('#count')
    for view in ['tasks','budget','exchange','funding']:
        page.click('[data-view='+view+']')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), view
    page.evaluate("""localStorage.studyPlans1=JSON.stringify({USD:[{
      school:'Legacy',city:'Lagos',tuition:500,rent:100,food:50,other:0,months:10,fees:0,aid:100
    }]})""")
    page.reload()
    assert 'Legacy' in page.inner_text('#cards') and '1,900' in page.inner_text('strong')
    assert page.locator("link[rel=canonical]").get_attribute("href") == "https://studyoverseehq-star.github.io/study-abroad-toolkit/"
    assert "Legacy" not in page.get_by_text("Share feedback on GitHub").get_attribute("href")
    page.click("summary")
    assert page.get_by_text("For example, two extra",exact=False).is_visible()
    page.set_viewport_size(dict(width=360,height=800))
    page.click('[data-view=finder]')
    assert page.locator('#region option').count()==21
    for country in page.locator('#region option').all_text_contents()[1:]:
        page.select_option('#region',country)
        assert page.locator('.school').count()>0,country
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),country
    page.select_option('#region','United States')
    page.select_option('#town','Cambridge')
    page.fill('#query','harvard')
    assert page.locator('.school h3').first.inner_text()=='Harvard University'
    page.select_option('#kind','Technology')
    assert not page.locator('.school').count()
    page.click('#clearFind')
    page.click('#more')
    assert page.locator('.school').count()==20
    page.fill('#query','Harvard')
    page.click('.school button')
    assert page.input_value('[name=school]')=='Harvard University'
    for k in ['rent','tuition','food','other']:
        page.fill('[name='+k+']','100')
    page.click('form .primary')
    assert page.locator('#budget').is_visible() and 'Harvard University' in page.inner_text('#cards')
    page.click('[data-view=funding]')
    assert page.locator('#country option').count()==21
    page.select_option('#country','United States')
    assert 'USD' in page.inner_text('#unit')
    page.select_option('#country','Poland')
    assert 'PLN' in page.inner_text('#unit')
    page.select_option('#country','Other destination')
    page.select_option('#manualCode','NGN')
    assert 'NGN' in page.inner_text('#unit') and not page.locator('#visa').is_visible()
    browser.close()
