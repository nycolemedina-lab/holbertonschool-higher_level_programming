import logging
import os

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

PLACEHOLDERS = ("name", "event_title", "event_date", "event_location")


def generate_invitations(template, attendees):
    """Generate personalized invitation files from a template and attendee list."""
    if not isinstance(template, str):
        logging.error(
            "Invalid template type: expected str, got %s.",
            type(template).__name__,
        )
        return

    if not isinstance(attendees, list) or not all(
        isinstance(item, dict) for item in attendees
    ):
        logging.error(
            "Invalid attendees type: expected list of dict, got %s.",
            type(attendees).__name__,
        )
        return

    if template == "":
        logging.error("Template is empty, no output files generated.")
        return

    if len(attendees) == 0:
        logging.info("No data provided, no output files generated.")
        return

    for index, attendee in enumerate(attendees, start=1):
        rendered = template
        for key in PLACEHOLDERS:
            raw_value = attendee.get(key)
            value = "N/A" if raw_value is None or str(raw_value).strip() == "" else str(raw_value)
            rendered = rendered.replace(f"{{{key}}}", value)

        filename = f"output_{index}.txt"
        if os.path.exists(filename):
            logging.warning("File %s already exists and will be overwritten.", filename)

        try:
            with open(filename, "w", encoding="utf-8") as output_file:
                output_file.write(rendered)
            logging.info("Generated %s", filename)
        except OSError as exc:
            logging.error("Failed to write %s: %s", filename, exc)
