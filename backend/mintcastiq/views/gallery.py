import os
from typing import Optional

from django.conf import settings
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.template.response import TemplateResponse
from django.core.files.storage import FileSystemStorage

UPLOAD_DIR: str = os.path.join(settings.MEDIA_ROOT, "cards")


def gallery(request: HttpRequest) -> TemplateResponse:
        """Handle card image gallery display and upload.

            Renders the gallery page showing all uploaded card images.
                On POST, accepts up to 12 image files and saves them to the
                    upload directory.

                        Args:
                                request: The incoming HTTP request object.

                                    Returns:
                                            A TemplateResponse rendering the gallery/index.html template
                                                    with the list of uploaded images and any error message.
                                                        """
        os.makedirs(UPLOAD_DIR, exist_ok=True)

    error: Optional[str] = None

    if request.method == "POST":
                files = request.FILES.getlist("images")

        if not files:
                        error = "Please select at least one image."
elif len(files) > 12:
                error = "You can upload up to 12 images at a time."
else:
                fs = FileSystemStorage(location=UPLOAD_DIR)
                for f in files:
                                    fs.save(f.name, f)

        images = sorted(os.listdir(UPLOAD_DIR))

    return render(request, "gallery/index.html", {
                "images": images,
                "error": error,
    })
