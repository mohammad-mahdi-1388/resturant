from django.core.paginator import Paginator

def pageing(request,blogs):
    page=Paginator(blogs,4)
    page_Number=request.GET.get('page')
    page_Objs=page.get_page(page_Number)
    return page_Objs