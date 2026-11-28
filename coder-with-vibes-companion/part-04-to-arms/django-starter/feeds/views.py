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

    TODO (Chapter 22 DRILL): implement this view. It should:

    1. Reject anything that isn't a POST (redirect to `feed_list` is
       enough, no need for a hard 405 here).
    2. Read `name` and `url` from request.POST, validate both are
       present, and check the URL isn't already registered (Feed.url is
       unique, so Feed.objects.get_or_create(url=url, ...) tells you
       whether it already existed).
    3. Create the Feed if valid, or set an `error` message string if not.
    4. If the request is an HTMX request, check the `HX-Request` header
       via `request.headers.get("HX-Request")`, and if so re-render just
       `feeds/partials/feed_list_fragment.html` with the current feed
       list and any error, so HTMX can swap it into the page in place.
    5. Otherwise (a normal form POST, no JavaScript), redirect back to
       `feed_list` so the page still works without HTMX.

    The template already wires the form up with `hx-post`, `hx-target`,
    and `hx-swap`, see feeds/templates/feeds/feed_list.html. Nothing on
    the frontend needs to change, this view is the missing piece.
    """
    if request.method != "POST":
        return redirect("feed_list")
    raise NotImplementedError("add_feed is a stub. See the TODO above.")


def feed_items(request, feed_id):
    """Items pulled from one feed, most recently fetched first."""
    feed = get_object_or_404(Feed, id=feed_id)
    items = feed.items.all()
    return render(request, "feeds/feed_items.html", {"feed": feed, "items": items})
