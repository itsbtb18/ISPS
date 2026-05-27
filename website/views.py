from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def format_page_title(page_name):
    parts = []
    for part in page_name.strip("/").split("/"):
        cleaned = part.replace("-", " ").replace("_", " ").strip()
        if cleaned:
            parts.append(cleaned.title())
    return " / ".join(parts) if parts else "ISPS 2027"


def static_page(request, page_name):
    title = format_page_title(page_name)
    return render(
        request,
        "page_generic.html",
        {
            "title": title,
            "page_name": page_name,
        },
    )
