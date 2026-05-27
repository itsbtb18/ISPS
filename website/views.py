from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def render_page(request, template_name, title):
    return render(request, template_name, {"title": title})


def important_dates(request):
    return render_page(request, "pages/important_dates.html", "Important Dates")


def main_track(request):
    return render_page(request, "pages/call_for_papers/main-track.html", "Main Track")


def track1(request):
    return render_page(request, "pages/call_for_papers/track1.html", "Track 1")


def track2(request):
    return render_page(request, "pages/call_for_papers/track2.html", "Track 2")


def track3(request):
    return render_page(request, "pages/call_for_papers/track3.html", "Track 3")


def track4(request):
    return render_page(request, "pages/call_for_papers/track4.html", "Track 4")


def track5(request):
    return render_page(request, "pages/call_for_papers/track5.html", "Track 5")


def track6(request):
    return render_page(request, "pages/call_for_papers/track6.html", "Track 6")


def conference_program(request):
    return render_page(
        request, "pages/program/conference_program.html", "Conference Program"
    )


def keynote_speakers(request):
    return render_page(
        request, "pages/program/keynote_speakers.html", "Keynote Speakers"
    )


def conference_events(request):
    return render_page(
        request, "pages/program/conference_events.html", "Conference Events"
    )


def submission_guidelines(request):
    return render_page(
        request, "pages/for_authors/submission_guidelines.html", "Submission Guidelines"
    )


def conference_proceeding(request):
    return render_page(
        request, "pages/for_authors/conference_proceeding.html", "Conference Proceeding"
    )


def camera_ready_paper_submission(request):
    return render_page(
        request,
        "pages/for_authors/camera_ready_paper_submission.html",
        "Camera Ready Paper Submission",
    )


def conference_chairs(request):
    return render_page(request, "pages/organization/chairs.html", "Conference Chairs")


def program_committee(request):
    return render_page(
        request, "pages/organization/program_committee.html", "Program Committee"
    )


def organizing_committee(request):
    return render_page(
        request, "pages/organization/organizing_committee.html", "Organizing Committee"
    )


def previous_editions(request):
    return render_page(
        request, "pages/organization/previous_editions.html", "Previous Editions"
    )


def payment(request):
    return render_page(request, "pages/registration/payment.html", "Payment")


def registration_fees(request):
    return render_page(
        request, "pages/registration/registration_fees.html", "Registration Fees"
    )


def venue_and_hotels(request):
    return render_page(request, "pages/attending/venue_hotels.html", "Venue and Hotels")


def about_the_region(request):
    return render_page(request, "pages/attending/about_region.html", "About the Region")


def visa_information(request):
    return render_page(
        request, "pages/attending/visa_information.html", "Visa Information"
    )


def institutional_sponsors(request):
    return render_page(
        request, "pages/sponsors/institutional.html", "Institutional Sponsors"
    )


def industrial_sponsors(request):
    return render_page(request, "pages/sponsors/industrial.html", "Industrial Sponsors")
