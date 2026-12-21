"""Human-discoverable entry point for the public demonstration."""

from deskcore.http_api import Endpoint, allowed


class handler(Endpoint):
    route = "index"

    def do_GET(self):
        if not allowed(self.client(), "read"):
            return self.reply(429, {"error": "Wait one minute"})
        self.reply(
            200,
            {
                "application": "SeriesWeave Ultimate",
                "access": "Guest demonstration",
                "ai": "Recorded only",
                "statistics": "Live calculations on saved ONS and ABS releases",
                "GET": ["/api/health", "/api/ready"],
                "POST": "/api/desk",
                "workbench": "/",
            },
        )

    do_HEAD = do_GET
