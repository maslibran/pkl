from home.models import News
from django.urls import resolve

def breadcrumbs(request):
    """
    Simple breadcrumb context processor.
    Returns a list of dicts with 'name' and 'url'.
    """
    path = request.path.strip("/").split("/")
    crumbs = []
    url = "/"

    for i, segment in enumerate(path):
        if not segment:
            continue

        url += segment + "/"

        # Special case: news detail page (/news/<id>/)
        if i > 0 and path[0] == "news":
            try:
                news_item = News.objects.get(id=segment)
                crumbs.append({
                    "name": news_item.title,   # ✅ show title instead of ID
                    "url": url               # last crumb has no link
                })
                break  # stop after adding title
            except News.DoesNotExist:
                crumbs.append({"name": segment, "url": url})
        else:
            # default capitalized label
            crumbs.append({"name": segment.capitalize(), "url": url})

    return {"breadcrumbs": crumbs}