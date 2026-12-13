"""Flask routes. Each route reads the form, calls one component, and renders a page."""
from datetime import date, timedelta

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for

from app import allergens
from app.intake import GuestNote
from app.models import REQUEST_TYPES
from app.review import ConfirmationError
from app.web import DEMO_STAFF

bp = Blueprint("web", __name__)

# The fields reception can type for each request type (used by the add and edit forms).
FIELDS = {
    "allergy": ["person", "allergens", "kind", "severity", "avoid"],
    "celebration": ["occasion", "date", "service", "request", "message"],
    "complaint": ["about", "issue", "when"],
    "picnic": ["people", "date", "pickup_time", "preferences"],
}
ALLERGEN_CHOICES = list(allergens.EU_ALLERGENS) + list(allergens.AMBIGUOUS)


def details_from_form(request_type: str, form) -> dict:
    """Read the fields for one request type from a submitted form."""
    prefix = request_type + "-"
    details = {}
    for field in FIELDS[request_type]:
        if field == "allergens":
            details["allergens"] = [a for a in form.getlist(prefix + "allergens") if a in ALLERGEN_CHOICES]
            continue
        value = form.get(prefix + field, "").strip()
        if field == "people" and value.isdigit():
            details[field] = int(value)
        elif value:
            details[field] = value
    if request_type == "allergy":
        details.setdefault("kind", "allergy")
        details.setdefault("meals", "all")
    return details


def services():
    return current_app.extensions["services"]


@bp.app_template_filter("allergen")
def allergen_label(code):
    return allergens.label(code)


@bp.route("/")
def home():
    return redirect(url_for("web.new_note"))


@bp.route("/note", methods=["GET", "POST"])
def new_note():
    s = services()
    if request.method == "POST":
        form = request.form
        try:
            note = GuestNote(guest_name=form["guest_name"].strip(), room=form["room"].strip(),
                             stay_start=date.fromisoformat(form["stay_start"]),
                             stay_end=date.fromisoformat(form["stay_end"]),
                             text=form["note_text"].strip())
        except (KeyError, ValueError):
            flash("Fill in the guest name, room, stay dates and note.")
            return render_template("note.html", form=form, examples=s.examples)
        if not (note.guest_name and note.room and note.text):
            flash("Fill in the guest name, room, stay dates and note.")
            return render_template("note.html", form=form, examples=s.examples)
        if note.stay_end < note.stay_start:
            flash("The stay end date is before the start date.")
            return render_template("note.html", form=form, examples=s.examples)

        note_id = s.intake.submit_note(note)
        return redirect(url_for("web.review", note_id=note_id))

    form = {}
    example = request.args.get("example", type=int)
    if example is not None and 0 <= example < len(s.examples):
        e = s.examples[example]
        form = {"guest_name": e["guest_name"], "room": e["room"], "stay_start": e["stay_start"],
                "stay_end": e["stay_end"], "note_text": e["note_text"]}
    return render_template("note.html", form=form, examples=s.examples)


@bp.route("/review/<int:note_id>")
def review(note_id):
    s = services()
    note = s.intake.get_note(note_id)
    if note is None:
        abort(404)
    return render_template("review.html", note=note, items=s.review.items_for_note(note_id),
                           staff=DEMO_STAFF, request_types=REQUEST_TYPES, allergen_choices=ALLERGEN_CHOICES)


@bp.route("/review/<int:note_id>/add", methods=["POST"])
def add_request(note_id):
    s = services()
    if s.intake.get_note(note_id) is None:
        abort(404)
    request_type = request.form.get("request_type", "")
    if request_type not in FIELDS:
        flash("Choose what kind of request to add.")
        return redirect(url_for("web.review", note_id=note_id))
    details = details_from_form(request_type, request.form)
    if request_type == "allergy" and not details["allergens"] and details.get("kind") != "preference":
        flash("Tick at least one allergen, or choose 'preference'.")
        return redirect(url_for("web.review", note_id=note_id))
    s.intake.add_request(note_id, request_type, details)
    flash(f"Added: {request_type}. Check it, then confirm it.")
    return redirect(url_for("web.review", note_id=note_id))


@bp.route("/review/item/<int:item_id>/edit", methods=["GET", "POST"])
def edit_request(item_id):
    s = services()
    item = s.review.get_item(item_id)
    if item is None:
        abort(404)
    if item.is_confirmed:
        flash("This request is already confirmed and can't be changed.")
        return redirect(url_for("web.review", note_id=item.note_id))
    if request.method == "POST":
        kept = {k: v for k, v in item.details.items() if k not in FIELDS[item.request_type]}
        s.intake.edit_request(item_id, kept | details_from_form(item.request_type, request.form))
        flash(f"Saved changes to the {item.request_type} request.")
        return redirect(url_for("web.review", note_id=item.note_id))
    return render_template("edit.html", item=item, note=s.intake.get_note(item.note_id),
                           allergen_choices=ALLERGEN_CHOICES)


@bp.route("/review/item/<int:item_id>/remove", methods=["POST"])
def remove_request(item_id):
    s = services()
    item = s.review.get_item(item_id)
    if item is None:
        abort(404)
    try:
        s.intake.remove_request(item_id)
        flash(f"Removed the {item.request_type} request.")
    except ConfirmationError as e:
        flash(str(e))
    return redirect(url_for("web.review", note_id=item.note_id))


@bp.route("/review/item/<int:item_id>/confirm", methods=["POST"])
def confirm(item_id):
    s = services()
    try:
        item = s.review.confirm(item_id, request.form.get("staff", ""),
                                safety_checked=request.form.get("safety_checked") == "yes")
        flash(f"Confirmed: {item.request_type}.")
    except ConfirmationError as e:
        flash(str(e))
        item = s.review.get_item(item_id)
        if item is None:
            abort(404)
    return redirect(url_for("web.review", note_id=item.note_id))


@bp.route("/briefing")
def briefing():
    s = services()
    default_day = s.settings.demo_today or date.today()
    try:
        day = date.fromisoformat(request.args.get("date", default_day.isoformat()))
    except ValueError:
        day = default_day
    service = request.args.get("service", "dinner")
    if service not in ("lunch", "dinner"):
        service = "dinner"
    # Quick links to the services in the coming week that have restaurant bookings,
    # so nobody has to guess which day to open (asked through the BookingProvider interface).
    quick_links = [(d, svc) for d in (default_day + timedelta(days=n) for n in range(7))
                   for svc in ("lunch", "dinner") if s.bookings.get_service(d, svc)]
    return render_template("briefing.html", briefing=s.briefing.build(day, service), quick_links=quick_links)