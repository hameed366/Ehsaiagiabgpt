# Attendance Desk — v2.6.0
- Domain: admin. Personality: attendance-desk. A calm administrative workspace, with a navy school header and teal selection accent.
- Preserve the school logo, attendance semantics, student data, roles, Google Sheets and export logic. No feature removals or backend changes.
- Green/red are semantic status colours; status text remains. Prioritise class selection, daily attendance and statistics. Replace animated gradient controls with quieter surfaces; wrap navigation on narrow phones, 44px targets, visible keyboard focus, light/dark and RTL.
- Selected skills: architecture, premium-frontend, brand-guardian, responsive-design, accessibility, quality-gate, auto-debugger, visual-critic. The engine's generated tokens.css contains invalid semantic var references; use its valid primitive tokens with local semantic mapping rather than importing those invalid aliases. No central engine changes.
- Validation: existing Node PWA regression tests plus new browser smoke tests using synthetic records and blocked external network. Real devices, real backend, printing and export are not verified by these tests. Visual review and full release gate remain outstanding.
