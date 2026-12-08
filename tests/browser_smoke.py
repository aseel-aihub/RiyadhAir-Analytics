from playwright.sync_api import sync_playwright
from pathlib import Path
import math,json,os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'),headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((root/"dashboard.html").read_text(),wait_until="load");page.wait_for_selector('#purchase .main-svg');page.wait_for_timeout(300)
 print('overview',page.locator('.kpi .value').all_text_contents());page.screenshot(path=str(root/'assets/dashboard-preview.png'),full_page=True)
 actual=page.evaluate('analyticsTest.metrics(DASHBOARD_DATA.joined_dataset)');ref=page.evaluate('DASHBOARD_DATA.reference.overall');assert all(math.isclose(actual[k],ref[k],rel_tol=1e-10) for k in actual)
 for k in ['ticket_purchases','satisfaction']:
  assert math.isclose(page.evaluate('(k)=>analyticsTest.pearson(DASHBOARD_DATA.joined_dataset,k)',k),page.evaluate('(k)=>DASHBOARD_DATA.reference.correlations[k]',k),rel_tol=1e-10)
 page.locator('#cities input[value=Jeddah]').uncheck();page.wait_for_timeout(200);assert '21,900' in page.locator('.kpi .value').first.inner_text();page.select_option('#start','2025-02-03');page.wait_for_timeout(200);assert page.locator('#scope').inner_text()=='4 cities · 32 city-weeks';page.click('#reset');page.wait_for_timeout(200)
 # Select a destination by clicking a ranking bar.
 page.locator('#purchase .barlayer .point path').last.click(force=True);page.wait_for_timeout(300);assert page.locator('#scope').inner_text().startswith('1 cities')
 page.click('#reset');page.wait_for_timeout(200)
 # Export a real chart PNG.
 with page.expect_download() as png: page.evaluate('Plotly.downloadImage(document.getElementById("purchase"), {format: "png", filename: "ticket_purchases"})')
 assert png.value.suggested_filename.endswith('.png')
 with page.expect_download() as dl: page.click('#download')
 assert dl.value.suggested_filename=='riyadh_air_filtered.csv'
 for name,id in [('pricing','scatter'),('tourism','trend'),('experience','complaint-rank'),('advanced','aggregate'),('quality','quality-chart')]:
  page.locator(f'nav a[data-page={name}]').click();page.wait_for_selector(f'#{id} .main-svg');page.wait_for_timeout(150);print(name,'charts',page.locator('.js-plotly-plot').count())
  if name=='pricing':
   page.select_option('#relationship','satisfaction');page.wait_for_timeout(150);assert '+0.510' in page.locator('#relation-note').inner_text() or '0.510' in page.locator('#relation-note').inner_text();page.locator('#alpha').fill('0.3');page.wait_for_timeout(100);assert page.evaluate('document.getElementById("scatter").data[0].marker.opacity')==.3;page.screenshot(path=str(root/'assets/pricing-preview.png'),full_page=True)
  if name=='tourism':
   assert page.evaluate('document.getElementById("trend").layout.yaxis.range[1]')==9000
   page.select_option('#history-year','2024');page.wait_for_timeout(150);assert page.evaluate('document.getElementById("years").data.length')==1;page.select_option('#history-year','all');page.wait_for_timeout(150)
   page.select_option('#trend-mode','free');page.wait_for_timeout(150);assert page.evaluate('document.getElementById("trend").layout.yaxis3.range[1]')!=9000
   page.select_option('#trend-mode','combined');page.wait_for_timeout(150);page.select_option('#season-mode','baseline');page.wait_for_timeout(150);page.screenshot(path=str(root/'assets/tourism-preview.png'),full_page=True)
  if name=='experience':
   page.select_option('#complaint-mode','complaints');page.wait_for_timeout(150);assert max(page.evaluate('document.getElementById("complaint-rank").data[0].x'))==132
  if name=='advanced':
   assert '4.19' in page.locator('#reversal-stats').inner_text();page.select_option('#aggregate-mode','satisfaction');page.wait_for_timeout(150)
 page.click('#theme');assert page.locator('body').evaluate('(el)=>el.classList.contains("dark")');page.locator('nav a[data-page=overview]').click();page.wait_for_selector('#purchase .main-svg');page.screenshot(path=str(root/'assets/dark-preview.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(400);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.screenshot(path=str(root/'assets/mobile-preview.png'),full_page=True)
 page.locator('nav a[data-page=tourism]').click();page.wait_for_selector('#trend .main-svg');page.select_option('#trend-mode','shared');page.wait_for_timeout(350);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 page.locator('nav a[data-page=overview]').click();page.wait_for_selector('#purchase .main-svg');
 for box in page.locator('#cities input').all(): box.uncheck();page.wait_for_timeout(80)
 assert page.locator('#scope').inner_text()=='0 cities · 0 city-weeks'
 assert page.locator('#purchase .empty').count()==1
 page.click('#reset');page.wait_for_selector('#purchase .main-svg')
 print('JS errors',errors);assert not errors
 b.close()
print('Browser checks passed')
