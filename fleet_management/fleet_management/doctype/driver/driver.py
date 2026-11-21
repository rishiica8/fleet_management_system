# Copyright (c) 2026, Rishika and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document


class Driver(Document):
    def validate(self):
        if self.driver_name:
            self.driver_name = self.driver_name.strip()

        if self.license_number:
            self.license_number = self.license_number.strip().upper()

            existing = frappe.db.exists(
                "Driver",
                {
                    "license_number": self.license_number,
                    "name": ["!=", self.name]
                }
            )

            if existing:
                frappe.throw("This driving license number already exists.")
