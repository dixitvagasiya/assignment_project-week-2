def site_info(request):
    """Site name and contact details shared by every template.

    Replace the contact values with the real ones before going live.
    """
    return {
        "SITE_NAME": "Class Assignment Help",
        "CONTACT_EMAIL": "support@example.com",
        "CONTACT_PHONE": "+91 00000 00000",
    }
