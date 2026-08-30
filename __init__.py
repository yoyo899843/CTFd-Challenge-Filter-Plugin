import os

from CTFd.plugins import (
    override_template,
    register_plugin_assets_directory,
    register_plugin_stylesheet,
)

# The actual folder name this plugin is installed under (e.g. CTFd/plugins/<PLUGIN_NAME>)
# can vary depending on how it was downloaded/unzipped, so it's derived at runtime
# instead of being hardcoded, and used anywhere CTFd needs the on-disk plugin path
# (templates, assets).
PLUGIN_NAME = os.path.basename(os.path.dirname(os.path.abspath(__file__)))


def load(app):
    register_plugin_assets_directory(
        app, base_path="/plugins/{}/assets/".format(PLUGIN_NAME)
    )
    register_plugin_stylesheet(
        "/plugins/{}/assets/challenge-filter.css".format(PLUGIN_NAME)
    )

    template_path = os.path.join(
        os.path.dirname(__file__), "templates", "challenges_override.html"
    )
    with open(template_path, encoding="utf-8") as f:
        override_template("challenges.html", f.read())
