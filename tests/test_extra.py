# "10 soru daha" after the day's list, and topic practice not using up the daily list.
import subprocess,time,sys,os
from playwright.sync_api import sync_playwright
SP=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,"-m","http.server","8812","--bind","127.0.0.1"],cwd=SP+"/docs",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
errs=[]
SEED="""()=>new Promise(r=>{const D=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
 localStorage.setItem('yd_settings',JSON.stringify({grade:7,maxPerDay:3,masterAfter:2}));['repairV10','schedV15','sheetFixV18'].forEach(k=>localStorage.setItem('yd_'+k,'1'));localStorage.setItem('yd_masterRule','2');
 const q=indexedDB.open('yanlis-defterim',1);q.onupgradeneeded=()=>{const d=q.result;d.createObjectStore('mistakes',{keyPath:'id'});d.createObjectStore('photos')};
 q.onsuccess=()=>{const t=q.result.transaction('mistakes','readwrite');const s=t.objectStore('mistakes');
  for(let k=1;k<=16;k++)s.put({id:'n'+k,subject:'mat',grade:7,topic:'Oranlar',note:'soru '+k,correct:'C',date:D(-5),createdAt:k,stage:0,next:D(0),reviews:0,mastered:false});
  t.oncomplete=()=>r()}})"""
def hero(pg):return pg.inner_text(".hero").replace("\n"," | ")[:150]
def solve(pg,n):
  for k in range(n):
    pg.click("#review button:has-text('cevabı göster')");pg.click("#review button:has-text('Doğru çözdüm')");pg.wait_for_timeout(250)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
    pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto("http://127.0.0.1:8812/");pg.evaluate(SEED);pg.reload();pg.wait_for_selector(".hero");pg.wait_for_timeout(600)
    print("1",hero(pg))
    pg.click(".hero button:has-text('Tekrara başla')");solve(pg,3);pg.go_back();pg.wait_for_selector("#review",state="hidden");pg.wait_for_timeout(300)
    print("2 after 3:",hero(pg));pg.screenshot(path=SP+"/tests/out/extra-hero.png")
    pg.click(".hero button:has-text('soru daha çöz')");pg.wait_for_selector("#review:not([hidden])");pg.wait_for_timeout(300)
    print("3 review opened:",pg.inner_text("#review .screen-top").replace("\n"," "))
    solve(pg,10);pg.wait_for_timeout(300);pg.go_back();pg.wait_for_selector("#review",state="hidden");pg.wait_for_timeout(300)
    print("4 after extra:",hero(pg))
    # topic practice: Defter -> Oranlar -> Şimdi çöz
    pg.click(".tab[data-v=defter]");pg.wait_for_timeout(300)
    pg.locator("#v-defter button:has-text('Matematik')").first.click();pg.wait_for_timeout(300)
    pg.select_option("#f-topic",index=1);pg.wait_for_timeout(300)
    pg.click("button:has-text('Şimdi çöz')");pg.wait_for_selector("#review:not([hidden])")
    print("5 practice:",pg.inner_text("#review .screen-top").replace("\n"," "))
    solve(pg,3);pg.go_back();pg.wait_for_selector("#review",state="hidden");pg.click(".tab[data-v=home]");pg.wait_for_timeout(400)
    print("6 home after practicing 3 (expect still 13 done, 3 waiting offer):",hero(pg))
    b.close()
finally: srv.terminate()
print("errors:",errs)
