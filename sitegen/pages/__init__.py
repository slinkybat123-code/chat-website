"""One module per page. build_all() calls each builder in ALL."""
from . import home, notfound, press, privacy, terms, thanks

ALL = [home.build, privacy.build, terms.build, press.build, thanks.build_thanks, thanks.build_confirmed, notfound.build]
