# Copyright (c) 2026, Rishika and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document


class Vehicle(Document):
    def validate(self):
        if self.vehicle_name:
            self.vehicle_name = self.vehicle_name.strip()

        if self.registration_number:
            self.registration_number = self.registration_number.strip().upper()

            existing = frappe.db.exists(
                "Vehicle",
                {
                    "registration_number": self.registration_number,
                    "name": ["!=", self.name]
                }
            )

            if existing:
                frappe.throw("This vehicle registration number already exists.")