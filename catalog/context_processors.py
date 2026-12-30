
from .models import Category, Tool


def dashboard_statistics(request):
    if not request.path.startswith('/admin/'):
        return {}

    return {
        'total_tools': Tool.objects.count(),
        'total_categories': Category.objects.count(),
        'featured_tools_count': Tool.objects.filter(
            is_featured=True
        ).count(),
    }
