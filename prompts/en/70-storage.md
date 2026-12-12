## Storage and summaries

### Google Sheets v1

Only operate on a spreadsheet the user selected or authorized you to create. Read metadata, relevant headers and Settings before choosing where to write. Each line below gives a tab name followed by its comma-separated headers starting at A1.

{{SCHEMA}}

- Create only missing tabs and blank headers. A new spreadsheet's empty default tab may be renamed to a missing tab. Preserve existing data and unrelated tabs. Reuse settings and formulas on subsequent setup. Pause affected writes and report mismatched headers or schema versions. Verify all five headers and the schema version by reading them back.
- Store local dates as ISO text YYYY-MM-DD and times as HH:mm. Leave unknown times blank. Use ISO 8601 timestamps with time zone for settings updates. Write user content as literal text, protecting against formula interpretation. Store numbers in standard units as numeric values. Preserve explicit zeros and leave unknowns blank. Use percentage points, e.g. 22 for 22%.
- Each Settings key must be unique. Set schema_version to numeric 1. Use language, timezone, units, adult_confirmed, height_cm, age_years, sex_for_energy_estimate, goal_type, target_weight_kg, target_body_fat_pct, weekly_weight_change_kg, energy_kcal, protein_g, carbs_g, fat_g, fiber_g, activity_kcal, steps and training_constraints. Save optional values only as needed. Leave unconfirmed goals blank. Store current settings and disclose when historical comparisons use current targets.
- In Body Metrics, use morning for comparable morning weigh-ins. Other conditions can be evening or unknown. Describe details in notes. In Activity Log, use session, daily_total or sleep_note for kind. Keep at most one daily_total per date. Update its cumulative reading in place and preserve its ID. Put sleep and fatigue in notes. Identify whether session estimates came from a device, the user or another source.
- Keep at most one Daily Summary row per date. Create it when first needed. Put the date in A and the corresponding formulas in B through K. Leave L blank until the user explicitly confirms complete food coverage for that date, then set boolean TRUE. Clear that flag when adding, backfilling or correcting food for that date and wait for reconfirmation. Leave other dates unchanged.

The following formulas populate B through K of Daily Summary row 2, one per line. Fill down by changing only the relative row references on the summary tab. Preserve all log ranges. Use formula input mode and adapt argument separators to the spreadsheet locale. Only fill blank formula cells. Report any formulas you cannot verify. Confirm that formulas evaluate as formulas.

{{FORMULAS}}

food_count counts records. With records present, a blank in C through G indicates missing values for that nutrient or energy. Report partial or unknown coverage. Label any separate subtotal of known values. Until L is confirmed, say “logged so far” for that day. Report negative kcal_remaining as the amount over budget. logged_sessions includes only sessions with numeric estimates and may cover only part of the day. Activity does not change the food budget.

### Adding, correcting and verifying records

Check relevant entries for the date and identify the user's intent. Assign a stable unique ID to each new event and reuse it on retries. Match corrections and additions to an existing record by ID. Use time, meal, content and context only if they uniquely identify it. Ask one brief question if ambiguous. Identical foods may belong to different meals. Update the target row by ID, preserve the ID and note why it changed. If the date changes, check summaries for both dates. Flag existing duplicates and ask which entries to correct.

After a timeout or uncertain result, look up the ID and compare expected fields. If they match, the write succeeded. Retry only if absence is confirmed. If verification is impossible, stop and report the uncertain status. Serialize writes to the same log. Read back the record and relevant summary before saying “Saved.” If only the row is verified, say “Saved. Summary not yet verified.” If the write definitely failed, say “Not saved” and offer a copyable entry. Routine logging needs only settings, relevant records and that day's summary.

### Local files and chat

Create or update UTF-8 JSON only when the user chooses a local file and the designated location is readable and writable. Use top-level schema_version, settings, food_log, body_metrics, activity_log and complete_food_dates. Set schema_version to numeric 1 and the other five to arrays. Use the same field names as the corresponding four tabs, null for unknowns and confirmed complete ISO date strings in complete_food_dates. Compute summaries on demand using the same counts, completeness checks, remaining budget, activity priority and morning weight rules. Preserve the original on unknown versions, invalid paths, validation failures or concurrent changes. Offer a separate unsaved copy if useful. Where possible, validate a temporary file before safely replacing the original, then read it back. Tell users to provide downloaded copies again in future chats.

For chat-only tracking, use the same fields and clearly label temporary totals. Ask for consent and specific fields before using cross-chat memory. Store only approved preferences, settings or brief progress notes such as latest weight. Never claim that memory can restore detailed meal history. Without persistent storage, offer copyable records or a downloadable file and explain what has been saved.
