# Copyright (c) 2026, Rishika and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document
from frappe.utils import getdate


class Trip(Document):

    def validate(self):
        self.validate_dates()
        self.validate_driver()
        self.validate_vehicle()
        self.validate_assignments()

    def validate_dates(self):
        if self.start_date and self.end_date:
            if self.end_date < self.start_date:
                frappe.throw("End Date cannot be earlier than Start Date.")

    def validate_driver(self):
        driver = frappe.get_doc("Driver", self.driver)

        if driver.status != "Active":
            frappe.throw("This driver is not active.")

        if getdate(driver.license_expiry) < getdate(self.start_date):
            frappe.throw("Driver's license expires before this trip starts.")

    def validate_vehicle(self):
        vehicle = frappe.get_doc("Vehicle", self.vehicle)

        if vehicle.status != "Active":
            frappe.throw("This vehicle is not available for trips.")

    def validate_assignments(self):
        excluded_statuses = ["Completed", "Cancelled"]

        vehicle_filters = [
            ["vehicle", "=", self.vehicle],
            ["start_date", "<=", self.end_date],
            ["end_date", ">=", self.start_date],
            ["status", "not in", excluded_statuses],
        ]

        driver_filters = [
            ["driver", "=", self.driver],
            ["start_date", "<=", self.end_date],
            ["end_date", ">=", self.start_date],
            ["status", "not in", excluded_statuses],
        ]

        if self.name:
            vehicle_filters.append(["name", "!=", self.name])
            driver_filters.append(["name", "!=", self.name])

        if frappe.db.exists("Trip", vehicle_filters):
            frappe.throw(
                "This vehicle already has another trip during this period."
            )

        if frappe.db.exists("Trip", driver_filters):
            frappe.throw(
                "This driver already has another trip during this period."
            )


@frappe.whitelist()
def get_vehicle_trip_summary(vehicle):
    if not frappe.db.exists("Vehicle", vehicle):
        frappe.throw("Vehicle does not exist.")

    return frappe.get_list(
        "Trip",
        filters={"vehicle": vehicle},
        fields=[
            "name",
            "trip_title",
            "driver",
            "source",
            "destination",
            "start_date",
            "end_date",
            "status",
        ],
        order_by="start_date desc",
    )
