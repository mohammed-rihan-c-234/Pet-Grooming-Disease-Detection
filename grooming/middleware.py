from django.utils.cache import add_never_cache_headers


class NoCacheAuthenticatedMiddleware:
    """
    Prevent cached authenticated pages from being shown after logout via browser back.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.user.is_authenticated:
            add_never_cache_headers(response)
        return response
