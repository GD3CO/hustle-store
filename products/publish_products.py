import os,subprocess,shutil,sys
from pathlib import Path
os.environ["PATH"]="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:"+os.environ.get("PATH","")
os.environ["GIT_TERMINAL_PROMPT"]="0"
D=Path.home()/"trade_ai/senate/staged/gb1148"
src=D/"webproducts"
def run(args,cwd):
 p=subprocess.run(args,cwd=str(cwd),capture_output=True,text=True)
 if p.returncode: raise RuntimeError(" ".join(args[:3])+": "+p.stderr[-1000:])
 return p.stdout.strip()
for name in ["hustle-store","gd3co-site"]:
 try:
  p=D/"work"/name
  run(["git","pull","--ff-only"],p)
  dest=p/("products" if name=="hustle-store" else "public/products")
  dest.mkdir(parents=True,exist_ok=True)
  page=(src/"index.html").read_text()
  back='<a href="../">Back to Hustle\'s store</a>' if name=="hustle-store" else '<a href="/">Back to GD3</a>'
  page=page.replace("</main>","<p>"+back+"</p></main>")
  for f in src.iterdir():
   if f.is_file() and f.name!="index.html":shutil.copy2(f,dest/f.name)
  (dest/"index.html").write_text(page)
  if name=="hustle-store":
   f=p/"index.html";t=f.read_text()
   if 'id="gd3-product-picks"' not in t:
    t=t.replace("</section>\n","</section>\n<p id=\"gd3-product-picks\"><a href=\"products/\">GD3 product picks on eBay</a></p>\n",1)
    f.write_text(t)
   changed=["products","index.html"]
  else:
   f=p/"src/pages/audit.astro";t=f.read_text()
   if 'id="gd3-product-picks"' not in t:
    t=t.replace("</main>",'  <section id="gd3-product-picks" class="px-4 py-6 text-center"><a class="font-semibold text-primary underline" href="/products/">See GD3 product picks on eBay</a></section>\n    </main>',1)
    f.write_text(t)
   changed=["public/products","src/pages/audit.astro"]
  run(["git","add","--"]+changed,p)
  run(["git","commit","-m","Publish GD3 product picks"],p)
  run(["git","push","origin","HEAD:main"],p)
  print(name,"pushed",run(["git","rev-parse","--short","HEAD"],p))
 except Exception as e:
  print(name,"ERROR",e)
