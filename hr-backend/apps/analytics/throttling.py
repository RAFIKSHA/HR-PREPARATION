from rest_framework.throttling import AnonRateThrottle


class SearchRateThrottle(AnonRateThrottle):
    scope = "search"
    rate = "30/minute"


class PageViewRateThrottle(AnonRateThrottle):
    scope = "pageview"
    rate = "120/minute"
