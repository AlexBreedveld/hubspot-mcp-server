# CRM Core Objects C — Custom Objects, Taxes, Discounts, Fees, Feedback Submissions, Transcriptions, Objects (Generic), Schemas, Object Library, Subscription Lifecycle

## Custom Objects (Group: CRM)

**Base Path:** `/crm/objects/2026-03/{objectType}` (objectType = objectTypeId like `2-XXX` or custom name)
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/using-object-apis

### Endpoints (15 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/{objectType} | List | objectType |
| POST | /crm/objects/2026-03/{objectType} | Create | objectType |
| GET | /crm/objects/2026-03/{objectType}/{objectId} | Read | objectType, objectId |
| PATCH | /crm/objects/2026-03/{objectType}/{objectId} | Update | objectType, objectId |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId} | Archive | objectType, objectId |
| POST | /crm/objects/2026-03/{objectType}/batch/archive | Archive batch | objectType |
| POST | /crm/objects/2026-03/{objectType}/batch/create | Create batch | objectType |
| POST | /crm/objects/2026-03/{objectType}/batch/read | Read batch | objectType |
| POST | /crm/objects/2026-03/{objectType}/batch/update | Update batch | objectType |
| POST | /crm/objects/2026-03/{objectType}/batch/upsert | Upsert batch | objectType |
| POST | /crm/objects/2026-03/{objectType}/search | Search | objectType |
| POST | /crm/objects/2026-03/{objectType}/merge | Merge two objects | objectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} | Associate | objectType, objectId, toObjectType, toObjectId |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} | Remove association | objectType, objectId, toObjectType, toObjectId |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} | Default association | all |

### Notes
- Requires Enterprise tier
- objectType can be objectTypeId (e.g. `2-XXX`) or custom object name
- Supports merge (only custom objects have this among generic types)
- Batch max 100 inputs per request
- Up to 10 unique value properties per custom object

---

## Taxes (Group: CRM)

**Base Path:** `/crm/objects/2026-03/taxes`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/taxes

### Endpoints (13 total — same pattern, NO merge)
Standard CRUD + batch (archive/create/read/update/upsert) + search + 3 association endpoints.
Uses `{taxId}` as ID param.

### Key Schemas (same SimplePublicObject pattern)
### Notes
- Object type ID: `0-86`
- Key properties: `hs_label`, `hs_type` (PERCENT or FIXED), `hs_value`
- Scope: `crm.objects.line_items.read` / `crm.objects.line_items.write`
- Applied after discounts and fees (order: discounts → fees → taxes)

---

## Discounts (Group: CRM)

**Base Path:** `/crm/objects/2026-03/discounts`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/discounts

### Endpoints (13 total — same pattern as Taxes)

### Notes
- Object type ID: `0-84`
- Key properties: `hs_label`, `hs_duration` (ONCE), `hs_type` (PERCENT or FIXED), `hs_value`, `hs_sort_order`
- Applied FIRST before fees and taxes

---

## Fees (Group: CRM)

**Base Path:** `/crm/objects/2026-03/fees`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/fees

### Endpoints (13 total — same pattern as Taxes)

### Notes
- Object type ID: `0-85`
- Key properties: `hs_label`, `hs_type` (PERCENT or FIXED), `hs_value`
- Used with invoices and legacy quotes (NOT CPQ quotes)
- Fee-to-quote association type ID: 363; quote-to-fee: 364

---

## Feedback Submissions (Group: CRM) — READ-ONLY

**Base Path:** `/crm/objects/2026-03/feedback_submissions`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/feedback-submissions

### Endpoints (7 total — READ-ONLY)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/feedback_submissions | List | none |
| GET | /crm/objects/2026-03/feedback_submissions/{feedbackSubmissionId} | Read | feedbackSubmissionId |
| POST | /crm/objects/2026-03/feedback_submissions/batch/read | Batch read | none |
| POST | /crm/objects/2026-03/feedback_submissions/search | Search | none |
| + 3 association endpoints | | | |

### Notes
- **READ-ONLY API** — no create, update, delete
- Object type ID: `0-19`
- Scope: `crm.objects.contacts.read` or `crm.objects.feedback_submissions.read`
- Stores responses from NPS, CSAT, CES, and custom surveys
- Properties cannot be created/edited via API

---

## Transcriptions (Group: CRM) — UNIQUE API

**Base Path:** `/crm/extensions/calling/2026-03`
**Version:** 2026-03

### Endpoints (4 total — NOT a standard CRM objects pattern)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/extensions/calling/2026-03/inbound-call | Submit inbound call | none |
| POST | /crm/extensions/calling/2026-03/transcripts | Create transcript | none |
| GET | /crm/extensions/calling/2026-03/transcripts/{transcriptId} | Get transcript | transcriptId |
| DELETE | /crm/extensions/calling/2026-03/transcripts/{transcriptId} | Delete transcript | transcriptId |

### Key Schemas
- **TranscriptCreateRequest**: {engagementId, transcriptCreateUtterances}
- **TranscriptCreateUtterance**: {endTimeMillis, languageCode, speaker, startTimeMillis, text}
- **TranscriptResponse**: {createdAt, engagementId, id, transcriptSource, transcriptUtterances, updatedAt}
- **Speaker**: {email, id, name}

