# CRM Engagements — Calls, Emails, Meetings, Notes, Tasks, Postal Mail, Communications, Goal Targets, Forecasts, Forecast Types

## Common Pattern (Calls, Emails, Meetings, Notes, Tasks, Postal Mail, Communications, Goal Targets)

All 8 engagement types use the SAME endpoint pattern under `/crm/v3/objects/{type}`:
- **CRUD**: `GET /crm/v3/objects/{type}`, `POST`, `GET /{id}`, `PATCH /{id}`, `DELETE /{id}`
- **Batch**: `POST /crm/v3/objects/{type}/batch/{archive|create|read|update|upsert}`
- **Search**: `POST /crm/v3/objects/{type}/search`
- **Common required property**: `hs_timestamp`

Shared schemas across ALL: SimplePublicObject, SimplePublicObjectInput, SimplePublicObjectInputForCreate, PublicObjectSearchRequest, Filter, FilterGroup, all Batch/Collection response wrappers.

---

## Calls (Group: CRM)

**Base Path:** `/crm/v3/objects/calls`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/calls

### Endpoints (11 total: 5 CRUD + 5 batch + search)
All standard engagement endpoints with `{callId}` as ID param.

### Notes
- Required: `hs_timestamp`
- Key properties: `hs_call_body`, `hs_call_direction` (INBOUND/OUTBOUND), `hs_call_disposition` (GUID), `hs_call_duration` (ms), `hs_call_from_number`, `hs_call_to_number`, `hs_call_recording_url` (HTTPS, .mp3/.wav), `hs_call_status` (BUSY/COMPLETED/FAILED/IN_PROGRESS/NO_ANSWER/etc.), `hs_call_source`, `hubspot_owner_id`, `hs_attachment_ids` (semicolon-separated)
- DELETE sends to recycling bin (restorable)

---

## Emails — CRM Engagement (Group: CRM)

**Base Path:** `/crm/v3/objects/emails`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/email

### Endpoints (11 total: same standard pattern with `{emailId}`)

### Notes
- Required: `hs_timestamp`
- Key properties: `hs_email_direction` (EMAIL/INCOMING_EMAIL/FORWARDED_EMAIL), `hs_email_html`, `hs_email_status` (BOUNCED/FAILED/SCHEDULED/SENDING/SENT), `hs_email_subject`, `hs_email_text`, `hs_email_headers` (JSON-escaped), `hubspot_owner_id`
- **⚠️ Deleting an email is PERMANENT (no recycling bin)**
- Read-only from/to properties auto-populated from `hs_email_headers`

---

## Meetings — CRM Engagement (Group: CRM)

**Base Path:** `/crm/v3/objects/meetings`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/meetings

### Endpoints (11 total: same standard pattern with `{meetingId}`)

### Notes
- Required: `hs_timestamp` (defaults to `hs_meeting_start_time` if missing)
- Key properties: `hs_meeting_title`, `hs_meeting_body`, `hs_meeting_internal_notes`, `hs_meeting_external_url`, `hs_meeting_location`, `hs_meeting_start_time`, `hs_meeting_end_time`, `hs_meeting_outcome` (SCHEDULED/COMPLETED/RESCHEDULED/NO_SHOW/CANCELED), `hubspot_owner_id`

---

## Notes (Group: CRM)

**Base Path:** `/crm/v3/objects/notes`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/notes

### Endpoints (11 total: same standard pattern with `{noteId}`)

### Notes
- Required: `hs_timestamp`
- Key properties: `hs_note_body` (max 65,536 characters), `hubspot_owner_id`, `hs_attachment_ids`

---

## Tasks (Group: CRM)

**Base Path:** `/crm/v3/objects/tasks`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/tasks

### Endpoints (11 total: same standard pattern with `{taskId}`)

### Notes
- Required: `hs_timestamp` (= task's DUE DATE)
- Key properties: `hs_task_body`, `hs_task_subject`, `hs_task_status` (COMPLETED/NOT_STARTED), `hs_task_priority` (LOW/MEDIUM/HIGH), `hs_task_type` (EMAIL/CALL/TODO), `hs_task_reminders` (Unix ms), `hubspot_owner_id`
- Scope: `crm.objects.contacts.read` / `crm.objects.contacts.write`

---

## Postal Mail (Group: CRM)

**Base Path:** `/crm/v3/objects/postal_mail`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/postal-mail

### Endpoints (11 total: same standard pattern with `{postalMailId}`)

### Notes
- Required: `hs_timestamp`
- Key properties: `hs_postal_mail_body`, `hubspot_owner_id`, `hs_attachment_ids`
- Association type ID: postal_mail_to_contact = 453

---

## Communications (Group: CRM)

**Base Path:** `/crm/v3/objects/communications`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/engagements/communications

### Endpoints (11 total: same standard pattern with `{communicationId}`)

### Notes
- Key properties: `hs_communication_channel_type` (WHATS_APP/LINKEDIN_MESSAGE/SMS — REQUIRED), `hs_communication_logged_from` (must be "CRM"), `hs_communication_body`, `hs_timestamp`, `hubspot_owner_id`
- **NOT for marketing SMS messages**
- Association type IDs: communication_to_contact = 87, communication_to_company = 81

---

## Goal Targets (Group: CRM)

**Base Path:** `/crm/v3/objects/goal_targets`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/goals

### Endpoints (11 total: same standard pattern with `{goalTargetId}`)

### Notes
- Scope: `crm.objects.goals.read` / `crm.objects.goals.write`
- 3-level hierarchy: Goal Family (hs_group_correlation_uuid) → Goal Target Group (hs_goal_target_group_id) → Goal Target (time slice)
- Must use **batch create** for all time slices sharing same hs_group_correlation_uuid
- Deleting entire goal requires batch deleting all targets with same hs_group_correlation_uuid
- Key properties: `hs_goal_name`, `hs_group_correlation_uuid`, `hs_goal_target_group_id`, `hs_start_datetime`, `hs_end_datetime`, `hs_target_amount`, `hs_milestone`, `hubspot_owner_id`

---

## Forecasts (Group: CRM) — READ-ONLY

**Base Path:** `/crm/objects/v3/{objectType}` (use "forecasts" as objectType)

### Endpoints (2 total — READ-ONLY)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/v3/{objectType} | List forecasts | objectType |
| GET | /crm/objects/v3/{objectType}/{objectId} | Get forecast | objectType, objectId |

### Notes
- Different base path pattern: `/crm/objects/v3/` NOT `/crm/v3/objects/`
- READ-ONLY — no create/update/delete
- No search, no batch operations

---

## Forecast Types (Group: CRM) — READ-ONLY

**Base Path:** `/forecast-settings/v3/forecast-types`

### Endpoints (2 total — READ-ONLY)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /forecast-settings/v3/forecast-types | List forecast types | none |
| GET | /forecast-settings/v3/forecast-types/{forecastTypeId} | Get forecast type | forecastTypeId |

### Key Schemas
- **ForecastTypeSettingPublicResponse**: {amountProperty, createdAt, dateProperty, dealSplitProperties, defaultType, forecastName, forecastTypeId, id, objectTypeId, updatedAt}

### Notes
- Completely different base path: `/forecast-settings/v3/`
- READ-ONLY — only 2 GET endpoints
- Unique schema — not standard CRM object pattern
