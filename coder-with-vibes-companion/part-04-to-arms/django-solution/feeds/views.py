"""Views for the research-digest tool.

Server-rendered Django templates, enhanced with HTMX for the one
interaction that benefits from it (adding a feed without a full page
reload). This is the direct architectural contrast with Chapter 21's
client-side React app: there is no separate client-side state to keep in
sync here, the server renders HTML, HTMX swaps a fragment of it into the
page, and the page's DOM is the only state that exists.
"""

from django.shortcuts import get_object_or_404, redirect, render

from .models import Feed


def feed_list(request):
    """The main page: every registered feed, plus the add-feed form."""
    feeds = Feed.objects.all()
    return render(request, "feeds/feed_list.html", {"feeds": feeds})


def add_feed(request):
    """Create a feed from the form, HTMX fragment swap on success.

    A normal (non-HTMX) POST falls back to a full-page redirect, so the
    page works even with JavaScript disabled, HTMX only makes the same
    endpoint faster to use, it does not gate the functionality on it.
    """
    if request.method != "POST":
        return redirect("feed_list")

    name = request.POST.get("name", "").strip()
    url = request.POST.get("url", "").strip()
    error = None

    if not name or not url:
        error = "Both a name and a URL are required."
    else:
        feed, created = Feed.objects.get_or_create(url=url, defaults={"name": name})
        if not created:
            error = "That feed URL is already registered."

    feeds = Feed.objects.all()

    if request.headers.get("HX-Request"):
        return render(
            request,
            "feeds/partials/feed_list_fragment.html",
            {"feeds": feeds, "error": error},
        )

    return redirect("feed_list")


def feed_items(request, feed_id):
    """Items pulled from one feed, most recently fetched first."""
    feed = get_object_or_404(Feed, id=feed_id)
    items = feed.items.all()
    return render(request, "feeds/feed_items.html", {"feed": feed, "items": items})
