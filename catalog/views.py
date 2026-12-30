
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Category, Tool


def home(request):
    categories = Category.objects.all()
    featured_tools = Tool.objects.filter(is_featured=True)

    recent_slugs = request.session.get('recent_tools', [])
    recent_tools = Tool.objects.filter(slug__in=recent_slugs)

    recent_map = {tool.slug: tool for tool in recent_tools}
    recent_tools = [
        recent_map[slug] for slug in recent_slugs
        if slug in recent_map
    ]

    return render(request, 'catalog/index.html', {
        'categories': categories,
        'featured_tools': featured_tools,
        'recent_tools': recent_tools,
    })


def explore(request):
    tools = Tool.objects.select_related('category').all()
    categories = Category.objects.all()

    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    sort = request.GET.get('sort', 'name')

    if query:
        tools = tools.filter(
            Q(name__icontains=query) |
            Q(short_description__icontains=query) |
            Q(what_is_it__icontains=query)
        )

    if category_slug:
        tools = tools.filter(category__slug=category_slug)

    if sort == 'newest':
        tools = tools.order_by('-created_at')
    elif sort == 'name':
        tools = tools.order_by('name')

    recent_slugs = request.session.get('recent_tools', [])
    recent_tools = Tool.objects.filter(slug__in=recent_slugs)

    recent_map = {tool.slug: tool for tool in recent_tools}
    recent_tools = [
        recent_map[slug] for slug in recent_slugs
        if slug in recent_map
    ]

    return render(request, 'catalog/explore.html', {
        'tools': tools,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
        'sort': sort,
        'recent_tools': recent_tools,
    })


def tool_detail(request, slug):
    tool = get_object_or_404(
        Tool.objects.select_related('category'),
        slug=slug
    )

    recent_slugs = request.session.get('recent_tools', [])

    if slug in recent_slugs:
        recent_slugs.remove(slug)

    recent_slugs.insert(0, slug)

    request.session['recent_tools'] = recent_slugs[:5]

    return render(request, 'catalog/tool_detail.html', {
        'tool': tool,
    })


def compare_toggle(request):
    if request.method == 'POST':
        slug = request.POST.get('slug')
        tool = get_object_or_404(Tool, slug=slug)

        compare_slugs = request.session.get('compare_tools', [])

        if slug in compare_slugs:
            compare_slugs.remove(slug)
        elif len(compare_slugs) < 3:
            compare_slugs.append(slug)

        request.session['compare_tools'] = compare_slugs

    return redirect('compare')


def compare(request):
    compare_slugs = request.session.get('compare_tools', [])

    found_tools = Tool.objects.filter(slug__in=compare_slugs)

    tool_map = {tool.slug: tool for tool in found_tools}

    compare_tools = [
        tool_map[slug] for slug in compare_slugs
        if slug in tool_map
    ]

    return render(request, 'catalog/compare.html', {
        'compare_tools': compare_tools,
    })
