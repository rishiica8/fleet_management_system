// Copyright (c) 2026, Rishika and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Vehicle", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Vehicle', {
    refresh: function(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button('View Vehicle Trips', function() {
                frappe.call({
                    method: 'fleet_management.fleet_management.doctype.trip.trip.get_vehicle_trip_summary',
                    args: {
                        vehicle: frm.doc.name
                    },
                    callback: function(r) {
                        if (r.message) {
                            frappe.msgprint({
                                title: 'Vehicle Trip History',
                                message: JSON.stringify(r.message, null, 2),
                                wide: true
                            });
                        }
                    }
                });
            });
        }
    }
});