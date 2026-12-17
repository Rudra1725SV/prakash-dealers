# Backend integration boundary

This is a static frontend demonstration. It has no authentication, database, payment, booking, analytics or production inquiry transport. Form information exists only in form fields; closing or completing the dialog clears it. There is no localStorage, cookie or sessionStorage usage. The CSP disallows network connections and native form submission.

## Future interface (proposal, not implemented)

- `GET /api/properties`: verified listing records with stable IDs, authorized media, provenance, category and only substantiated availability/specifications. Separate fictional demo data from verified production records.
- `GET /api/properties/{id}`: property details and coherent authorized gallery.
- `POST /api/inquiries`: `{propertyId, name, preferredContactMethod, contact, requirements, viewingPreference, consentVersion}`. Return a server-generated receipt only after durable acceptance. A preferred date is not a reservation.
- Booking, admin access and payments require separate backend design; no frontend simulation of security controls.

Before activating transport: define purpose/retention and privacy notice, validate server-side, restrict lengths and accepted fields, rate-limit, address CSRF for cookie-authenticated sessions, protect administrative routes, avoid logging personal details, enforce authorization server-side, and independently test the backend. Client validation is usability assistance only. Update CSP `connect-src` only to the exact authorized API origin. Do not place secrets in the frontend.

`frontend/scripts/main.js` owns the demonstration form; its submit handler currently never calls fetch. Replace its final demonstration branch with a reviewed transport adapter. Preserve truthful error states and prevent duplicate requests. Render returned text with textContent.

Production hosting should add CSP as an HTTP header, `frame-ancestors 'none'`, HTTPS, HSTS where appropriate, nosniff and a restrictive referrer policy. The bundled loopback preview server already sends nosniff, no-referrer and DENY framing headers.
