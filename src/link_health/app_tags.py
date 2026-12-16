from pydoover.tags import Tag, Tags

from .health import STATUS_COLOURS, STATUS_LABELS, STATUS_UNKNOWN

WARNING_DEFAULT_MESSAGE = "Remote node needs attention"


class LinkHealthTags(Tags):
    # online / late / offline / unknown (never heard)
    status = Tag("string", default=STATUS_UNKNOWN)
    status_label = Tag("string", default=STATUS_LABELS[STATUS_UNKNOWN])
    status_colour = Tag("string", default=STATUS_COLOURS[STATUS_UNKNOWN])
    # epoch milliseconds of the node's last report
    last_heard_ts = Tag("number", default=None)

    battery_v = Tag("number", default=None, live=True)
    # normal / low / high; None until a voltage arrives
    battery_state = Tag("string", default=None)
    battery_colour = Tag("string", default=None)

    link_success_pct = Tag("number", default=None, live=True)
    link_success_24h_pct = Tag("number", default=None)
    # good / fair / poor; None until a link reading arrives
    link_quality = Tag("string", default=None)

    retries = Tag("number", default=None)
    rssi = Tag("number", default=None, live=True)
    snr = Tag("number", default=None)
    route = Tag("string", default=None)

    # Internal state carried between invocations (each is a fresh instance).
    # Hourly [bucket_start_ms, success, attempts] rows for the 24 h average.
    link_samples = Tag("array", default=None)
    last_counters = Tag("array", default=None)
    # Point ids of the inputs that have ever delivered a value.
    seen_points = Tag("array", default=None)

    # The inputs this app reads and their message paths, for the edge bridge:
    # {"version": 1, "points": [{"id", "label", "kind", "path", "auto"}]}.
    io_points = Tag("object", default=None)

    # Hide what the node does not report: an input given a path is shown from
    # the start, an automatic one once a value has arrived for it.
    battery_hidden = Tag("boolean", default=True)
    link_hidden = Tag("boolean", default=True)
    retries_hidden = Tag("boolean", default=True)
    rssi_hidden = Tag("boolean", default=True)
    snr_hidden = Tag("boolean", default=True)
    route_hidden = Tag("boolean", default=True)

    # Drive the warning indicator; the UI schema is published once, so its
    # visibility and text are bound to tags.
    warning_hidden = Tag("boolean", default=True)
    warning_message = Tag("string", default=WARNING_DEFAULT_MESSAGE)
