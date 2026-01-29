from django.shortcuts import render
from django.http import HttpResponse, Http404
import random
from mysite.models import Product

# Create your views here.

def index(request):
    quotes = [
        "生命不會因為我們的等待而改變，但我們可以把握當下，讓生命更有意義。",
        "成功不是終點，失敗也不是終結，最重要的是持續前進的勇氣。",
        "每一天都是一個新的開始，讓我們用積極的態度迎接挑戰。",
        "真正的快樂來自於內心的平靜與滿足，而非外在的物質享受。",
        "學習是一輩子的旅程，保持好奇心，讓自己不斷成長。"
    ]
    quote = random.choice(quotes)
    return render(request, 'index.html', locals())

def about(request):
    return render(request, "about.html")

def listing(request):
    all_products = Product.objects.all()
    return render(request, "list.html", locals())
#     html = '''
# <!DOCTYPE html>
# <html>
#     <head>
#         <meta charset="UTF-8">
#         <title>青菜樂園</title>
#     </head>

#     <body>
#         <h2>
#             以下是本場的商品列表
#         </h2>
#         <hr />
#         <table width=400 border=1 bgcolor="#ccffcc">
#             {}
#         </table>
#     </body>
# </html>
# '''
#     products = Product.objects.all()
#     tags = '<tr><td>品名</td><td>售價</td><td>庫存量</td></tr>'
#     for p in products:
#         tags = tags + '<tr><td>{}</td>'.format(p.name)
#         tags = tags + '<td>{}</td>'.format(p.price)
#         tags = tags + '<td>{}</td></tr>'.format(p.qty)

#     return HttpResponse(html.format(tags))

def disp_detail(request, sku):
    try:
        p = Product.objects.get(sku=sku)
    except Product.DoesNotExist:
        raise Http404("找不到指定的品項編號")
    return render(request, 'disp.html', locals())
#     html = '''
# <!DOCTYPE html>
# <html>
#     <head>
#         <meta charset="UTF-8" />
#         <title>{}</title>
#     </head>
#     <body>
#         <h2>{}</h2>
#         <hr />
#         <table width=400 border=1 bgcolor="#ccffcc">
#             {}
#         </table>
#         <a href='/list'>回商品列表</a>
#     </body>
# </html>
# '''
#     try:
#         p = Product.objects.get(sku=sku)
#     except Product.DoesNotExist:
#         raise Http404("找不到指定的品項編號")
#     tags = '<tr><td>品項編號</td><td>{}</td></tr>'.format(p.sku)
#     tags = tags + '<tr><td>品項名稱</td><td>{}</td></tr>'.format(p.name)
#     tags = tags + '<tr><td>二手售價</td><td>{}</td></tr>'.format(p.price)
#     tags = tags + '<tr><td>庫存數量</td><td>{}</td></tr>'.format(p.qty)
#     return HttpResponse(html.format(p.name, p.name, tags))