from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("important-dates/", views.important_dates, name="important_dates"),
    path("call-for-papers/main-track/", views.main_track, name="main_track"),
    path("call-for-papers/track1/", views.track1, name="track1"),
    path("call-for-papers/track2/", views.track2, name="track2"),
    path("call-for-papers/track3/", views.track3, name="track3"),
    path("call-for-papers/track4/", views.track4, name="track4"),
    path("call-for-papers/track5/", views.track5, name="track5"),
    path("call-for-papers/track6/", views.track6, name="track6"),
    path(
        "program/conference-program/",
        views.conference_program,
        name="conference_program",
    ),
    path("program/keynote-speakers/", views.keynote_speakers, name="keynote_speakers"),
    path(
        "program/conference-events/", views.conference_events, name="conference_events"
    ),
    path(
        "for-authors/submission-guidelines/",
        views.submission_guidelines,
        name="submission_guidelines",
    ),
    path(
        "for-authors/conference-proceeding/",
        views.conference_proceeding,
        name="conference_proceeding",
    ),
    path(
        "for-authors/camera-ready-paper-submission/",
        views.camera_ready_paper_submission,
        name="camera_ready_paper_submission",
    ),
    path(
        "organization/conference-chairs/",
        views.conference_chairs,
        name="conference_chairs",
    ),
    path(
        "organization/program-committee/",
        views.program_committee,
        name="program_committee",
    ),
    path(
        "organization/organizing-committee/",
        views.organizing_committee,
        name="organizing_committee",
    ),
    path(
        "organization/previous-editions/",
        views.previous_editions,
        name="previous_editions",
    ),
    path("registration/payment/", views.payment, name="payment"),
    path(
        "registration/registration-fees/",
        views.registration_fees,
        name="registration_fees",
    ),
    path(
        "attending/venue-and-hotels/", views.venue_and_hotels, name="venue_and_hotels"
    ),
    path(
        "attending/about-the-region/", views.about_the_region, name="about_the_region"
    ),
    path(
        "attending/visa-information/", views.visa_information, name="visa_information"
    ),
    path(
        "sponsors/institutional-sponsors/",
        views.institutional_sponsors,
        name="institutional_sponsors",
    ),
    path(
        "sponsors/industrial-sponsors/",
        views.industrial_sponsors,
        name="industrial_sponsors",
    ),
]