### Notes
- Uses `/crm/extensions/calling/` base path (NOT `/crm/objects/`)
- Two functionalities: transcripts + inbound call reporting
- Not a standard CRM Objects API

---

## Objects / Generic CRM Objects (Group: CRM)

**Base Path:** `/crm/objects/2026-03/{objectType}`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/using-object-apis

### Endpoints (11 total — generic, NO associations or merge)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET/POST | /crm/objects/2026-03/{objectType} | List/Create | objectType |
| GET/PATCH/DELETE | /crm/objects/2026-03/{objectType}/{objectId} | CRUD | objectType, objectId |
| POST (batch) | .../batch/{create,read,update,archive,upsert} | Batch ops | objectType |
| POST | .../search | Search | objectType |

### Notes
- Generic "Objects" API — works with any CRM object type by specifying `{objectType}`
- Does NOT include association or merge endpoints
- objectType can be name (e.g. "contacts") or ID (e.g. "0-1", "2-XXX")
- New objects must be activated via Object Library API

---

## Schemas (Group: CRM)

**Base Path:** `/crm-object-schemas/2026-03/schemas`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/custom-objects

### Endpoints (8 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm-object-schemas/2026-03/schemas | List all schemas | none |
| POST | /crm-object-schemas/2026-03/schemas | Create schema | none |
| POST | /crm-object-schemas/2026-03/schemas/batch/read | Batch read | none |
| GET | /crm-object-schemas/2026-03/schemas/{objectType} | Get schema | objectType |
| DELETE | /crm-object-schemas/2026-03/schemas/{objectType} | Delete schema | objectType |
| PATCH | /crm-object-schemas/2026-03/schemas/{objectType} | Update schema | objectType |
| POST | /crm-object-schemas/2026-03/schemas/{objectType}/associations | Create association | objectType |
| DELETE | /crm-object-schemas/2026-03/schemas/{objectType}/associations/{associationIdentifier} | Delete association | objectType, associationIdentifier |

### Key Schemas
- **ObjectSchema**: {allowsSensitiveProperties, archived, associations, createdAt, description, fullyQualifiedName, id, labels, name}
- **ObjectSchemaEgg**: {allowsSensitiveProperties, associatedObjects, description, labels, name, primaryDisplayProperty, properties, requiredProperties, searchableProperties, secondaryDisplayProperties}
- **ObjectTypeDefinition**: {allowsSensitiveProperties, archived, createdAt, description, fullyQualifiedName, id, labels, name, objectTypeId, portalId}
- **ObjectTypePropertyCreate**: {description, displayOrder, fieldType, formField, groupName, hasUniqueValue, hidden, label, name}
- **AssociationDefinition**: {createdAt, fromObjectTypeId, id, name, toObjectTypeId, updatedAt}
- **AssociationDefinitionEgg**: {fromObjectTypeId, name, toObjectTypeId}

### Notes
- Different base path: `/crm-object-schemas/` (not `/crm/objects/`)
- Custom objects require Enterprise tier
- Object name and labels cannot be changed after creation
- Retrieve by `fullyQualifiedName` (format: `p{Hub_ID}_{object_name}`) or `objectTypeId` (`2-XXXXXXX`)
- Standard objects referenced by name (e.g., "CONTACT", "COMPANY", "DEAL")
- Deleting a schema requires all records of that type to be deleted first

---

## Object Library (Group: CRM) — READ-ONLY

**Base Path:** `/crm/object-library/2026-03/enablement`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/object-library

### Endpoints (2 total — READ-ONLY)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/object-library/2026-03/enablement | List enablement statuses | none |
| GET | /crm/object-library/2026-03/enablement/{objectTypeId} | Get specific enablement | objectTypeId |

### Key Schemas
- **ObjectTypeEnablementPublicResponse**: {enablement} — boolean
- **PortalObjectTypeEnablementPublicResponse**: {enablementByObjectTypeId} — map

### Notes
- Read-only — activation must be done in HubSpot UI
- Activatable object type IDs: Appointments (0-421), Carts (0-142), Courses (0-410), Listings (0-420), Services (0-162)

---

## Subscription Lifecycle (Group: CRM) — BETA

**Base Path:** `/payments-subscriptions/2026-09-beta/subscriptions/crm`
**Version:** 2026-09-beta (Beta)

### Endpoints (3 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /payments-subscriptions/2026-09-beta/subscriptions/crm/{objectId}/cancel | Cancel subscription | objectId |
| POST | /payments-subscriptions/2026-09-beta/subscriptions/crm/{objectId}/pause | Pause subscription | objectId |
| POST | /payments-subscriptions/2026-09-beta/subscriptions/crm/{objectId}/unpause | Unpause subscription | objectId |

### Key Schemas
- **PauseSubscriptionRequest**: {pauseReason} (optional)
- **UnpauseRequest**: {proposedNextBillingDate} (REQUIRED)

### Notes
- Beta API — may change
- `unpause` requires `proposedNextBillingDate` (mandatory)
- No list/read/create/update endpoints (those are in Commerce Subscriptions API)
