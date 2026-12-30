from pathlib import Path
from playwright.sync_api import sync_playwright
from shutil import which

with sync_playwright() as engine:
    browser = engine.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    page.route("**/*", lambda r: r.abort())  # All network traffic is mocked.
    page.route('https://toolkit.test/', lambda route: route.fulfill(path=Path(__file__).with_name('index.html')))
    page.goto('https://toolkit.test/')
    page.set_default_timeout(7000)
    errors = []
    page.on('pageerror',lambda err:errors.append(str(err)))
    assert page.locator('#funding').is_visible()
    page.click('[data-view=budget]')
    assert page.locator('article').count() == 3
    assert '29,200' in page.locator('strong').first.inner_text()
    page.select_option('#currency', 'GBP')
    page.click('#add')
    for field, value in dict(school='Test', city='York', tuition=10000,
                             rent=500, food=200, other=100, months=10,
                             fees=500, aid=1200).items():
        page.fill(f'[name="{field}"]', str(value))
    page.click('#plan .primary')
    page.reload()
    page.click('[data-view=budget]')
    assert '17,300' in page.locator('strong').inner_text()
    page.set_viewport_size(dict(width=360, height=800))
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.get_by_text('Edit costs', exact=True).click()
    page.fill('[name=months]', '13')
    page.click('#plan .primary')
    assert page.locator('#editor').is_visible()
    page.fill('[name=months]', '12')
    page.fill('[name=aid]', '50000')
    page.click('#plan .primary')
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

    # A delayed reference rate must not replace a rate typed while the request was pending.
    held = []
    page.route('https://api.frankfurter.dev/**', lambda route: held.append(route), times=1)
    # Record the page's read of the response so the test can wait for it instead of sleeping.
    page.evaluate('''() => {
      const read = Response.prototype.json
      Response.prototype.json = function () { return window.lateRate = read.call(this) }
    }''')
    with page.expect_request('https://api.frankfurter.dev/**'):
        page.click('#fetchRate')
    assert 'Looking up rate' in page.inner_text('#source')
    page.fill('#rate','2.5')
    assert page.inner_text('#source') == 'Manual rate'
    assert '73,000' in page.inner_text('#converted')
    held.pop().fulfill(json=dict(base='USD',quote='NGN',rate=3,date='2026-01-01'))
    # Wait until the page has read the delayed response and acted on it.
    page.wait_for_function('window.lateRate')
    page.evaluate('window.lateRate')
    assert page.input_value('#rate') == '2.5', page.input_value('#rate')
    assert '73,000' in page.inner_text('#converted'), page.inner_text('#converted')
    assert page.inner_text('#source') == 'Manual rate', page.inner_text('#source')

    page.select_option('#quote','USD')
    assert page.input_value('#rate') == '1'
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
    page.click('[data-view=budget]')
    assert 'Legacy' in page.inner_text('#cards') and '1,900' in page.inner_text('strong')
    assert page.locator("link[rel=canonical]").get_attribute("href") == "https://studyoverseehq-star.github.io/study-abroad-toolkit/"
    assert "Legacy" not in page.get_by_text("Share feedback on GitHub").get_attribute("href")
    page.click("#offerFAQ summary")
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
    page.click('#plan .primary')
    assert page.locator('#budget').is_visible() and 'Harvard University' in page.inner_text('#cards')
    page.click('[data-view=funding]')
    assert page.locator('#country option').count()==21
    page.set_viewport_size(dict(width=1280, height=940))

    def fill(**fields):
        for field, value in fields.items():
            page.fill('#'+field, str(value))

    def step():
        return page.inner_text('.trail [aria-current]')

    def advance(expected):
        page.click('#forwardPOF')
        assert step() == expected, (step(), page.evaluate(
            "[...document.querySelectorAll('#pof :invalid')].map(i=>[i.id,i.validationMessage])"))

    def start(country='UK', months=12, family=0, area=None, date='2026-12-30'):
        page.click('#resetPOF')
        page.select_option('#country',country)
        if area:
            page.select_option('#area',area)
        fill(duration=months, family=family, applyOn=date)
        advance('Costs')

    def fund(**costs):
        fill(**costs)
        page.check('#checkedRule')
        advance('Funding')

    def check_result(total, gap=None):
        advance('Report')
        for field, value in (('pTotal',total), ('pGap', gap if gap is not None else total)):
            actual = ' '.join(page.inner_text('#'+field).split())
            assert actual == value, (actual, value)
        assert page.inner_text('#timing') and page.locator('#documents li').count()>=2
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')

    # Multi-step validation, privacy and an inclusive 28-day UK statement.
    advance('Study plans')
    fill(applyOn='2026-12-30',college='Example College',course='MSc Testing')
    assert page.locator('#schools option').count()>0
    advance('Costs')
    fill(tuitionPOF=18500, paidPOF=19000)
    page.check('#checkedRule')
    advance('Costs')
    assert not page.evaluate("document.querySelector('#paidPOF').validity.valid")
    fill(paidPOF=3000)
    advance('Costs')
    fund(visaFee=550)
    fill(balance=15000, low=14500, fromDate='2026-11-30', toDate='2026-12-27', awardPOF=4000)
    assert '29,630' in page.inner_text('#pGap')
    page.check('#bankOK')
    page.check('#fundOK')
    page.select_option('#homeCode','NGN')
    fill(homeFx=1900)
    check_result('GBP 29,630.00','GBP 11,130.00')
    assert '21,147,000' in page.inner_text('#gapHome')
    assert '28 calendar days' in page.inner_text('#timing')
    assert '550.00' in page.inner_text('#calculation')
    assert 'MSc Testing' not in page.evaluate('JSON.stringify(localStorage)') and '?' not in page.url
    page.emulate_media(media='print')
    assert page.locator('#calculation').is_visible()
    assert not page.locator('.pbuttons').is_visible()
    page.emulate_media(media='screen')

    for first, last, gap in [('2026-12-01','2026-12-27',25630),
                             ('2026-10-30','2026-11-28',25630),
                             ('2026-11-02','2026-11-29',11130)]:
        page.click('#prev')
        fill(fromDate=first, toDate=last)
        page.check('#bankOK')
        check_result('GBP 29,630.00',f'GBP {gap:,.2f}')
        assert ('Cash excluded' in page.inner_text('#warning')) == (gap==25630)

    start(months=5, family=1, area='Outside London')
    assert page.input_value('#ruleRate')=='1203'
    fill(tuitionPOF=5000, paidPOF=1000, housing=2000, prepaid=1600, credit=1600,
         creditCap=1300, addDep=2500)
    page.check('#checkedRule')
    advance('Costs')
    fund(credit=1200)
    check_result('GBP 11,315.00')

    # School totals include tuition, fees, approved deductions and dependants once.
    start('United States')
    assert page.input_value('#method')=='manual'
    fund(tuitionPOF=12000, paidPOF=4000, officialTotal=25000, included=15000, housing=8200)
    fill(sponsorPOF=15000,loanPOF=11000)
    page.check('#fundOK')
    check_result('USD 25,000.00','USD 0.00')
    page.click('.trail button:first-child')
    fill(family=1)
    advance('Costs')
    assert not page.input_value('#officialTotal')
    page.select_option('#method','rule')
    fund(ruleRate=5000,insurance=650,addFees=300,prepaid=1200,addDep=4000)
    check_result('USD 24,950.00')

    start('Canada')
    assert page.input_value('#ruleRate')=='23448'
    fund(tuitionPOF=10000, paidPOF=500, travel=1052)
    check_result('CAD 34,000.00')
    assert 'past six months' in page.inner_text('#timing')
    assert 'four months' not in page.inner_text('#timing')
    # One student plus accompanying family members, outside Quebec.
    for date,amounts in [
        ('2026-08-31',[22895,28502,35040,42543,48252,54420,60589,66759,72929]),
        ('2026-09-01',[23448,29192,35888,43572,49419,55736,62054,68372,74690])
    ]:
        assert page.evaluate('''date=>Array.from({length:9}, (_,d)=>
                canadaAnnualSupport(12,'Outside Quebec',d,date))''',date) == amounts
        start('Canada',family=2,date=date)
        assert page.input_value('#ruleRate')==str(amounts[2])
        fund(tuitionPOF=9000,travel=2000)
        check_result(f'CAD {amounts[2]+11000:,.2f}')
    start('Canada',family=2,months=8)
    assert not page.input_value('#ruleRate')
    fund(tuitionPOF=9000,travel=2000,ruleRate=35000)
    check_result('CAD 46,000.00')
    start('Canada',area='Quebec')
    assert not page.locator('#ruleRate').is_visible()
    fund(tuitionPOF=7000,officialTotal=23500)
    check_result('CAD 23,500.00')
    start('Canada',date='2027-05-12')
    assert not page.input_value('#ruleRate')

    start('Germany')
    fund(tuitionPOF=1000)
    check_result('EUR 11,904.00')
    assert '12,904' in page.inner_text('#calculation')
    start('France')
    assert not page.input_value('#ruleRate')
    fund(tuitionPOF=0,ruleRate='891.80')
    check_result('EUR 10,701.60')
    start('Netherlands')
    fund(tuitionPOF=9000)
    check_result('EUR 13,569.24')
    assert '22,569.24' in page.inner_text('#calculation')
    for months, required in [(8,'6,664.00'), (9,'10,000.00')]:
        start('Ireland',months)
        fund(tuitionPOF=5000)
        check_result('EUR '+required)

    start('Poland')
    fund(tuitionPOF=2000,officialTotal=10000)
    page.select_option('#bankCode','NGN')
    fill(balance=500000,bankFx=500)
    page.select_option('#homeCode','NGN')
    page.check('#bankOK')
    check_result('PLN 10,000.00','PLN 9,000.00')
    assert '4,500,000' in page.inner_text('#gapHome')
    page.click('#prev')
    fill(balance=1000000000000,bankFx='0.00000001')
    advance('Funding')
    assert not page.evaluate("document.querySelector('#bankFx').validity.valid")

    page.click('#resetPOF')
    page.select_option('#country','Other destination')
    page.select_option('#manualCode','NGN')
    fill(applyOn='2026-12-30')
    advance('Costs')
    fill(tuitionPOF=0, officialTotal=0)
    page.check('#checkedRule')
    advance('Costs')
    page.check('#waiver')
    fund()
    check_result('NGN 0.00')
    assert not errors,errors
    print('All browser checks passed.')
    browser.close()



