from django.http import HttpRequest, HttpResponse


def ping(request: HttpRequest) -> HttpResponse:
        """Health check endpoint that returns a simple status message.

            Args:
                    request: The incoming HTTP request object.

                        Returns:
                                An HttpResponse confirming the service is running.
                                    """
        return HttpResponse("MintCastIQ is running.")