# Test the deployed URL and cross-origin Worker entirely through mock routes.
def check_usage_and_exports():
    from collections import Counter
    from playwright.sync_api import expect

    site = 'https://studyoverseehq-star.github.io'
    start_url = site + '/study-abroad-toolkit/'
    worker = 'https://usage.example.workers.dev'
    source = Path(__file__).with_name('index.html')
    events, unexpected, errors, beacons = [], [], [], []
    settings = {'worker': worker}
    feedback_status = 503

    def intercept(route):
        req = route.request
        if req.url == start_url:
            return route.fulfill(path=source)
        if req.url == start_url + 'usage.json':
            return route.fulfill(json=settings)
        if req.url == worker + '/event':
            cors = {'Access-Control-Allow-Origin': site}
            if req.method == 'OPTIONS':
                return route.fulfill(status=204, headers={
                    **cors, 'Access-Control-Allow-Methods': 'POST',
                    'Access-Control-Allow-Headers': 'content-type'})
            body = req.post_data or ''
            events.append((body, req.method, req.all_headers()))
            status = feedback_status if body.startswith('feedback.') else 204
            return route.fulfill(status=status, headers=cors)
        if req.url == 'https://static.cloudflareinsights.com/beacon.min.js':
            beacons.append(req.url)
        else:
            unexpected.append(req.url)
        route.abort()

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        p = browser.new_page(viewport={'width': 390, 'height': 844}, service_workers='block')
        p.set_default_timeout(8000)
        p.route('**/*', intercept)
        # Wait for fetches started by an interaction even after networkidle has fired.
        p.add_init_script('''
          const originalFetch = window.fetch
          window.inFlight = 0
          window.fetch = async (...args) => {
            window.inFlight++
            try {
              if (window.name === 'slow' && args[0] === './usage.json') {
                await new Promise(resolve => { window.releaseConfig = resolve })
              }
              return await originalFetch(...args)
            } finally { window.inFlight-- }
          }
        ''')
        p.on('pageerror', lambda err: errors.append(str(err)))
        p.on('dialog', lambda dialog: dialog.accept())

        def check_events(*expected):
            p.wait_for_function('window.inFlight === 0')
            p.wait_for_load_state('networkidle')
            assert not unexpected and not errors, (unexpected, errors)
            actual = Counter(body for body, _, _ in events)
            assert actual == Counter(expected), actual
            for _, method, headers in events:
                assert method == 'POST' and headers.get('origin') == site
                assert headers.get('content-type', '').startswith('text/plain')
                assert not {'authorization', 'cookie', 'referer'} & headers.keys()

        def report():
            p.select_option('#country', 'Canada')
            p.fill('#applyOn', '2026-10-12')
            p.fill('#college', 'Fictional College')
            p.fill('#course', 'Example Programme')
            p.click('#forwardPOF')
            p.fill('#tuitionPOF', '19876')
            p.fill('#travel', '812')
            p.check('#checkedRule')
            p.click('#forwardPOF')
            p.fill('#balance', '12345')
            p.check('#bankOK')
            p.click('#forwardPOF')
            expect(p.locator('#calculation')).to_be_visible()

        def download():
            with p.expect_download(timeout=15000) as saved:
                p.click('#downloadReport')
            assert saved.value.suggested_filename.lower().endswith('.pdf')
            pdf = saved.value.path().read_bytes()
            assert pdf.startswith(b'%PDF-') and b'%%EOF' in pdf[-128:]

        pref = 'studyoversee.optional-counts.v1'
        toggle = p.locator('#privacyChoice')

        # Fresh visitors never have to accept a prompt. No preference gets written.
        p.goto(start_url)
        expect(toggle).to_be_visible()
        expect(toggle).to_have_attribute('aria-pressed', 'true')
        assert not p.locator('#usagePrompt,#shareYes,#shareNo').count()
        check_events()
        p.click('#forwardPOF')  # A missing application date blocks the report.
        assert p.locator('#applyOn').is_visible()
        assert not any(body.startswith('complete.') for body, _, _ in events)
        report()
        p.click('#prev')
        p.click('#forwardPOF')
        download()
        expected = ['tool.funding', 'complete.CA', 'pdf']
        check_events(*expected)
        assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert 'Fictional College' not in p.evaluate('JSON.stringify(localStorage)')

        # Fresh plans count separately, but tool activity counts once per page.
        p.click('#resetPOF')
        report()
        p.click('[data-view=finder]')
        p.fill('#query', 'University')
        p.fill('#query', 'College')
        p.click('[data-view=exchange]')
        p.fill('#rate', '2.75')
        p.click('[data-view=budget]')
        p.click('#add')
        p.keyboard.press('Escape')
        p.click('[data-view=tasks]')
        p.check('#steps input >> nth=0')
        p.check('#steps input >> nth=1')
        expected.extend(['complete.CA', 'tool.finder', 'tool.exchange', 'tool.budget', 'tool.tasks'])
        check_events(*expected)

        assert p.evaluate('k => localStorage.getItem(k)', pref) is None

        # Turning off the counter works immediately and stays off across visits.
        events.clear()
        toggle.click()
        expect(toggle).to_have_attribute('aria-pressed', 'false')
        assert p.evaluate('k => localStorage.getItem(k)', pref) == 'no'
        p.click('[data-view=funding]')
        download()
        check_events()
        p.reload()
        expect(p.locator('#rateTop')).to_be_visible()
        expect(toggle).to_have_attribute('aria-pressed', 'false')
        report()
        download()
        check_events()

        # Feedback is independent of analytics, and a failed request cannot show a receipt.
        p.click('#rateTop')
        p.check('#rating input[value=partly]')
        check_events()
        p.click('#sendRating')
        expect(p.locator('#ratingStatus.failed')).to_be_visible()
        expect(p.locator('#sendRating')).to_be_enabled()
        check_events('feedback.partly')
        feedback_status = 204
        p.click('#sendRating')
        expect(p.locator('#ratingForm')).to_be_hidden()
        expect(p.locator('#rateTitle')).to_have_text('Feedback received')
        check_events('feedback.partly', 'feedback.partly')
        p.click('#closeRating')

        events.clear()
        toggle.click()
        expect(toggle).to_have_attribute('aria-pressed', 'true')
        p.click('[data-view=finder]')
        p.fill('#query', 'Example search')
        check_events('tool.finder')

        # Preferences from the earlier consent prompt are honoured.
        for value, enabled in [('no', False), ('yes', True)]:
            events.clear()
            beacons.clear()
            p.evaluate('([k,v]) => localStorage.setItem(k,v)', [pref, value])
            p.reload()
            expect(toggle).to_have_attribute('aria-pressed', str(enabled).lower())
            p.click('[data-view=finder]')
            p.fill('#query', 'Any school')
            check_events(*(['tool.finder'] if enabled else []))
            assert bool(beacons) == enabled

        # Test each browser signal independently against an existing yes preference.
        events.clear()
        p.add_init_script('''
          if (window.name === 'gpc') Object.defineProperty(navigator, 'globalPrivacyControl', {value:true})
          if (window.name === 'dnt') Object.defineProperty(navigator, 'doNotTrack', {value:'1'})
        ''')
        for signal in ('gpc', 'dnt'):
            beacons.clear()
            p.evaluate('s => {window.name = s}', signal)
            p.reload()
            expect(p.locator('#rateTop')).to_be_visible()
            expect(toggle).to_be_disabled()
            expect(toggle).to_have_attribute('aria-pressed', 'false')
            p.click('[data-view=finder]')
            p.fill('#query', 'Any school')
            check_events()
            assert not beacons, signal

        # On a slow connection keep only eligible codes until the counter is ready.
        p.evaluate("window.name = 'slow'")
        for cancel in (False, True):
            events.clear()
            p.reload()
            expect(toggle).to_have_attribute('aria-pressed', 'true')
            p.click('[data-view=finder]')
            p.fill('#query', 'Example search')
            p.fill('#query', 'Another example')
            assert not events
            if cancel:
                toggle.click()
                toggle.click()  # Don't send earlier activity on re-enabling counts.
            p.evaluate('window.releaseConfig()')
            expect(p.locator('#rateTop')).to_be_visible()
            check_events(*([] if cancel else ['tool.finder']))

        # A missing or untrusted counter must leave the calculator usable.
        p.evaluate("window.name = ''")
        settings['worker'] = 'https://example.invalid'
        p.reload(wait_until='networkidle')
        assert p.locator('#rateTop').is_hidden() and p.locator('#publicFeedback').is_visible()
        report()
        check_events()
        browser.close()
    print('Automatic counts, privacy, feedback and PDF checks passed.')


check_usage_and_exports()
